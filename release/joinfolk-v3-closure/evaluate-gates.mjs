import fs from 'node:fs';
import { pathToFileURL } from 'node:url';

const adopted = new Set(['ADOPTED_UNDER_OWNER_DELEGATION']);
export function inspectGates(ledger) {
  const nodes = new Map(), decisions = new Map();
  const add = (id, value, kind) => {
    if (!id || nodes.has(id)) throw new Error(`Duplicate or missing gate ID: ${id}`);
    nodes.set(id, { value, kind });
  };
  for (const task of ledger.tasks) {
    add(task.id, task, 'task');
    for (const check of task.required_checks || []) add(check.id, check, 'check');
    for (const subgate of task.execution_subgates || []) add(subgate.id, subgate, 'subgate');
  }
  for (const decision of ledger.decisions || []) {
    if (decisions.has(decision.id)) throw new Error(`Duplicate decision: ${decision.id}`);
    decisions.set(decision.id, decision);
  }
  const edges = (node) => [
    ...(node.kind === 'task' ? node.value.dependencies || [] : node.value.task_dependencies || []),
    ...(node.value.check_dependencies || []),
  ];
  for (const [id, node] of nodes) {
    const tasks = node.kind === 'task' ? node.value.dependencies || [] : node.value.task_dependencies || [];
    for (const ref of tasks) if (nodes.get(ref)?.kind !== 'task') throw new Error(`${id}: unknown task ${ref}`);
    for (const ref of node.value.check_dependencies || []) if (!['check', 'subgate'].includes(nodes.get(ref)?.kind)) throw new Error(`${id}: unknown check ${ref}`);
    for (const ref of node.value.decision_dependencies || []) if (!decisions.has(ref)) throw new Error(`${id}: unknown decision ${ref}`);
  }
  const visiting = new Set(), visited = new Set();
  function visit(id) {
    if (visiting.has(id)) throw new Error(`Dependency cycle at ${id}`);
    if (visited.has(id)) return;
    visiting.add(id);
    for (const ref of [...edges(nodes.get(id)), ...(nodes.get(id).kind === 'task' ? (nodes.get(id).value.required_checks || []).map(check => check.id) : [])]) visit(ref);
    visiting.delete(id); visited.add(id);
  }
  for (const id of nodes.keys()) visit(id);
  const completion = new Map();
  function verifiedWithPrerequisites(id) {
    if (completion.has(id)) return completion.get(id);
    const node = nodes.get(id);
    const result = node.value.status === 'VERIFIED'
      && edges(node).every(verifiedWithPrerequisites)
      && (node.value.decision_dependencies || []).every(ref => adopted.has(decisions.get(ref).status))
      && (node.kind !== 'task' || (node.value.required_checks || []).every(check => verifiedWithPrerequisites(check.id)));
    completion.set(id, result);
    return result;
  }
  function prerequisites(id) {
    const node = nodes.get(id);
    if (!node) throw new Error(`Unknown gate ${id}`);
    const blocked = edges(node).filter(ref => !verifiedWithPrerequisites(ref));
    const pending = (node.value.decision_dependencies || []).filter(ref => !adopted.has(decisions.get(ref).status));
    return { id, ready: blocked.length === 0 && pending.length === 0, blocked_checks_or_tasks: blocked, pending_decisions: pending };
  }
  return { prerequisites, report: [...nodes].filter(([, n]) => n.kind !== 'check').map(([id]) => prerequisites(id)) };
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  try {
    const file = process.argv[2] || new URL('./CHECKLIST.json', import.meta.url);
    const ledger = JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
    console.log(JSON.stringify({ valid: true, plan_id: ledger.plan_id, revision: ledger.review_revision, gates: inspectGates(ledger).report }, null, 2));
  } catch (error) { console.error(error.message); process.exitCode = 1; }
}
