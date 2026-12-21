#!/usr/bin/env node
// clickup-sync.mjs — mirror a PROJECT.md roadmap to a ClickUp list, and reconcile done-state.
//
// One list per project. Each roadmap checkbox in PROJECT.md is one ClickUp task. Running this:
//   • creates a ClickUp task for any roadmap item that doesn't have one yet, and writes the new
//     task id back into PROJECT.md as `<!-- id:xx cu:<taskId> -->`;
//   • reconciles done-state: an item done on EITHER side (checked [x] in the doc, or a
//     done/closed status in ClickUp) becomes done on both. That's the safe union for a todo
//     list — you can tick things off in the repo or in ClickUp and a sync makes them agree.
//
// Auth & target (never hardcode the key):
//   CLICKUP_API_KEY   your ClickUp personal token (pk_...), from the environment or from the
//                     CLICKUP_API_KEY= line in ~/Documents/koala/hiren-ninja/.env (not in git).
//   CLICKUP_LIST_ID   the target list id, or put `<!-- clickup_list:<id> -->` near the top of PROJECT.md.
//
// Usage:
//   node clickup-sync.mjs <path/to/PROJECT.md> [--sync|--push|--pull] [--dry-run]
//     --sync  (default) union-of-done reconcile, both directions
//     --push  doc is the source of truth for done-state
//     --pull  ClickUp is the source of truth for done-state
//
// No dependencies; needs Node 18+ (global fetch).

import { readFileSync, writeFileSync } from 'node:fs';

const API = 'https://api.clickup.com/api/v2';
// The token: the environment first; else the line `CLICKUP_API_KEY=...` in
// hiren-ninja/.env (Hiren keeps it there, out of git), so any machine with that
// repo checked out can sync without exporting anything.
const KEY = process.env.CLICKUP_API_KEY || keyFromHirenNinjaEnv();
const [, , docPath, ...flags] = process.argv;
const mode = flags.find((f) => ['--sync', '--push', '--pull'].includes(f))?.slice(2) || 'sync';
const dryRun = flags.includes('--dry-run');

if (!docPath) die('usage: clickup-sync.mjs <PROJECT.md> [--sync|--push|--pull] [--dry-run]');
if (!KEY) die('No ClickUp token: export CLICKUP_API_KEY, or put CLICKUP_API_KEY=... in hiren-ninja/.env.');

function die(msg) { console.error('✗ ' + msg); process.exit(1); }

