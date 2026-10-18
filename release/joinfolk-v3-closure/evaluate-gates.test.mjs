import test from 'node:test';
import assert from 'node:assert/strict';
import { inspectGates } from './evaluate-gates.mjs';
const fixture = () => ({ decisions: [{ id: 'D01', status: 'ADOPTED_UNDER_OWNER_DELEGATION' }, { id: 'D07', status: 'PARTIALLY_ADOPTED_CRITICAL_DECISION_PENDING' }], tasks: [
  { id: 'contract', status: 'BLOCKED', required_checks: [{ id: 'routine', status: 'VERIFIED' }, { id: 'commercial', status: 'VERIFY_PENDING' }] },
  { id: 'feature', status: 'OPEN', check_dependencies: ['routine'], decision_dependencies: ['D01'] },
  { id: 'payment', status: 'OPEN', dependencies: ['contract'], decision_dependencies: ['D07'] },
  { id: 'ui', status: 'OPEN', dependencies: ['feature', 'payment'], execution_subgates: [{ id: 'foundation', status: 'IN_PROGRESS', check_dependencies: ['routine'] }] },
] });
test('adopted routine check opens nonfinancial work without closing002 or finalUI', () => {
  const g = inspectGates(fixture()); assert.equal(g.prerequisites('feature').ready, true); assert.equal(g.prerequisites('foundation').ready, true);
  assert.equal(g.prerequisites('payment').ready, false); assert.equal(g.prerequisites('ui').ready, false);
});
test('missing task, check or decision fails closed', () => {
  for (const [field, value] of [['dependencies', ['absent']], ['check_dependencies', ['absent']], ['decision_dependencies', ['absent']]]) {
    const f = fixture(); f.tasks[1][field] = value; assert.throws(() => inspectGates(f), /unknown/);
  }
});
test('pending/reopened check cannot open a packet', () => { const f=fixture();f.tasks[0].required_checks[0].status='VERIFY_PENDING';assert.equal(inspectGates(f).prerequisites('feature').ready,false); });
test('task and mixed check dependency cycles fail', () => {
  let f=fixture();f.tasks[0].dependencies=['payment'];assert.throws(()=>inspectGates(f),/cycle/);
  f=fixture();f.tasks[0].required_checks[0].task_dependencies=['feature'];assert.throws(()=>inspectGates(f),/cycle/);
});
test('duplicate IDs and wrong reference kinds fail', () => {
  const f=fixture();f.tasks[1].check_dependencies=['contract'];assert.throws(()=>inspectGates(f),/unknown check/);
  f.tasks[1].check_dependencies=['routine'];f.tasks[1].id='contract';assert.throws(()=>inspectGates(f),/Duplicate/);
});

test('stale VERIFIED task cannot bypass an open upstream or required check', () => {
  const f=fixture();f.tasks.push({id:'upstream',status:'OPEN'},{id:'stale',status:'VERIFIED',dependencies:['upstream'],required_checks:[{id:'stale-check',status:'VERIFIED'}]},{id:'consumer',status:'OPEN',dependencies:['stale']});
  assert.equal(inspectGates(f).prerequisites('consumer').ready,false);
  f.tasks.find(t=>t.id==='upstream').status='VERIFIED';f.tasks.find(t=>t.id==='stale').required_checks[0].status='NOT_RUN';
  assert.equal(inspectGates(f).prerequisites('consumer').ready,false);
  f.tasks.find(t=>t.id==='stale').required_checks[0].status='VERIFIED';assert.equal(inspectGates(f).prerequisites('consumer').ready,true);
});

test('completion cycle through a task own required check fails closed',()=>{const f=fixture();f.tasks[0].required_checks[0].task_dependencies=['contract'];assert.throws(()=>inspectGates(f),/cycle/);});
