#!/usr/bin/env node
// Optional native source maintenance check of decorative castle road approaches; no gameplay changes.
// House Metal safety check. Run before pushing a change:
//   npm install          (once; installs Playwright)
//   npx playwright install chromium   (once, if you don't set CHROME_PATH)
//   npm run check        (or: node tests/check.mjs)
// Options: CHROME_PATH=/path/to/chrome  SEASONS=8  ONLY=name,name  PART=1/4
// Exit code 0 = every check passed. Takes a few minutes.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import vm from 'node:vm';
import { BudgetCache } from '../assets/campaign3d/cache-policy.mjs';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { createHash } from 'node:crypto';

const root = path.resolve(process.env.READABILITY_REPO||path.dirname(fileURLToPath(import.meta.url))+'/..');
const require = createRequire(import.meta.url);
let playwright;
try { playwright = require(process.env.PLAYWRIGHT_PATH || 'playwright'); }
catch { console.error('Playwright is missing. Run: npm install   (then npx playwright install chromium)'); process.exit(2); }

const SEASONS = Number(process.env.SEASONS || 8);
// PART=2/4 runs every fourth check starting at the second, so GitHub can run the whole list as four jobs side by side.
const [PART, PARTS] = (process.env.PART || '1/1').split('/').map(Number);
const ONLY = (process.env.ONLY || '').split(',').map(s => s.trim()).filter(Boolean);

// ---------- static file server for the repo ----------
const types = { '.html': 'text/html', '.webmanifest': 'application/manifest+json', '.png': 'image/png', '.svg': 'image/svg+xml', '.json': 'application/json', '.js': 'text/javascript', '.mjs': 'text/javascript' };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (p === '/') p = '/index.html';
  const file = path.join(root, p);
  if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'content-type': types[path.extname(file)] || 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const URL_BASE = `http://127.0.0.1:${server.address().port}/index.html`;

const browser = await playwright.chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, args: ['--no-sandbox'] });

// Every check gets a fresh browser context (empty storage). Page errors and native dialogs fail the check.
// Saves a 430x900 screenshot to tests/out (kept as the "screenshots" artifact on GitHub). On GitHub it also prints a small JPEG copy
// to the log as one "SCREENSHOT <name> <base64>" line, so the picture can be read back without downloading the artifact.
async function saveShot(page, name, problems) {
  try {
    fs.mkdirSync(path.join(root, 'tests', 'out'), { recursive: true });
    await page.screenshot({ path: path.join(root, 'tests', 'out', name) });
    if (process.env.GITHUB_ACTIONS) console.log('SCREENSHOT ' + name.replace(/\.png$/, '.jpg') + ' ' + (await page.screenshot({ type: 'jpeg', quality: 70 })).toString('base64'));
  } catch (e) { problems.push('screenshot ' + name + ': ' + e.message) }
}
// Real-time battles are the default since ticket 30. Checks written for the grid open the game with the map options'
// Classic grid battles choice already made (real-time checks turn it off themselves); { classic: false } opens it as a new player sees it.
async function openGame(seed, { classic = true, mobile = null } = {}) {
  const ctx = await browser.newContext(mobile?{viewport:mobile===true?{width:430,height:900}:mobile,isMobile:true,hasTouch:true,deviceScaleFactor:2,reducedMotion:"reduce"}:{viewport:{width:430,height:900}});
  if (seed) await ctx.addInitScript(items => { if (!sessionStorage.getItem('hm-seeded')) { sessionStorage.setItem('hm-seeded', '1'); localStorage.clear(); for (const [k, v] of Object.entries(items)) localStorage.setItem(k, v); } }, seed);
  if (classic) await ctx.addInitScript(() => { try { if (localStorage.getItem('hm-realtime') === null) localStorage.setItem('hm-realtime', '0') } catch {} });
  const page = await ctx.newPage();
  const problems = [];
  page.on('pageerror', e => problems.push('Page error: ' + e.message));
  page.on('response', r => { if (r.status() >= 400 && new URL(r.url()).hostname === '127.0.0.1') problems.push('Missing file ' + r.status() + ': ' + new URL(r.url()).pathname); });
  page.on('dialog', d => { problems.push('Native browser dialog: ' + d.type() + ' "' + d.message().slice(0, 80) + '"'); d.dismiss(); });
  await page.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await page.goto(URL_BASE, { waitUntil: 'load', timeout: 120000 });
  await page.waitForFunction(() => typeof S === 'object' && S && Array.isArray(S.p), null, { timeout: 60000 });
  await page.evaluate(HELPERS);
  return { ctx, page, problems };
}

