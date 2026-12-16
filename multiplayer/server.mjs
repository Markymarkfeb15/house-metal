import http from 'node:http';
import { randomBytes, createHash, timingSafeEqual } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync, renameSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
const path=resolve(process.env.HOUSE_METAL_ROOMS||'./data/rooms.json');
const allowedOrigins=(process.env.HOUSE_METAL_ORIGINS||'https://markymarkfeb15.github.io').split(',').map(x=>x.trim());
const MAX=4*1024*1024;
const secret=()=>randomBytes(32).toString('base64url');
const hash=x=>createHash('sha256').update(x).digest('hex');
const matches=(raw,digest)=>typeof raw==='string'&&typeof digest==='string'&&timingSafeEqual(Buffer.from(hash(raw)),Buffer.from(digest));
const fail=(status,message)=>{throw Object.assign(new Error(message),{status})};
let rooms={};
try{rooms=JSON.parse(readFileSync(path,'utf8'))}catch(e){if(e.code!=='ENOENT')throw e}
function write(next){mkdirSync(dirname(path),{recursive:true});writeFileSync(path+'.tmp',JSON.stringify(next),{mode:0o600});renameSync(path+'.tmp',path);rooms=next}
function replace(room){write({...rooms,[room.id]:room})}
function roomById(id){let room=rooms[id];if(!room||!Object.hasOwn(rooms,id))fail(404,'Campaign not found');return room}
function seat(room,token){let i=room.players.findIndex(p=>matches(token,p.tokenHash));if(i<0)fail(403,'Invalid player key');return i}
function publicRoom(room,player){return {id:room.id,version:room.version,round:room.round,activeSeat:room.activeSeat,yourSeat:player,players:room.players.map(({house})=>({house})),ready:room.players.length===2,state:room.state,lastUpdated:room.updated}}
function verifyState(s){if(!s||typeof s!=='object'||Array.isArray(s)||!Array.isArray(s.p)||!Array.isArray(s.armies)||!Number.isInteger(s.turn)||s.turn<0)fail(400,'Invalid campaign state')}
function handle(action,b,token){
 if(action==='create'){
  verifyState(b.state);if(b.state.turn!==0)fail(400,'Multiplayer requires a fresh campaign');
  let id=randomBytes(12).toString('hex'),invite=secret(),key=secret();
  let room={id,inviteHash:hash(invite),players:[{house:0,tokenHash:hash(key)}],state:b.state,version:0,round:0,activeSeat:0,updated:new Date().toISOString()};
  replace(room);return {...publicRoom(room,0),invite,key}
 }
 if(typeof b.id!=='string'||!(/^[a-f0-9]{24}$/).test(b.id))fail(400,'Invalid campaign ID');
 let room=roomById(b.id);
 if(action==='join'){
  if(room.players.length!==1)fail(409,'Both player seats are filled');
  if(!matches(b.invite,room.inviteHash))fail(403,'Invalid invitation');
  if(!Number.isInteger(b.house)||b.house<1||b.house>9)fail(400,'Choose an existing rival house');
  let key=secret(),next={...room,inviteHash:null,players:[...room.players,{house:b.house,tokenHash:hash(key)}],version:room.version+1,updated:new Date().toISOString()};
  replace(next);return {...publicRoom(next,1),key}
 }
 let i=seat(room,token);
 if(action==='read')return publicRoom(room,i);
 if(action==='finish-turn'){
  if(room.players.length!==2)fail(409,'Waiting for second player');
  if(room.version!==b.version)fail(409,'Campaign changed; reload the latest turn');
  if(room.activeSeat!==i)fail(409,'It is the other player’s turn');
  verifyState(b.state);
  if(b.state.turn<room.state.turn||b.state.turn>room.state.turn+1)fail(400,'Invalid campaign turn');
  let next={...room,state:b.state,version:room.version+1,activeSeat:1-i,round:room.round+(i===1?1:0),updated:new Date().toISOString()};
  replace(next);return publicRoom(next,i)
 }
 fail(404,'Unknown operation')
}
async function body(req){let chunks=[],n=0;for await(const chunk of req){n+=chunk.length;if(n>MAX)fail(413,'Campaign payload too large');chunks.push(chunk)}try{return JSON.parse(Buffer.concat(chunks).toString('utf8'))}catch{fail(400,'Invalid JSON')}}
const server=http.createServer(async(req,res)=>{
 const origin=req.headers.origin;if(origin&&allowedOrigins.includes(origin))res.setHeader('Access-Control-Allow-Origin',origin);
 res.setHeader('Vary','Origin');res.setHeader('Cache-Control','no-store');res.setHeader('Content-Type','application/json');
 const send=(status,data)=>{res.writeHead(status);res.end(JSON.stringify(data))};
 try{
  if(origin&&!allowedOrigins.includes(origin))fail(403,'Origin not allowed');
  if(req.method==='OPTIONS'){res.setHeader('Access-Control-Allow-Methods','POST, OPTIONS');res.setHeader('Access-Control-Allow-Headers','Content-Type, Authorization');res.writeHead(204);return res.end()}
  if(req.url==='/health'&&req.method==='GET')return send(200,{ok:true});
  if(req.method!=='POST')fail(405,'Use POST');
  let action=req.url?.match(/^\/api\/rooms\/(create|join|read|finish-turn)$/)?.[1];if(!action)fail(404,'Unknown operation');
  let b=await body(req),token=req.headers.authorization?.replace(/^Bearer /,'');if(!b||typeof b!=='object')fail(400,'Invalid request');
  return send(200,handle(action,b,token))
 }catch(e){send(e.status||500,{error:e.status?e.message:'Unable to save campaign'});if(!e.status)console.error(e)}
});
server.listen(Number(process.env.PORT||8080),'0.0.0.0');