function keyFromHirenNinjaEnv() {
  const candidates = [
    `${process.env.HOME}/Documents/koala/hiren-ninja/.env`,
    `${process.env.HOME}/Herd/hiren-ninja/.env`,
  ];
  for (const file of candidates) {
    try {
      const line = readFileSync(file, 'utf8').split('\n').find((l) => l.startsWith('CLICKUP_API_KEY='));
      if (line) return line.slice('CLICKUP_API_KEY='.length).trim().replace(/^['"]|['"]$/g, '');
    } catch {}
  }
  return '';
}
async function cu(path, opts = {}) {
  const res = await fetch(API + path, {
    ...opts,
    headers: { Authorization: KEY, 'Content-Type': 'application/json', ...(opts.headers || {}) },
  });
  if (!res.ok) throw new Error(`ClickUp ${opts.method || 'GET'} ${path} → ${res.status}: ${await res.text()}`);
  return res.json();
}

// --- parse PROJECT.md roadmap items ------------------------------------------------------------
// Matches:  - [ ] text <!-- id:n1 cu:868abc -->   (comment optional; id/cu optional within it)
const ITEM = /^(\s*[-*] \[)( |x|X)(\] )(.*?)(\s*<!--\s*(.*?)\s*-->)?\s*$/;
const NEAR_HEAD = /roadmap.*near/i;
const FAR_HEAD = /roadmap.*far/i;

function parse(md) {
  const lines = md.split('\n');
  const listMatch = md.match(/<!--\s*clickup_list:\s*([\w-]+)\s*-->/);
  const listId = process.env.CLICKUP_LIST_ID || listMatch?.[1];
  const items = [];
  let bucket = null;
  lines.forEach((line, i) => {
    if (/^##\s/.test(line)) bucket = NEAR_HEAD.test(line) ? 'near' : FAR_HEAD.test(line) ? 'far' : null;
    const m = line.match(ITEM);
    if (m && bucket) {
      const attrs = Object.fromEntries((m[6] || '').split(/\s+/).filter(Boolean).map((kv) => kv.split(':')));
      items.push({ lineNo: i, done: m[2].toLowerCase() === 'x', text: m[4].trim(), id: attrs.id, cu: attrs.cu, bucket });
    }
  });
  return { lines, listId, items };
}

function render(item) {
  const box = item.done ? 'x' : ' ';
  const attrs = [item.id && `id:${item.id}`, item.cu && `cu:${item.cu}`].filter(Boolean).join(' ');
  const comment = attrs ? ` <!-- ${attrs} -->` : '';
  return `- [${box}] ${item.text}${comment}`;
}

// --- main --------------------------------------------------------------------------------------
const md = readFileSync(docPath, 'utf8');
const { lines, listId, items } = parse(md);
if (!listId) die('No ClickUp list id. Set CLICKUP_LIST_ID or add <!-- clickup_list:<id> --> to PROJECT.md.');
if (items.length === 0) die('No roadmap checkboxes found under "Roadmap — near/far future".');

// Resolve the list's open/done status names (statuses are per-list in ClickUp).
const list = await cu(`/list/${listId}`);
const statuses = list.statuses || [];
const doneStatus = (statuses.find((s) => s.type === 'done') || statuses.find((s) => s.type === 'closed') || statuses[statuses.length - 1])?.status;
const openStatus = (statuses.find((s) => s.type === 'open') || statuses[0])?.status;
if (!doneStatus || !openStatus) die(`Could not read statuses for list ${listId}.`);

// Existing tasks (include closed), keyed by id and by name for matching un-linked items.
const { tasks } = await cu(`/list/${listId}/task?include_closed=true&subtasks=false`);
const byId = new Map(tasks.map((t) => [t.id, t]));
const byName = new Map(tasks.map((t) => [t.name.trim(), t]));

let created = 0, closed = 0, reopened = 0, checked = 0, linked = 0;

for (const item of items) {
  let task = item.cu ? byId.get(item.cu) : byName.get(item.text);
  const tag = item.bucket === 'near' ? 'near' : 'later';

  // 1. Ensure a task exists.
  if (!task) {
    if (dryRun) { console.log(`+ would create: [${item.bucket}] ${item.text}`); created++; continue; }
    const res = await cu(`/list/${listId}/task`, {
      method: 'POST',
      body: JSON.stringify({ name: item.text, status: item.done ? doneStatus : openStatus, tags: [tag] }),
    });
    task = res; item.cu = res.id; created++;
  } else if (!item.cu) {
    item.cu = task.id; linked++; // matched by name; record the id
  }

  // 2. Reconcile done-state.
  const cuDone = task.status && (task.status.type === 'done' || task.status.type === 'closed');
  let target; // desired done-state
  if (mode === 'push') target = item.done;
  else if (mode === 'pull') target = cuDone;
  else target = item.done || cuDone; // sync: union of done

  if (target !== item.done) { item.done = target; checked++; }
  if (target !== cuDone && !dryRun) {
    await cu(`/task/${task.id}`, { method: 'PUT', body: JSON.stringify({ status: target ? doneStatus : openStatus }) });
    target ? closed++ : reopened++;
  }

  // keep the source line in sync with any id/cu/checkbox change
  lines[item.lineNo] = lines[item.lineNo].replace(ITEM, render(item));
}

if (!dryRun) writeFileSync(docPath, lines.join('\n'));

console.log(`✓ ClickUp list ${listId} · mode=${mode}${dryRun ? ' (dry-run)' : ''}`);
console.log(`  ${items.length} roadmap items · created ${created} · linked ${linked} · closed ${closed} · reopened ${reopened} · doc checkboxes updated ${checked}`);
if (dryRun) console.log('  (dry-run: no changes written to ClickUp or the doc)');
