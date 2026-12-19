#!/usr/bin/env node
// House Metal safety check. Run before pushing a change:
//   npm install          (once; installs Playwright)
//   npx playwright install chromium   (once, if you don't set CHROME_PATH)
//   npm run check        (or: node tests/check.mjs)
// Options: CHROME_PATH=/path/to/chrome  SEASONS=8  ONLY=name,name
// Exit code 0 = every check passed. Takes a few minutes.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(import.meta.url);
let playwright;
try { playwright = require(process.env.PLAYWRIGHT_PATH || 'playwright'); }
catch { console.error('Playwright is missing. Run: npm install   (then npx playwright install chromium)'); process.exit(2); }

const SEASONS = Number(process.env.SEASONS || 8);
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
async function openGame(seed) {
  const ctx = await browser.newContext({ viewport: { width: 430, height: 900 } });
  if (seed) await ctx.addInitScript(items => { if (!sessionStorage.getItem('hm-seeded')) { sessionStorage.setItem('hm-seeded', '1'); localStorage.clear(); for (const [k, v] of Object.entries(items)) localStorage.setItem(k, v); } }, seed);
  const page = await ctx.newPage();
  const problems = [];
  page.on('pageerror', e => problems.push('Page error: ' + e.message));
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
 async seasons(n){let errs=[];for(let k=0;k<n;k++){try{if(campaignDepth().council)resolveWarCouncil(0)}catch(e){errs.push('council: '+e.message)}try{if(pendingDefense())resolveDefense('auto')}catch(e){errs.push('defense: '+e.message)}if(S.tactical)S.tactical=null;document.querySelectorAll('dialog[open]').forEach(d=>{try{d.close()}catch{}});let before=S.turn;try{let r=advance();if(r?.then)await Promise.race([r,hm.wait(6000)])}catch(e){errs.push('advance: '+e.message)}await hm.wait(80);if(S.turn===before){try{if(pendingDefense())resolveDefense('auto');if(campaignDepth().council)resolveWarCouncil(0);document.querySelectorAll('dialog[open]').forEach(d=>{try{d.close()}catch{}});advance()}catch(e){errs.push('retry: '+e.message)}await hm.wait(80)}}return errs}
}`;

const checks = [];
const check = (name, fn) => checks.push({ name, fn });
function expect(cond, msg) { if (!cond) throw new Error(msg); }

// ---------- 1. Static source checks (no browser) ----------
check('version numbers match', async () => {
  const s = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
  const meta = s.match(/name="house-metal-version" content="([^"]+)"/)?.[1];
  const badge = s.match(/class="badge2">V([^<]+)</)?.[1];
  const konst = s.match(/const version="([^"]+)"/)?.[1];
  expect(meta && meta === badge && meta === konst, `meta ${meta}, badge ${badge}, version constant ${konst}`);
  return `v${meta}`;
});
check('no native alert/confirm/prompt in code', async () => {
  const s = fs.readFileSync(path.join(root, 'index.html'), 'utf8').replace(/data:[a-z]+\/[a-z+.-]+;base64,[A-Za-z0-9+/=]+/g, '');
  const hits = [...s.matchAll(/(?<![\w.$])(?:window\.)?(alert|confirm|prompt)\(/g)].map(m => m[1]);
  expect(!hits.length, `found ${hits.length}: ${[...new Set(hits)].join(', ')}`);
});

// ---------- 2. Game loads ----------
check('game loads without errors', async () => {
  const { ctx, page, problems } = await openGame();
  const info = await page.evaluate(() => ({ houses: PLAYABLE_HOUSES.length, provinces: S.p.length, version: document.querySelector('.badge2')?.textContent }));
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  return `${info.provinces} provinces, ${info.houses} playable houses, ${info.version}`;
});

// ---------- 3. Every playable house starts correctly ----------
check('new campaign for every playable house', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    let out = [];
    for (const h of PLAYABLE_HOUSES) {
      await hm.newCampaign(h);
      let name = canonicalHouseNames[h], own = S.p.filter(p => p.owner === 0).length, cap = playerCapital(), lords = Object.values(S.heroes).filter(x => !x.officer).map(x => x.name), armies = S.armies.filter(a => a.owner === 0).length;
      let bad = [];
      if (S.playerHouse !== h) bad.push('house not selected');
      if (own < 5) bad.push(own + ' provinces');
      if (S.p[cap]?.owner !== 0) bad.push('capital not owned');
      if (lords.length !== 4) bad.push(lords.length + ' lords');
      if (!armies) bad.push('no armies');
      if (S.factionSchema !== 5) bad.push('schema ' + S.factionSchema);
      out.push({ name, own, lords: lords.join('/'), bad });
    }
    return out;
  });
  await ctx.close();
  const failed = res.filter(r => r.bad.length);
  expect(!problems.length, problems.join(' | '));
  expect(!failed.length, failed.map(r => r.name + ': ' + r.bad.join(', ')).join('; '));
  return res.map(r => `${r.name} ${r.own}`).join(', ');
});

// ---------- 4. Seasons run cleanly, AI stays within the rules ----------
for (const [label, house] of [['Metal', 0], ['Shade', 14]]) {
  check(`${SEASONS} seasons as ${label}`, async () => {
    const { ctx, page, problems } = await openGame();
    const res = await page.evaluate(async ({ house, n }) => {
      await hm.newCampaign(house);
      let start = S.turn, errs = await hm.seasons(n), bad = [];
      for (const a of S.armies) {
        if (a.units.some(x => !Number.isFinite(x) || x < 0)) bad.push('bad troop count in ' + a.name);
        if (!S.p[a.loc]) bad.push('army off map ' + a.name);
        if (a.aiOfficer) { let info = officerRankInfo(a.aiOfficer), types = a.units.filter(x => x > 0).length; if (armySize(a) > info.soldiers || types > info.cap) bad.push(a.name + ' over officer cap'); }
      }
      for (const p of S.p) { if (!(p.owner >= 0 && p.owner <= NEUTRAL)) bad.push('bad owner at ' + p.name); if (p.units.some(x => !Number.isFinite(x) || x < 0)) bad.push('bad garrison at ' + p.name); }
      if (!Number.isFinite(S.gold)) bad.push('gold is ' + S.gold);
      return { turns: S.turn - start, errs, bad: bad.slice(0, 5), own: S.p.filter(p => p.owner === 0).length };
    }, { house, n: SEASONS });
    await ctx.close();
    expect(!problems.length, problems.join(' | '));
    expect(!res.errs.length, res.errs.join(' | '));
    expect(!res.bad.length, res.bad.join(' | '));
    expect(res.turns >= SEASONS, `only ${res.turns} of ${SEASONS} seasons advanced`);
    return `${res.turns} seasons, ${res.own} provinces`;
  });
}

// ---------- 5. A battle: deploy, weapons, group move, enemy turn, withdraw ----------
check('tactical battle flow', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    await hm.newCampaign(0);
    let A = S.armies.find(a => a.owner === 0 && a.commander === 'Mark'), bad = [];
    let target = neighbors(A.loc).find(i => S.p[i].owner === NEUTRAL);
    if (target === undefined) return { bad: ['no unclaimed neighbour to attack'] };
    A.mp = 5; sel = A.loc; selectedArmy = A.id; startTactical(target); await hm.wait(700);
    let t = S.tactical; if (!t) return { bad: ['battle did not start'] };
    beginEngagement(); await hm.wait(300);
    if (t.deploying) bad.push('still deploying');
    let lord = t.units.find(u => u.hero === 'Mark'); selectedUnit = lord.id; renderTactical(); await hm.wait(200);
    if (document.querySelectorAll('.weaponCompare .weaponCard').length < 2) bad.push('weapon cards missing');
    const srcBefore = tacticalTile(lord.x,lord.y)?.querySelector('.battleSprite')?.getAttribute('src');
    switchLordWeapon(); await hm.wait(150);
    const srcAfter = tacticalTile(lord.x,lord.y)?.querySelector('.battleSprite')?.getAttribute('src');
    if (lord.lordWeaponSlot !== 1 || !srcBefore || srcBefore === srcAfter || srcAfter !== secondaryWeaponArt.Mark.sprite) bad.push('switch did not update Mark’s in-hand art');
    if (weaponCanSwitch(t,lord)) bad.push('weapon switch cooldown missing');
    let mine = alive(t).filter(u => u.side === 0 && !u.hero && !u.officerArmyId).slice(0, 2);
    if (mine.length === 2) { selectedUnit = null; battleGroup = []; inspectedBattleTile = null; await battleTap(mine[0].x, mine[0].y); await battleTap(mine[1].x, mine[1].y); if (battleGroupUnits(t).length !== 2) bad.push('group select failed'); battleGroup = []; selectedUnit = null; }
    let round = t.round; await enemyTurn(); await hm.wait(500);
    if (S.tactical === t && t.round !== round + 1) bad.push('enemy turn did not finish (round ' + t.round + ')');
    if (S.tactical === t && lord.n > 0 && !lord.routed && !lord.waiting && weaponCanSwitch(t,lord)) {
      selectedUnit = lord.id; renderTactical(); switchLordWeapon(); await hm.wait(150);
      const restored = tacticalTile(lord.x,lord.y)?.querySelector('.battleSprite')?.getAttribute('src');
      if (lord.lordWeaponSlot !== 0 || restored !== srcBefore) bad.push('switch back did not restore primary art');
    }
    let pos = alive(t).map(u => u.x + ',' + u.y); if (new Set(pos).size !== pos.length) bad.push('units stacked on one tile');
    if (S.tactical) { retreatTactical(); await hm.confirm(); await hm.wait(1500); }
    if (S.tactical) bad.push('withdraw did not end the battle');
    return { bad };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
});

// ---------- 6. Troop reserves keep XP and cost half pay ----------
check('troop reserves', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    await hm.newCampaign(0);
    let a = S.armies.find(x => x.owner === 0 && x.commander === 'Mark'), p = S.p[a.loc], k = a.units.findIndex(n => n >= 20), bad = [];
    sel = a.loc; selectedArmy = a.id; veteranPool(a)[k] = 40; let up = upkeep(p), garrison = JSON.stringify(p.units), mp = a.mp;
    reserveDeposit(a.id, k, 20);
    if (p.reserve?.units[k] !== 20 || p.reserve.regimentXP[k] !== 40) bad.push('deposit lost troops or XP');
    if (JSON.stringify(p.units) !== garrison) bad.push('garrison changed');
    if (a.mp !== mp) bad.push('deposit cost movement');
    if (upkeep(p) - up !== Math.ceil(20 * unitPay[k] * .65 * .5)) bad.push('reserve pay is not half pay');
    reserveWithdraw(a.id, k, 20);
    if (reserveTotal(p) !== 0 || veteranPool(a)[k] !== 40) bad.push('pick-up lost XP');
    return { bad };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
});

// ---------- 7. Old saves load with every province owner preserved ----------
const fixtureDir = path.join(root, 'tests', 'fixtures');
for (const file of fs.existsSync(fixtureDir) ? fs.readdirSync(fixtureDir).filter(f => f.endsWith('.json.gz')).sort() : []) {
  check(`old save loads: ${file.replace('.json.gz', '')}`, async () => {
    const fx = JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(fixtureDir, file))));
    const raw = JSON.stringify(fx.save), h = fx.house;
    const { ctx, page, problems } = await openGame({ ['metal-v1-house-' + h]: raw, 'metal-v1': raw });
    const res = await page.evaluate(async ({ old, h }) => {
      if (S.playerHouse !== h) { S.tactical = null; switchCampaign(h, false); await hm.wait(800); }
      // Unclaimed land was house 13 (schema 3) or 14 (schema 4); it is now NEUTRAL.
      let oldNeutral = old.factionSchema === 3 ? 13 : old.factionSchema === 4 ? 14 : NEUTRAL;
      let moved = old.p.map((p, i) => (p.owner === oldNeutral ? NEUTRAL : p.owner) === S.p[i].owner ? null : S.p[i].name).filter(Boolean);
      // Approved identity replacement: verify Mordren inherits Edwin's record rather than counting the intentional rename as a loss.
      const currentLordName = n => n === 'Edwin Marlowe' ? 'Mordren Hollow' : n;
      let lords = Object.keys(old.heroes).filter(n => !S.heroes[currentLordName(n)]);
      if (old.heroes['Edwin Marlowe']) {
        const before = old.heroes['Edwin Marlowe'], after = S.heroes['Mordren Hollow'];
        if (!after || after.name !== 'Mordren Hollow' || after.level !== before.level || (before.xp != null && after.xp !== before.xp) || S.heroes['Edwin Marlowe']) lords.push('Mordren Hollow (migration did not retain identity/progress)');
        if (S.armies.some(a => a.commander === 'Edwin Marlowe')) lords.push('Mordren Hollow (stale army commander)');
      }
      let errs = await hm.seasons(1);
      return { house: S.playerHouse, schema: S.factionSchema, turn: [old.turn, S.turn], moved, lords, errs };
    }, { old: fx.save, h });
    await ctx.close();
    expect(!problems.length, problems.join(' | '));
    expect(res.house === h, `loaded house ${res.house}, expected ${h}`);
    expect(res.schema === 5, `schema ${res.schema}`);
    expect(!res.moved.length, `province owners changed: ${res.moved.slice(0, 5).join(', ')}`);
    expect(!res.lords.length, `lords lost: ${res.lords.join(', ')}`);
    expect(!res.errs.length, res.errs.join(' | '));
    return `from v${fx.version}, turn ${res.turn[0]} → ${res.turn[1]}`;
  });
}

// ---------- run ----------
let failed = 0;
const started = Date.now();
for (const c of checks) {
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
