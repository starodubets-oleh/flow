#!/usr/bin/env node
// Checks flow-docs/changes/<slug>/tasks.json against spec.md and tasks.md.
// Usage: node check-tasks.mjs <change-folder>   — exits 1 on any failure.
import { readFileSync } from 'node:fs';
import { join, basename } from 'node:path';

const dir = process.argv[2];
if (!dir) { console.error('usage: node check-tasks.mjs <change-folder>'); process.exit(2); }

const LAYERS = ['migration', 'domain', 'app', 'interface', 'ui', 'infra', 'docs'];
const LEVELS = ['unit', 'integration', 'e2e', 'contract', 'load'];
const results = [];
const check = (name, problems) => results.push({ name, problems });

let plan;
try { plan = JSON.parse(readFileSync(join(dir, 'tasks.json'), 'utf8')); }
catch (e) { console.log(`FAIL  tasks.json parses — ${e.message}`); process.exit(1); }
const tasks = Array.isArray(plan.tasks) ? plan.tasks : [];
const byId = new Map(tasks.map((t) => [t.id, t]));
const specAcs = [...readFileSync(join(dir, 'spec.md'), 'utf8').matchAll(/^### (AC-\d+)\b/gm)].map((m) => m[1]);

check('slug and ids', [
  ...(plan.slug === basename(dir) ? [] : [`slug ${plan.slug} != folder ${basename(dir)}`]),
  ...(tasks.length ? [] : ['no tasks']),
  ...tasks.filter((t, i) => t.id !== `T${String(i + 1).padStart(2, '0')}`).map((t) => `${t.id}: ids must run T01, T02, … in order`),
]);

check('required fields', tasks.flatMap((t) => [
  ...(t.title ? [] : [`${t.id}: title`]),
  ...(LAYERS.includes(t.layer) ? [] : [`${t.id}: layer ${t.layer}`]),
  ...['deps', 'acs', 'tests', 'context', 'files_hint'].filter((k) => !Array.isArray(t[k])).map((k) => `${t.id}: ${k} not an array`),
  ...(t.context?.length ? [] : [`${t.id}: context empty`]),
  ...(t.dod ? [] : [`${t.id}: dod`]),
  // A review fix for a pure quality finding (from /flow:ship) may have no AC.
  ...(t.acs?.length || ['infra', 'docs'].includes(t.layer) || t.source === 'review' ? [] : [`${t.id}: acs empty`]),
]));

// Waves (Kahn); leftovers mean a cycle or a dangling dep.
const missing = tasks.flatMap((t) => (t.deps ?? []).filter((d) => !byId.has(d)).map((d) => `${t.id}: dep ${d} does not exist`));
const waves = [];
const done = new Set();
while (done.size < tasks.length) {
  const wave = tasks.filter((t) => !done.has(t.id) && (t.deps ?? []).every((d) => done.has(d)));
  if (!wave.length) break;
  wave.forEach((t) => done.add(t.id));
  waves.push(wave.map((t) => t.id));
}
check('deps form a DAG', [...missing, ...(missing.length || done.size === tasks.length ? [] : [`cycle among ${tasks.filter((t) => !done.has(t.id)).map((t) => t.id).join(', ')}`])]);

const covered = new Set(tasks.flatMap((t) => t.acs ?? []));
check('every spec AC is in a task', [
  ...specAcs.filter((a) => !covered.has(a)).map((a) => `${a} not covered`),
  ...[...covered].filter((a) => !specAcs.includes(a)).map((a) => `${a} is not in spec.md`),
]);

const tested = new Set(tasks.flatMap((t) => (t.tests ?? []).map((x) => x.ac)));
check('every AC has a test', [
  ...specAcs.filter((a) => !tested.has(a)).map((a) => `${a} has no test`),
  ...tasks.flatMap((t) => (t.tests ?? []).flatMap((x) => [
    ...((t.acs ?? []).includes(x.ac) || (t.source === 'review' && !t.acs?.length && x.ac == null)
      ? [] : [`${t.id}: test for ${x.ac} not in its acs`]),
    ...(LEVELS.includes(x.level) ? [] : [`${t.id}: level ${x.level}`]),
    ...(x.name ? [] : [`${t.id}: test without name`]),
  ])),
]);

// Migrations must form one chain: every pair connected by a dependency path.
const reaches = (from, to, seen = new Set()) =>
  (byId.get(from)?.deps ?? []).some((d) => d === to || (!seen.has(d) && seen.add(d) && reaches(d, to, seen)));
const migrations = tasks.filter((t) => t.layer === 'migration').map((t) => t.id);
check('migrations are serial', migrations.flatMap((a, i) => migrations.slice(i + 1)
  .filter((b) => !reaches(a, b) && !reaches(b, a)).map((b) => `${a} and ${b} can run in parallel`)));

let md = '';
try { md = readFileSync(join(dir, 'tasks.md'), 'utf8'); } catch { /* reported below */ }
check('tasks.md lists every task', md ? tasks.filter((t) => !md.includes(t.id)).map((t) => `${t.id} missing in tasks.md`) : ['tasks.md not found']);

for (const r of results) {
  console.log(`${r.problems.length ? 'FAIL' : 'OK  '}  ${r.name}`);
  r.problems.forEach((p) => console.log(`      - ${p}`));
}
const passed = results.filter((r) => !r.problems.length).length;
console.log(`\nchecks: ${passed}/${results.length} pass`);
console.log(`waves: ${waves.map((w, i) => `${i + 1}: ${w.join(' ')}`).join(' | ')}`);
process.exit(passed === results.length ? 0 : 1);
