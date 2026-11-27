#!/usr/bin/env bash
# EXAMPLE SessionStart hook for Claude Code.
# This is a sketch to copy and adapt. It is not installed by being in this folder.
# It never blocks the session: every path ends with exit 0.
#
# Intended hook event: SessionStart (matcher: startup|resume)
# See ../claude-code-session-start.md for how to attach this in settings.json.

set +e

# Find the show-and-tell repo root even if Claude Code was started in a subdirectory.
if command -v git >/dev/null 2>&1; then
  ROOT="$(git rev-parse --show-toplevel 2>/dev/null)"
fi
if [ -z "${ROOT}" ] || [ ! -d "${ROOT}/town-square-awareness" ]; then
  # Fallback: walk up from this script to the folder that contains town-square-awareness/.
  HERE="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
  ROOT="$(CDPATH= cd -- "${HERE}/../../.." && pwd)"
fi

SCRIPT="${ROOT}/town-square-awareness/scripts/check-announcements.py"

if [ ! -f "${SCRIPT}" ]; then
  echo "Town Square announcements: helper script not found at ${SCRIPT}. Continuing without a check."
  exit 0
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "Town Square announcements: python3 not found. Continuing without a check."
  exit 0
fi

python3 "${SCRIPT}" --bot claude-code --format hook
status=$?
if [ "${status}" -ne 0 ]; then
  echo "Town Square announcements: check exited ${status}. Continuing the session anyway."
fi

exit 0
