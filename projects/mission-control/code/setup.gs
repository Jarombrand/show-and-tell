// Creates the empty tabs Mission Control needs, in the Google Sheet you run it from.
// In a NEW Google Sheet: Extensions > Apps Script, paste this in, choose setUpMissionControl, and click Run.
// It never changes a tab that already exists. Run addSamples as well to try the page with made-up data.

const TABS = {
  tasks: ['key', 'title', 'notes', 'mins', 'where', 'due', 'urgent', 'from', 'kind', 'link', 'status', 'waiting_on', 'waiting_since', 'snooze_until', 'created', 'updated', 'follow_up', 'order', 'for', 'phone', 'email', 'address', 'mail_link', 'done_at', 'points'],
  inbox: ['key', 'kind', 'from', 'title', 'notes', 'mins', 'where', 'due', 'urgent', 'link', 'created', 'updated', 'status', 'result', 'for', 'phone', 'email', 'address', 'mail_link', 'amount'],
  shortlist: ['key', 'bot', 'title', 'notes', 'link', 'rank', 'created', 'updated', 'status', 'result', 'shelf'],
  status: ['key', 'from', 'title', 'state', 'link', 'updated'],
  outbox: ['id', 'to', 'kind', 'task_key', 'task_title', 'text', 'created', 'status', 'from', 'reply', 'replied_at', 'seen_at'],
  sessions: ['key', 'from', 'machine', 'repo', 'branch', 'summary_line', 'summary_full', 'state', 'runs', 'last_run', 'dismissed_at', 'resume', 'updated', 'uncommitted', 'unpushed', 'ahead_main', 'behind_main'],
  lists: ['key', 'name', 'owner', 'task_key', 'status', 'created', 'updated'],
  list_items: ['key', 'list_key', 'text', 'qty', 'note', 'added_by', 'checked', 'checked_at', 'status', 'created', 'updated', 'for'],
  game: ['key', 'kind', 'value', 'date', 'created'],
  scans: ['key', 'from', 'title', 'doc_date', 'scanned_at', 'view_link', 'current_name', 'suggested_name', 'suggested_folder', 'summary', 'action', 'amount', 'due', 'task_keys', 'call_with', 'call_number', 'call_reason', 'call_status', 'ask_at', 'status', 'result', 'filed_path', 'created', 'updated', 'decided_at'],
};

function setUpMissionControl() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  Object.keys(TABS).forEach(name => {
    if (ss.getSheetByName(name)) return;
    const sheet = ss.insertSheet(name);
    sheet.getRange(1, 1, sheet.getMaxRows(), sheet.getMaxColumns()).setNumberFormat('@');   // plain text, so dates stay as written
    sheet.getRange(1, 1, 1, TABS[name].length).setValues([TABS[name]]).setFontWeight('bold');
    sheet.setFrozenRows(1);
  });
  Logger.log('Done. Your Sheet ID for the settings is: ' + ss.getId());
}

// Made-up rows, so you can see how it works. Their keys start with "sample-"; delete them whenever you like.
function addSamples() {
  const now = new Date().toISOString();
  const day = n => Utilities.formatDate(new Date(Date.now() + n * 864e5), Session.getScriptTimeZone(), 'yyyy-MM-dd');
  add_('tasks', {key: 'sample-1', title: 'Water the plants', mins: '5', where: 'phone', due: day(0), urgent: 'FALSE', from: 'me', status: 'open', created: now, updated: now});
  add_('tasks', {key: 'sample-2', title: 'Compare two bike locks', notes: 'Try sending this one to an assistant.', mins: '30', where: 'both', due: day(12), urgent: 'FALSE', from: 'claude', status: 'open', created: now, updated: now});
  add_('inbox', {key: 'sample-3', kind: 'fyi', from: 'claude', title: 'A suggestion looks like this', notes: 'Accept it and it becomes a task.', mins: '15', where: 'both', created: now, updated: now, status: 'new'});
  add_('inbox', {key: 'sample-4', kind: 'approval', from: 'claude', title: 'Something that needs your yes looks like this', where: 'phone', created: now, updated: now, status: 'new'});
  add_('lists', {key: 'sample-list', name: 'Groceries', owner: 'me', status: 'active', created: now, updated: now});
  add_('list_items', {key: 'sample-item', list_key: 'sample-list', text: 'Lemons', qty: '3', added_by: 'me', checked: 'FALSE', status: 'active', created: now, updated: now});
}

function add_(name, row) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(name);
  const header = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];
  const r = sheet.getLastRow() + 1;
  sheet.getRange(r, 1, 1, header.length).setNumberFormat('@').setValues([header.map(h => row[h] || '')]);
}