// Shared in-page helpers (installed on window.hm).
const HELPERS = `window.hm={
 wait:ms=>new Promise(z=>setTimeout(z,ms)),
 async confirm(){await hm.wait(150);let b=document.getElementById('hmNoticeConfirm');if(document.getElementById('hmNoticeDialog')?.open)b.click();await hm.wait(150)},
 async newCampaign(h){S.tactical=null;switchCampaign(h,true);await hm.confirm();await hm.wait(900);return S.playerHouse},
 fixtureRoster(holder,weights,xp=[]){holder.regiments=legacyRosterFromWeights(weights,xp);return holder},
 setTypeWeight(holder,k,n){let keep=regimentsOf(holder).filter(r=>r.type!==k);holder.regiments=keep.concat(legacyRosterFromWeights(unitNames.map((_,i)=>i===k?n:0)));return holder},
 regimentProblems(){let bad=[],ids=new Set();for(let h of regimentHolders()){if(!Array.isArray(h.regiments)){bad.push(h.name+' has no regiment list');continue}if('units' in h||'army' in h||'regimentXP' in h)bad.push(h.name+' has a legacy roster field');for(let r of h.regiments){if(!/^r[1-9][0-9]*$/.test(r.id)||ids.has(r.id)||Number(r.id.slice(1))>S.regimentSerial)bad.push(h.name+' invalid or duplicate regiment ID '+r.id);ids.add(r.id);if(!Number.isInteger(r.type)||r.type<0||r.type>=unitNames.length)bad.push(h.name+' invalid regiment type');if(!Number.isFinite(r.hp)||!Number.isFinite(r.maxHp)||r.hp<=0||r.hp>r.maxHp||!Number.isFinite(r.xp)||r.xp<0||r.xp>100)bad.push(h.name+' invalid regiment health/XP')}}return bad},
 regimentSnapshot(){return JSON.stringify({serial:S.regimentSerial,p:S.p.map(p=>p.regiments),armies:S.armies.map(a=>[a.id,a.regiments])})},
 async seasons(n){let errs=[];for(let k=0;k<n;k++){try{if(campaignDepth().council)resolveWarCouncil(0);if(campaignDepth().council)resolveWarCouncil(1)}catch(e){errs.push('council: '+e.message)}try{if(pendingDefense())await resolveDefense('auto')}catch(e){errs.push('defense: '+e.message)}if(S.tactical)S.tactical=null;document.querySelectorAll('dialog[open]').forEach(d=>{try{d.close()}catch{}});let before=S.turn;try{let r=advance();if(r?.then)await Promise.race([r,hm.wait(6000)])}catch(e){errs.push('advance: '+e.message)}await hm.wait(80);if(S.turn===before){try{if(pendingDefense())await resolveDefense('auto');if(campaignDepth().council)resolveWarCouncil(0);if(campaignDepth().council)resolveWarCouncil(1);document.querySelectorAll('dialog[open]').forEach(d=>{try{d.close()}catch{}});advance()}catch(e){errs.push('retry: '+e.message)}await hm.wait(80)}}return errs}
}`;

const checks = [];
const check = (name, fn) => checks.push({ name, fn });
function expect(cond, msg) { if (!cond) throw new Error(msg); }

check('clear native visual road arrival at campus',async()=>{let {ctx,page,problems}=await openGame({'metal-advisor-v1':JSON.stringify({on:false,skipped:true})},{classic:false,mobile:true});try{await page.waitForFunction(()=>!startupOverview&&!!mapFrameCache?.canvas,{timeout:180000});let r=await page.evaluate(()=>{let out=[];for(let i of Object.keys(hmExpandedDistrictPlans.plans).map(Number)){let row=hmDistrictPlanData(i),c=row.campus,site=drySettlementSite(i),boxes=hmDistrictRoadBoxes(i),poly=geom.polys[i],clear=q=>pointInPoly(q.x,q.y,poly)&&provinceClearance(q,poly)>.8&&sceneWaterDistance(i,q)>.8&&!boxes.some(b=>hmPointInBox(q,b));if(clear(site)){out.push({i,name:S.p[i].name,old:site,new:site,changed:false});continue}let candidates=[],core=c.coreGround;for(let dx=-10;dx<=10;dx+=.45)for(let dy=-10;dy<=10;dy+=.45){let q={x:site.x+dx,y:site.y+dy};if(q.x<core.l+.4||q.x>core.r-.4||q.y<core.t+.4||q.y>core.b-.4||!clear(q))continue;let uv=civicCampusUV(...Object.values(civicUnproject((q.x-c.origin[0])/c.peak,(q.y-c.origin[1])/c.peak)),c.turn),distance=Math.hypot(dx,dy),score=distance+Math.max(0,uv[1])*.3;candidates.push({q,score,distance})}candidates.sort((a,b)=>a.score-b.score);let best=candidates[0];out.push({i,name:S.p[i].name,old:site,new:best?.q||null,distance:best?.distance,changed:true,count:candidates.length})}return out});fs.writeFileSync(process.env.READABILITY_PROOF,JSON.stringify(r,null,2));console.log(JSON.stringify(r));expect(r.length===54&&r.every(q=>q.new&&Number.isFinite(q.new.x)&&Number.isFinite(q.new.y))&&!problems.length,'missing clear native road approach '+JSON.stringify({missing:r.filter(q=>!q.new),problems}));return 'real visual road origin outside every fixed campus ground envelope';}finally{await ctx.close()}});
// ---------- run ----------
let failed = 0;
const started = Date.now();
for (const [i, c] of checks.entries()) {
  if (i % PARTS !== PART - 1) continue;
  if (ONLY.length && !ONLY.some(o => c.name.includes(o))) continue;
  const t0 = Date.now();
  try {
    const note = await c.fn();
    console.log(`PASS  ${c.name}${note ? '  · ' + note : ''}  (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  } catch (e) {
    failed++;
    console.log(`FAIL  ${c.name}\n      ${String(e.message || e).slice(0, 600)}`);
  }
}
await browser.close();
server.close();
console.log(`\n${failed ? failed + ' check(s) FAILED' : 'All checks passed'} in ${((Date.now() - started) / 1000).toFixed(0)}s`);
process.exit(failed ? 1 : 0);
