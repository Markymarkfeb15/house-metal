import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {mkdtempSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
const dir=mkdtempSync(join(tmpdir(),'metal-'));
const port=18181, env={...process.env,PORT:String(port),HOUSE_METAL_ROOMS:join(dir,'rooms.json')};
let server;
async function start(){server=spawn(process.execPath,[new URL('./server.mjs',import.meta.url).pathname],{env});for(let i=0;i<60;i++){try{if((await fetch('http://127.0.0.1:'+port+'/health')).ok)return}catch{}await new Promise(r=>setTimeout(r,50))}throw Error('server unavailable')}
async function stop(){if(!server)return;let ended=new Promise(r=>server.once('exit',r));server.kill();await ended;server=null}
async function call(action,b,key){let r=await fetch('http://127.0.0.1:'+port+'/api/rooms/'+action,{method:'POST',headers:{'Content-Type':'application/json',...(key?{Authorization:'Bearer '+key}:{})},body:JSON.stringify(b)});return {status:r.status,...await r.json()}}
try{await start();let state={turn:0,p:[{owner:0},{owner:4}],armies:[]};
assert.equal((await call('create',{state:{...state,turn:1}})).status,400);
let mark=await call('create',{state});assert.equal(mark.status,200);let id=mark.id;
assert.equal((await call('read',{id},'bad')).status,403);
assert.equal((await call('finish-turn',{id,state,version:0},mark.key)).status,409);
assert.equal((await call('join',{id,invite:mark.invite,house:0})).status,400);
let tyler=await call('join',{id,invite:mark.invite,house:4});assert.equal(tyler.status,200);
assert.equal((await call('join',{id,invite:mark.invite,house:5})).status,409);
assert.equal((await call('finish-turn',{id,state,version:1},tyler.key)).status,409);
let a=await call('finish-turn',{id,state,version:1},mark.key);assert.equal(a.activeSeat,1);
assert.equal((await call('finish-turn',{id,state,version:1},mark.key)).status,409);
let b=await call('finish-turn',{id,state:{...state,turn:1},version:2},tyler.key);assert.equal(b.activeSeat,0);assert.equal(b.round,1);
await stop();await start();let restored=await call('read',{id},mark.key);assert.equal(restored.state.turn,1);assert.equal(restored.version,3);assert.equal(restored.players[1].house,4);assert(!('key'in restored));console.log('PASS: fresh game requirement, invitation, rival choice, seat authorization, stale turn rejection, saved turn and restart persistence');
}finally{await stop()}
