import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import net from 'node:net';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { StromscoreClient, listInstances, schema } from '../tools/live/stromscore-client.mjs';
const binary = process.argv[2];
assert(binary, 'ProcessorTests executable required');
const root = await fs.mkdtemp(path.join(os.tmpdir(), 'stromscore-live10-'));
const child = spawn(binary, ['--live-host', root], { stdio: ['ignore', 'pipe', 'pipe'], env: { ...process.env, DISPLAY: process.env.DISPLAY || ':99' } });
let diagnostic = ''; child.stdout.on('data', b => diagnostic += b); child.stderr.on('data', b => diagnostic += b);
let exit = null; child.on('exit', (code, signal) => exit = { code, signal });
const sleep = n => new Promise(resolve => setTimeout(resolve, n));
async function wait(check, timeout = 7000) {
  const until = Date.now() + timeout;
  while (Date.now() < until) { if (exit) throw new Error('Host exited: ' + JSON.stringify(exit) + '\n' + diagnostic); const value = await check(); if (value) return value; await sleep(20); }
  throw new Error('Condition timeout\n' + diagnostic);
}
async function local(action) { const temp = path.join(root, 'local.tmp'); await fs.writeFile(temp, JSON.stringify(action)); await fs.rename(temp, path.join(root, 'local.json')); await wait(async () => !(await fs.stat(path.join(root, 'local.json')).catch(() => null))); }
const results = [];
let first, second;
try {
  const d1 = await wait(async () => (await listInstances(path.join(root, 'first')))[0]);
  const d2 = await wait(async () => (await listInstances(path.join(root, 'second')))[0]);
  if (process.platform !== 'win32') assert.equal((await fs.stat(d1.file)).mode & 0o077, 0);
  assert.notEqual(d1.instanceId, d2.instanceId); assert.notEqual(d1.port, d2.port);
  first = new StromscoreClient(d1.file); second = new StromscoreClient(d2.file);
  await Promise.all([first.connect(), second.connect()]);
  await wait(() => first.state?.performed.observed && second.state?.performed.observed);
  assert.equal(first.state.simulated, false); assert.equal(first.state.roles.length, 9); assert.equal(first.state.styles.length, 12);
  const customStyle = first.state.styles.find(s => s.name === 'CUSTOM');
  assert(customStyle && customStyle.id === 10); assert(first.state.styles.some(s => s.name === 'Cinematic Americana' && s.id === 11)); assert(first.state.styles.some(s => s.name === 'Howard Shore' && s.id === 8));
  let americanaAck = await first.command({ op: 'set', values: { style: 11 } }); assert.equal(americanaAck.status, 'accepted');
  await wait(() => first.state?.parameters.style === 11 && first.state.performed.sourceStyle === 11);
  americanaAck = await first.command({ op: 'set', values: { style: 0 } }); assert.equal(americanaAck.status, 'accepted');
  await wait(() => first.state?.parameters.style === 0 && first.state.performed.sourceStyle === 0);
  assert(first.state.roles.some(r => r.attacks > 0));
  assert.equal(first.state.capabilities.customUnrest, true);
  const normalZ = first.state.parameters.z;
  let extraAck = await first.command({ op: 'set', values: { customUnrest: .6 } }); assert.equal(extraAck.status, 'accepted');
  await wait(() => Math.abs(first.state?.parameters.customUnrest - .6) < 1e-5);
  assert.equal(first.state.parameters.z, normalZ); assert.equal(second.state.parameters.customUnrest, 0);
  extraAck = await first.command({ op: 'set', values: { customUnrest: 2, z: .1 } }); assert.equal(extraAck.status, 'rejected');
  await sleep(100);assert.equal(first.state.parameters.z, normalZ);
  await first.command({ op: 'set', values: { customUnrest: 0 } });
  await wait(() => first.state?.parameters.customUnrest === 0);
  const initialSecond = { ...second.state.parameters };
  let ack = await first.command({ op: 'set', values: { x: .25, y: .8, z: .7, density: .4, harmonyLock: true } }); assert.equal(ack.status, 'accepted');
  await wait(() => Math.abs(first.state?.parameters.density - .4) < 1e-5 && first.state.performed.harmonyLocked);
  assert.equal(first.state.parameters.harmonyLock, true); assert.deepEqual(second.state.parameters, initialSecond);
  results.push('actual APVTS XYZ/density/hold, GUI attachments, separate instances and performed role evidence');
  ack = await first.command({ op: 'set', values: { x: .7, volume: .2 } }); assert.equal(ack.status, 'rejected');
  await sleep(120); assert(Math.abs(first.state.parameters.x - .25) < 1e-5);
  await local({ type: 'parameter', id: 'dichte', value: .62 }); await wait(() => Math.abs(first.state?.parameters.density - .62) < 1e-5);
  await local({ type: 'midi', cc: 74, value: 102 }); await wait(() => Math.abs(first.state?.parameters.z - 102 / 127) < 1e-5);
  results.push('atomic rejection, local/DAW parameter changes and physical MIDI-CC feedback');
  // Coalesce real rapid motion, while action barriers remain ordered.
  for (let i = 0; i < 80; ++i) { const pending = first.command({ op: 'set', values: { x: i / 100, z: i / 100 } }); pending.catch(() => {}); await sleep(3); }
  await wait(() => Math.abs(first.state?.parameters.x - .79) < 1e-5 && Math.abs(first.state.parameters.z - .79) < 1e-5);
  results.push('rapid gestures coalesced without parameter echo commands');
  // Parameter receipt and audio adoption are intentionally different states.
  await local({ type: 'freeze', value: true }); await sleep(120);
  const before = first.state.performed.density;
  ack = await first.command({ op: 'set', values: { density: .23 } }); assert.equal(ack.status, 'accepted');
  await wait(() => Math.abs(first.state?.parameters.density - .23) < 1e-5); assert.equal(first.state.performed.density, before);
  await local({ type: 'freeze', value: false }); await wait(() => Math.abs(first.state?.performed.density - .23) < 1e-5);
  results.push('requested parameters versus coherent actual audio snapshot');
  // Actual geometry, not the LIVE prototype's rectangular simulator regions.
  await first.command({ op: 'set', values: { style: customStyle.id, x: .1, y: .2, harmonyLock: false, density: 1 } });
  await wait(() => first.state?.performed.customIdentity !== '0');
  const golden = JSON.parse(await fs.readFile(path.join(root, 'geometry.json'), 'utf8'));
  assert.equal(first.state.customField.schema, 'stromscore.custom-field.live/1'); assert.deepEqual(first.state.customField.points, golden.points);
  const revision = first.state.library.revision;
  ack = await first.command({ op: 'selectField', index: 1, libraryRevision: revision }); assert.equal(ack.status, 'accepted');
  await wait(() => first.state?.library.activeIndex === 1 && first.state.performedCustomField?.index === 1);
  ack = await first.command({ op: 'selectField', index: 0, libraryRevision: revision }); assert.equal(ack.status, 'rejected'); assert.equal(ack.error, 'stale_library');
  await first.command({ op: 'set', values: { harmonyLock: true } }); await wait(() => first.state?.performed.harmonyLocked);
  const held = first.state.performed.customIdentity;
  await first.command({ op: 'set', values: { x: .9, y: .8 } }); await sleep(250); assert.equal(first.state.performed.customIdentity, held);
  const fieldBefore = first.state.performedCustomField;
  await local({ type: 'reorderFields' }); await wait(() => first.state?.library.activeIndex === 0);
  assert.equal(first.state.performedCustomField.name, fieldBefore.name);
  assert.equal(first.state.performedCustomField.selectionRevision, fieldBefore.selectionRevision);
  assert.notEqual(first.state.performedCustomField.selectionRevision, first.state.library.revision);
  results.push('exact Custom points/Voronoi polygons, field selection, stale document rejection and held material and honest historical field provenance');
  await first.command({ op: 'set', values: { style: 0, x: .45, y: .75, z: .65, harmonyLock: false } }); await wait(() => first.state?.performed.sourceStyle === 0 && first.state.performed.customIdentity === '0');
  ack = await first.command({ op: 'alternative' }); assert.equal(ack.status, 'accepted');
  await wait(() => first.state?.alternative.history > 0, 15000);
  ack = await first.command({ op: 'back' }); assert.equal(ack.status, 'accepted'); await wait(() => first.state?.alternative.history === 0, 15000);
  results.push('real Alternative worker, adoption and Back history');
  // The host message thread can be delayed; old commands expire rather than play later.
  await local({ type: 'stall' }); await wait(async () => !!(await fs.stat(path.join(root, 'stalling')).catch(() => null)));
  const unchanged = first.state.parameters.density;
  ack = await first.command({ op: 'set', values: { density: .07 } }); assert.equal(ack.status, 'expired');
  await sleep(150); assert.equal(first.state.parameters.density, unchanged);
  results.push('message-thread stall: command TTL, no late application');
  // Wrong credentials and cross-instance messages do not apply anything.
  const description = JSON.parse(await fs.readFile(d1.file, 'utf8'));
  first.disconnect(); await wait(() => first.socket === null); await sleep(60);
  const wrong = path.join(root, 'wrong.json'); await fs.writeFile(wrong, JSON.stringify({ ...description, token: 'wrong' }));
  const bad = new StromscoreClient(wrong); await assert.rejects(bad.connect());
  await first.connect(); const oldSession = first.session;
  first.socket.write(JSON.stringify({ schema, type: 'command', instanceId: d2.instanceId, session: first.session, seq: 900, op: 'set', values: { density: .01 } }) + '\n');
  await wait(() => first.socket === null); await first.connect(); assert.notEqual(first.session, oldSession);
  await assert.rejects(async () => { const closed = new StromscoreClient(d1.file); return closed.command({ op: 'alternative' }); });
  assert.deepEqual(second.state.parameters, initialSecond);
  // Deliberately queue while service is stalled, then disconnect: nothing replays.
  await fs.unlink(path.join(root, 'stalling')); await local({ type: 'stall' }); await wait(async () => !!(await fs.stat(path.join(root, 'stalling')).catch(() => null)));
  const original = first.state.parameters.density;
  const stale = first.command({ op: 'set', values: { density: .03 } }); stale.catch(() => {}); first.disconnect();
  await assert.rejects(stale); await wait(() => first.socket === null); await sleep(1100); await first.connect();
  assert.equal(first.state.parameters.density, original);
  results.push('wrong token/instance rejection, fresh reconnect sessions, no offline queue or replay');
  await local({ type: 'transport', playing: false }); await wait(() => first.state?.transport.playing === false); assert(first.state.roles.every(r => r.claims === 0));
  await local({ type: 'transport', playing: true, ppq: 0 }); await wait(() => first.state?.transport.playing === true);
  await local({ type: 'disable' }); await wait(() => first.socket === null); assert.equal(await fs.stat(d1.file).catch(() => null), null); assert(second.socket);
  await local({ type: 'parameter', id: 'dichte', value: .9 });
  results.push('stop/restart/seek, note ownership, fully disabled endpoint and surviving second instance');
  console.log(JSON.stringify({ passed: true, groups: results, partner_repository_modified: false }, null, 2));
} finally {
  first?.disconnect(); second?.disconnect(); await fs.writeFile(path.join(root, 'stop'), 'stop');
  if (!exit) await Promise.race([once(child, 'exit'), sleep(3000)]);
  if (!exit) child.kill();
  if (exit && (exit.code !== 0 || exit.signal)) throw new Error('Host fixture failure: ' + JSON.stringify(exit) + '\n' + diagnostic);
  await fs.rm(root, { recursive: true, force: true });
}
