#!/usr/bin/env python3
"""Read-only helper: list Town Square announcements newer than a bot's pointer.

Bots may use this or do the same checks by hand. This script never stamps
read_by, never updates a pointer, and never moves files to archive.

Usage:
  python3 check-announcements.py --bot kevin
  python3 check-announcements.py --bot claude-code --format hook
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any


def parse_front_matter(text: str) -> dict[str, Any] | None:
    if not text.startswith("---"):
        return None
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None
    data: dict[str, Any] = {}
    for raw in lines[1:end]:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = parse_scalar(value.strip())
    return data


def parse_scalar(value: str) -> Any:
    if value == "" or value.lower() in {"null", "none", "~"}:
        return None
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        items = []
        for part in inner.split(","):
            item = part.strip().strip("'\"").strip()
            if item:
                items.append(item)
        return items
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    return value


def load_roster(roster_path: Path) -> list[str]:
    ids: list[str] = []
    if not roster_path.is_file():
        return ids
    # Rows look like: | dwight | Dwight | always-on | |
    row = re.compile(r"^\|\s*([a-z0-9-]+)\s*\|")
    in_table = False
    for line in roster_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("| id "):
            in_table = True
            continue
        if in_table and re.match(r"^\|\s*---", line):
            continue
        if in_table:
            if not line.startswith("|"):
                break
            match = row.match(line)
            if match and match.group(1) != "id":
                ids.append(match.group(1))
    return ids


def load_pointer(path: Path) -> str | None:
    if not path.is_file():
        return None
    data = parse_front_matter(path.read_text(encoding="utf-8"))
    if not data:
        return None
    value = data.get("last_seen_announcement_id")
    if value is None or value == "":
        return None
    return str(value)


def load_announcements(folder: Path) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    if not folder.is_dir():
        return items
    for path in sorted(folder.glob("ann-*.md")):
        data = parse_front_matter(path.read_text(encoding="utf-8"))
        if not data or not data.get("id"):
            continue
        data["_path"] = str(path)
        items.append(data)
    return items


def as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v) for v in value]
    if value == "everyone":
        return ["everyone"]
    return [str(value)]


def audience_ids(item: dict[str, Any], roster: list[str]) -> list[str]:
    raw = item.get("audience", "everyone")
    if raw == "everyone" or raw == ["everyone"]:
        return list(roster)
    return as_list(raw)


def is_for_bot(item: dict[str, Any], bot: str, roster: list[str]) -> bool:
    return bot in audience_ids(item, roster)


def is_fully_read(item: dict[str, Any], roster: list[str]) -> bool:
    required = audience_ids(item, roster)
    read_by = as_list(item.get("read_by"))
    return bool(required) and all(member in read_by for member in required)


def newer_than(ann_id: str, pointer: str | None) -> bool:
    if pointer is None or pointer == "":
        return True
    return ann_id > pointer


def render_plain(
    bot: str,
    pointer: str | None,
    new_items: list[dict[str, Any]],
    addressed: list[dict[str, Any]],
    restart: list[dict[str, Any]],
    archive: list[dict[str, Any]],
    missed: list[dict[str, Any]],
) -> str:
    lines = [
        f"bot: {bot}",
        f"last_seen_announcement_id: {pointer or '(none)'}",
        f"new_ids_inspected: {len(new_items)}",
        f"addressed_to_this_bot: {len(addressed)}",
    ]
    if addressed:
        lines.append("")
        lines.append("New announcements for this bot:")
        for item in addressed:
            kind = item.get("kind") or "notice"
            restart_flag = " requires_restart=true" if item.get("requires_restart") else ""
            summary = item.get("summary") or ""
            lines.append(f"- {item['id']}  [{kind}]  {summary}{restart_flag}")
    else:
        lines.append("")
        lines.append("No new announcements addressed to this bot.")

    skipped = [i for i in new_items if i not in addressed]
    if skipped:
        lines.append("")
        lines.append("Newer ids not addressed to this bot (still advance the pointer past these):")
        for item in skipped:
            lines.append(f"- {item['id']}")

    if restart:
        lines.append("")
        lines.append("RESTART ADVISORY (does not block):")
        lines.append(
            "One or more newer announcements are marked requires_restart: true. "
            "Advise the user and let them choose restart or continue. Do not restart on your own."
        )
        for item in restart:
            lines.append(f"- {item['id']}: {item.get('summary') or ''}")

    if archive:
        lines.append("")
        lines.append("Archive candidates (fully read; move from active/ to archive/):")
        for item in archive:
            lines.append(f"- {item['id']}")

    if missed:
        lines.append("")
        lines.append("Warning: already archived, but this bot is in the audience and has not stamped read_by:")
        for item in missed:
            lines.append(f"- {item['id']}: {item.get('summary') or ''}")

    return "\n".join(lines) + "\n"


def render_hook(
    bot: str,
    pointer: str | None,
    new_items: list[dict[str, Any]],
    addressed: list[dict[str, Any]],
    restart: list[dict[str, Any]],
    archive: list[dict[str, Any]],
    missed: list[dict[str, Any]],
) -> str:
    lines = [
        "=== Town Square announcements ===",
        f"Pointer: {bot} last_seen={pointer or '(none)'}",
        "",
    ]
    if not addressed:
        lines.append("No new announcements for this bot.")
    else:
        lines.append(f"NEW ({len(addressed)}):")
        for item in addressed:
            kind = item.get("kind") or "notice"
            audience = item.get("audience")
            if isinstance(audience, list):
                audience_text = ",".join(audience)
            else:
                audience_text = str(audience or "everyone")
            lines.append(
                f"- {item['id']}  [{kind}]  {item.get('summary') or ''}  audience={audience_text}"
            )

    if restart:
        lines.extend(
            [
                "",
                "*** RESTART ADVISORY (does not block this session) ***",
                f"{len(restart)} newer announcement(s) marked requires_restart: true.",
                "Advise the user and let them choose: restart this session to load the new instruction, or continue.",
                "Do not restart on your own.",
                "",
                "Details:",
            ]
        )
        for item in restart:
            lines.append(f"- {item['id']}: {item.get('summary') or ''}")

    if missed:
        lines.append("")
        lines.append("Warning: archived items this bot was in the audience for, but has not stamped:")
        for item in missed:
            lines.append(f"- {item['id']}: {item.get('summary') or ''}")

    if archive and not restart:
        # Keep hook output short; archive candidates are secondary at session start.
        lines.append("")
        lines.append(f"Note: {len(archive)} fully-read announcement(s) in active/ are ready to archive.")

    # unused but kept so the signature matches render_plain
    _ = new_items
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="List Town Square announcements newer than a bot's pointer (read-only)."
    )
    parser.add_argument("--bot", required=True, help="Roster id, for example kevin or claude-code")
    parser.add_argument(
        "--format",
        choices=["plain", "hook"],
        default="plain",
        help="plain is for people and always-on bots; hook is the SessionStart sketch output",
    )
    parser.add_argument(
        "--root",
        default=None,
        help="Path to the town-square-awareness folder (defaults to the folder that contains this script's parent)",
    )
    args = parser.parse_args(argv)

    bot = args.bot.strip().lower()
    if args.root:
        layer = Path(args.root)
    else:
        layer = Path(__file__).resolve().parent.parent

    announcements = layer / "announcements"
    roster = load_roster(announcements / "roster.md")
    pointer_path = announcements / "pointers" / f"{bot}.md"
    pointer = load_pointer(pointer_path)

    active = load_announcements(announcements / "active")
    archived = load_announcements(announcements / "archive")

    new_items = [i for i in active if newer_than(str(i["id"]), pointer)]
    # Also surface active items this bot has not stamped, even if the id is not
    # newer than the pointer (for example after a concurrent pointer update).
    unstamped = [
        i
        for i in active
        if is_for_bot(i, bot, roster) and bot not in as_list(i.get("read_by"))
    ]
    seen_ids = {str(i["id"]) for i in new_items}
    for item in unstamped:
        if str(item["id"]) not in seen_ids:
            new_items.append(item)
            seen_ids.add(str(item["id"]))
    new_items.sort(key=lambda i: str(i["id"]))

    addressed = [i for i in new_items if is_for_bot(i, bot, roster)]
    restart = [i for i in addressed if i.get("requires_restart") is True]
    archive = [i for i in active if is_fully_read(i, roster)]
    missed = [
        i
        for i in archived
        if newer_than(str(i["id"]), pointer)
        and is_for_bot(i, bot, roster)
        and bot not in as_list(i.get("read_by"))
    ]

    renderer = render_hook if args.format == "hook" else render_plain
    sys.stdout.write(
        renderer(bot, pointer, new_items, addressed, restart, archive, missed)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
