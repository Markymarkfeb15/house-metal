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

check('every art file is present and used', async () => {
  const s = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
  const refs = new Set(s.match(/assets\/art\/[0-9a-f]{16}\.webp/g) || []);
  const files = new Set(fs.readdirSync(path.join(root, 'assets/art')).map(f => 'assets/art/' + f));
  const missing = [...refs].filter(r => !files.has(r)), unused = [...files].filter(f => !refs.has(f));
  const embedded = (s.match(/[A-Za-z0-9+\/]{2000,}/g) || []).length;
  expect(!missing.length, 'missing: ' + missing.slice(0, 5).join(', '));
  expect(!unused.length, 'unused: ' + unused.slice(0, 5).join(', '));
  expect(!embedded, embedded + ' large images are still embedded in index.html');
  expect(fs.statSync(path.join(root, 'index.html')).size < 3e6, 'index.html is over 3 MB');
  return `${refs.size} art files, index.html ${(fs.statSync(path.join(root, 'index.html')).size / 1e6).toFixed(1)} MB`;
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
      let before = S.p.map(q => q.b.slice()), start = S.turn, errs = await hm.seasons(n), bad = [];
      S.p.forEach((q, i) => q.b.forEach((lv, k) => { if (k && lv > (before[i][k] || 0) && buildingCastleNeed(k, lv) > territoryCastleLevel(q)) bad.push(houses[q.owner] + ' raised ' + buildings[k][0] + ' to ' + lv + ' above its castle at ' + q.name) }));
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
// ---------- DEV-047. The campaign can be won (crowned) and lost (fallen) ----------
check('campaign victory and defeat', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    let bad = [];
    const check = (ok, msg) => { if (!ok) bad.push(msg) };
    const endOpen = () => document.getElementById('campaignEnd')?.open;
    const closeEnd = () => { let d = document.getElementById('campaignEnd'); if (d.open) d.close() };
    await hm.newCampaign(0);
    let need = crownNeed(), seat = playerCapital();
    check(need === Math.ceil(S.p.length * .6), 'crown needs ' + need + ' provinces');
    openRealmMenu(); check(/Claim to the crown/.test(document.getElementById('drawerExtra').textContent), 'crown progress missing from the royal council'); closePanel();
    // Hold exactly the share needed, seat included.
    let held = () => S.p.filter(own).length;
    for (let i = 0; i < S.p.length && held() < need; i++) if (S.p[i].owner !== 0) S.p[i].owner = 0;
    campaignEndSeason();
    check(S.crownClaim === S.turn && S.crowned == null, 'council did not convene at ' + held() + ' provinces');
    let spare = S.p.findIndex((p, i) => own(p) && i !== seat); S.p[spare].owner = NEUTRAL;
    campaignEndSeason();
    check(S.crownClaim == null, 'claim did not lapse below the share');
    S.p[spare].owner = 0; campaignEndSeason(); S.turn++;
    S.p[seat].owner = NEUTRAL; campaignEndSeason();
    check(S.crowned == null && S.crownClaim == null, 'crowned without the home seat');
    S.p[seat].owner = 0; campaignEndSeason();
    check(S.crowned == null, 'crowned after a single season'); S.turn++; campaignEndSeason();
    check(S.crowned === S.turn, 'not crowned after holding a full season');
    check(S.chronicle.some(e => e.kind === 'Crowned'), 'crowning missing from the chronicle');
    render(); await hm.wait(200);
    check(endOpen() && /is crowned/.test(document.getElementById('campaignEnd').textContent), 'victory screen not shown');
    closeEnd(); render(); await hm.wait(200);
    check(!endOpen(), 'victory screen shown twice');
    save(); check(JSON.parse(localStorage.getItem('metal-v1')).crowned === S.crowned, 'save lost the crowning');
    let turn = S.turn, errs = await hm.seasons(1);
    check(!errs.length && S.turn === turn + 1, 'campaign did not continue after the crowning: ' + errs.join(' | '));
    check(!endOpen(), 'victory screen reappeared next season');
    // Defeat: the house loses every province.
    await hm.newCampaign(0); closeEnd();
    check(S.crowned == null && S.defeated == null, 'new campaign kept the old ending');
    S.p.forEach(p => { if (own(p)) p.owner = NEUTRAL }); render(); await hm.wait(200);
    check(S.defeated === S.turn, 'house with no provinces not defeated');
    check(endOpen() && /has fallen/.test(document.getElementById('campaignEnd').textContent), 'defeat screen not shown');
    check(/Choose house/.test(document.querySelector('#campaignEnd .campaignEndPrimary')?.textContent || ''), 'defeat screen has no new-game button');
    closeEnd(); turn = S.turn; advance(); await hm.wait(200);
    check(S.turn === turn && endOpen(), 'a fallen house could end the season');
    closeEnd();
    return { bad, need };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
  return `crowned at ${res.need} provinces held a full season; fallen with none`;
});

// ---------- DEV-043. Arcane studies: battle mages strike harder and train faster ----------
check('Arcane studies strengthens battle mages', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    await hm.newCampaign(0);
    let bad = [], A = S.armies.find(a => a.owner === 0 && a.commander === 'Mark'), keep = A.units.slice();
    const check = (ok, msg) => { if (!ok) bad.push(msg) };
    check(!S.research.includes(3), 'new campaign already has Arcane studies');
    A.units = A.units.map(() => 0); A.units[4] = 40;
    let mageOff = armyPower(A); S.research.push(3); let mageOn = armyPower(A); S.research.pop();
    A.units = A.units.map(() => 0); A.units[0] = 40;
    let swordOff = armyPower(A); S.research.push(3); let swordOn = armyPower(A); S.research.pop();
    A.units = keep; sync?.(A);
    check(Math.abs(mageOn / mageOff - 1.25) < .001, 'mage army power ×' + (mageOn / mageOff).toFixed(3) + ', expected ×1.25');
    check(Math.abs(swordOn / swordOff - 1) < .001, 'Arcane studies changed non-mage power');
    let cap = playerCapital(), p = S.p[cap]; sel = cap; S.gold = 99999;
    const ready = globalThis.troopRecruitmentReady; globalThis.troopRecruitmentReady = () => true;
    const trainTime = () => { p.training = []; p.b[3] = Math.max(p.b[3], 3); if (!recruitAllowed(p, 4)) return null; recruit(4); return p.training.at(-1)?.left };
    let before = trainTime(); S.research.push(3); let after = trainTime(); S.research.pop(); p.training = []; globalThis.troopRecruitmentReady = ready;
    check(before === 2 && after === 1, 'mage training seasons ' + before + ' → ' + after + ', expected 2 → 1');
    let target = neighbors(A.loc).find(i => S.p[i].owner === NEUTRAL);
    A.mp = 5; sel = A.loc; selectedArmy = A.id; startTactical(target); await hm.wait(700);
    let t = S.tactical; if (!t) return { bad: [...bad, 'battle did not start'] };
    let u = alive(t).find(x => x.side === 0 && !x.hero), v = alive(t).find(x => x.side !== 0 && !x.hero), type = u.type;
    u.type = 4; let dOff = damage(t, u, v, { uncapped: true }); S.research.push(3); let dOn = damage(t, u, v, { uncapped: true }); S.research.pop(); u.type = type;
    check(dOn > dOff * 1.2, 'commanded-battle mage damage ' + dOff.toFixed(2) + ' → ' + dOn.toFixed(2));
    let enemy = alive(t).find(x => x.side !== 0 && !x.hero), et = enemy.type; enemy.type = 4; let target2 = alive(t).find(x => x.side === 0);
    let eOff = damage(t, enemy, target2, { uncapped: true }); S.research.push(3); let eOn = damage(t, enemy, target2, { uncapped: true }); S.research.pop(); enemy.type = et;
    check(Math.abs(eOn - eOff) < 1e-9, 'Arcane studies also strengthened enemy mages');
    openRoyalPanel('Research'); await hm.wait(200);
    check(/Battle mages strike 25% harder/.test(document.getElementById('panel')?.textContent || document.body.textContent), 'Research tab does not describe Arcane studies');
    return { bad, ratio: mageOn / mageOff, dmg: dOn / dOff };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
  return `mage power ×${res.ratio.toFixed(2)}, battle damage ×${res.dmg.toFixed(2)}`;
});

// ---------- DEV-044. Armies sharing a province stack into one banner when zoomed out ----------
check('stacked army banners', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    await hm.newCampaign(0); try { toggleAdvisor() } catch {}
    let bad = [];
    const check = (ok, msg) => { if (!ok) bad.push(msg) };
    let A = S.armies.find(a => a.owner === 0 && a.commander === 'Mark'), B = S.armies.find(a => a.owner === 0 && a !== A && !S.heroes[a.commander]) || S.armies.find(a => a.owner === 0 && a !== A);
    if (!B) return { bad: ['no second army'] };
    B.loc = A.loc; B.mapPos = null; selectedArmy = null; march = false;
    const visibleHits = () => armyHits.filter(h => h.id === A.id || h.id === B.id || h.stack?.includes(A.id));
    setZoom(1.5); jumpArmy(A.id); setZoom(1.5); selectedArmy = null; march = false; draw(); await hm.wait(300);
    let hs = visibleHits();
    check(hs.length === 1 && hs[0].stack?.length === 2 && hs[0].stack.includes(B.id), 'armies in one province did not stack when zoomed out');
    check(hs[0]?.id === A.id, 'stack should show the lord Mark on top');
    let r = c.getBoundingClientRect(), h = hs[0], x = r.left + h.x / MAPW * r.width, y = r.top + h.y / MAPH * r.height;
    mapTap(x, y); await hm.wait(200);
    let picker = document.getElementById('stackPicker');
    check(picker && picker.querySelectorAll('button').length === 2, 'tapping a stack did not list its armies');
    picker?.querySelector('button[data-army="' + B.id + '"]')?.click(); await hm.wait(200);
    check(selectedArmy === B.id && !document.getElementById('stackPicker'), 'choosing from the list did not select that army');
    draw(); check(visibleHits()[0]?.id === B.id, 'the selected army should sit on top of its stack');
    mapTap(x, y); await hm.wait(150); document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })); await hm.wait(100);
    check(!document.getElementById('stackPicker'), 'Escape did not close the list');
    setZoom(STACK_ZOOM); jumpArmy(A.id); draw(); await hm.wait(200);
    check(armyHits.some(h => h.id === A.id) && armyHits.some(h => h.id === B.id) && !armyHits.some(h => h.stack), 'armies should show separately at ' + STACK_ZOOM * 100 + '% zoom');
    return { bad };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
});

// ---------- DEV-045. Research tree: three branches of four tiers, AI research and every effect ----------
check('research tree', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    await hm.newCampaign(0); try { toggleAdvisor() } catch {}
    let bad = [];
    const check = (ok, msg) => { if (!ok) bad.push(msg) };
    const near = (a, b, msg) => check(Math.abs(a - b) <= .01 * Math.max(1, Math.abs(b)), msg + ': ' + a + ' vs ' + b);
    const withTech = (i, fn) => { S.research.push(i); try { return fn() } finally { S.research.splice(S.research.lastIndexOf(i), 1) } };
    check(techs.length === 12 && techBranches.every(b => b.techs.length === 4) && new Set(techBranches.flatMap(b => b.techs)).size === 12, 'tree is not 3 branches of 4 distinct techs');
    S.gold = 99999;
    check(/Requires Crop rotation/.test(researchBlock(1)), 'Trade guilds should need Crop rotation');
    check(researchBlock(0) === '' && researchBlock(2) === '' && researchBlock(3) === '', 'tier-1 techs should be open');
    research(1); check(!S.project, 'locked tech could be researched');
    research(0); check(S.project?.i === 0 && /underway/.test(researchBlock(2)), 'second project allowed with one slot');
    let cap = playerCapital(), p = S.p[cap], A = S.armies.find(a => a.owner === 0 && a.commander === 'Mark');
    near(withTech(1, () => income(p)) / income(p), 1.2, 'Trade guilds income');
    let cost = governorBuildCost(p, 2), dur = constructionDuration(p, 2);
    near(withTech(4, () => governorBuildCost(p, 2)), Math.ceil(buildings[2][1] * (p.b[2] + 1) * (1 - governorBenefits(p).buildCost) * .8), 'Master builders cost');
    check(withTech(4, () => constructionDuration(p, 2)) === Math.max(1, dur - 1), 'Master builders duration');
    check(withTech(6, () => armyPay(A)) <= Math.ceil(armyPay(A) * .8) + 1 && withTech(6, () => armyPay(A)) < armyPay(A), 'Logistics pay');
    let at = A.loc; A.loc = S.p.findIndex((q, i) => q.owner !== 0 && !neighbors(i).some(j => S.p[j].owner === 0)); let cut = campaignSupply(A).delta, cutL = withTech(6, () => campaignSupply(A).delta); A.loc = at;
    check(cut < 0 && cutL === Math.round(cut / 2), 'Logistics supply loss ' + cut + ' → ' + cutL);
    check(siegeRate(0, 5) === 1 && withTech(7, () => siegeRate(0, 5)) === 2, 'Siege engineers rate');
    near(withTech(9, () => governorAutoDefense(cap)) / governorAutoDefense(cap), 1.2, 'Wardcraft defence');
    check(withTech(8, () => { armySeason(); return A.mp }) === 3 && maxMP(0) === 2, 'Forced march movement');
    armySeason();
    check(withTech(11, () => researchSlots()) === 2 && withTech(11, () => researchBlock(2)) === '', 'Grand council second slot');
    withTech(11, () => { research(2); check(S.project2?.i === 2, 'second project did not start') });
    let far = S.p.findIndex((q, i) => q.owner !== 0 && !localReport(i) && S.p.some((r, j) => r.owner === 0 && neighbors(j).some(k => neighbors(k).includes(i))));
    if (far >= 0) check(withTech(10, () => localReport(far)), 'Spymasters reports');
    openRoyalPanel('Research'); await hm.wait(200);
    let txt = document.getElementById('panel')?.textContent || '';
    check(/Economy/.test(txt) && /Military/.test(txt) && /Arcane & State/.test(txt) && /Tier 4/.test(txt) && /Locked/.test(txt), 'Research tab does not show the three branches');
    check(/Spymasters reveal/.test(txt) && !/Intelligence/.test(txt), 'rival intelligence shown without Spymasters');
    let h = [...Array(NEUTRAL).keys()].find(x => x > 0 && S.p.some(q => q.owner === x));
    let q = S.p.find(x => x.owner === h); let g0 = governorAIGrossIncome(q); S.aiResearch = { [h]: [0, 1] }; near(governorAIGrossIncome(q) / g0, 1.2, 'AI Trade guilds'); S.aiResearch = {};
    S.research = []; S.project = null; S.project2 = null;
    let errs = await hm.seasons(12);
    check(!errs.length, errs.join('; '));
    let learned = Object.values(S.aiResearch || {}).reduce((n, v) => n + v.length, 0);
    check(learned >= 5, 'AI houses learned only ' + learned + ' techs in 12 seasons');
    check(Object.entries(S.aiResearch || {}).every(([hh, v]) => v.every(i => techPrereq(i) === null || v.includes(techPrereq(i)))), 'AI skipped a prerequisite');
    let r = advisorEngine().research; check(r.every(x => x.t), 'Orrin research advice broken');
    return { bad, learned };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
  return `AI houses learned ${res.learned} techs in 12 seasons`;
});

// ---------- Every research option and every building level must do something ----------
// Arcane studies cost 600 G for years and did nothing (DEV-043). This check buys each tech and each building level and
// confirms the number it promises changes. A new tech needs a probe below; a new building level needs a measurable effect.
// Building levels known to do nothing yet (none since v0.104.57). List one here only while its effect is being decided.
const KNOWN_NO_EFFECT = [];
check('every research and building level has an effect', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async (known) => {
    await hm.newCampaign(0); try { toggleAdvisor() } catch {}
    let bad = [], cap = playerCapital(), p = S.p[cap], A = S.armies.find(a => a.owner === 0 && a.commander === 'Mark');
    S.gold = 1e6;
    // --- research: each tech changes the number its card promises ---
    let t = territoryOf(cap); t.members.forEach(i => { S.p[i].owner = 0 });
    let mages = { ...A, units: A.units.map((_, i) => i === 4 ? 40 : 0) };
    const probes = {
      'Crop rotation': () => food(p),
      'Trade guilds': () => income(p),
      'Military drill': () => autoAttackBonus(0),
      'Arcane studies': () => armyPower(mages),
      'Master builders': () => governorBuildCost(p, 2),
      'Royal mint': () => unifiedTerritory(p) ? income(p) : NaN,
      'Logistics': () => armyPay(A),
      'Siege engineers': () => siegeRate(0, 5),
      'Forced march': () => maxMP(0),
      'Wardcraft': () => governorAutoDefense(cap),
      'Spymasters': () => S.p.filter((q, i) => localReport(i)).length,
      'Grand council': () => researchSlots(),
    };
    if (typeof techEffects !== 'undefined' && techEffects.length !== techs.length) bad.push(techs.length + ' techs but ' + techEffects.length + ' effect descriptions');
    let saved = S.research.slice(); S.research = [];
    for (const [name] of techs) {
      let f = probes[name], i = techs.findIndex(x => x[0] === name);
      if (!f) { bad.push('no probe for the tech "' + name + '": add one to this check'); continue }
      let off = f(); S.research = [i]; let on = f(); S.research = [];
      if (!Number.isFinite(off) || !Number.isFinite(on)) bad.push(name + ': probe unusable (' + off + ' → ' + on + ')');
      else if (on === off) bad.push(name + ' changes nothing (' + off + ')');
    }
    S.research = saved;
    // --- buildings: each level changes at least one gameplay number (not just running costs or its own upgrade time) ---
    const probe = k => {
      let v = { income: income(p), food: food(p), strength: Math.round(strength(p) * 1000), garrison: standingGarrison(p), capacity: capacity(p), slots: buildingSlotLimit(p),
        officers: officerCapacity(), academy: JSON.stringify(officerAcademy(cap)), defence: Math.round(governorAutoDefense(cap) * 1000), tower: towerAutoFactor(cap),
        outlaws: JSON.stringify(outlawGuard(cap)), reports: S.p.map((q, i) => localReport(i) ? 1 : 0).join(''), trainSlots: trainingSlots(p), equipment: JSON.stringify(lordEquipment(S.heroes.Mark)) };
      for (let j = 0; j < buildings.length; j++) if (j !== k) v['time' + j] = constructionDuration(p, j);
      for (let i = 0; i < unitNames.length; i++) { v['ready' + i] = troopRecruitmentReady(p, i); v['amount' + i] = recruitAmount(p, i) }
      return v;
    };
    let orig = p.b.slice(), branch = p.branch, dead = [], levels = 0;
    for (let k = 0; k < buildings.length; k++) {
      let max = 6;
      for (let L = 1; L <= max; L++) {
        p.b = orig.slice(); if (k !== 0) p.b[0] = 6; if (k === 3) p.branch = branch || 'Sword';
        p.b[k] = L - 1; let a = probe(k); p.b[k] = L; let c = probe(k); levels++;
        if (!Object.keys(a).some(x => a[x] !== c[x])) dead.push(buildings[k][0] + ' ' + L);
      }
    }
    // DEV-049 effects: Stables +5 cavalry and Mage tower +3 mages per level above 1; Barracks 4 and 6 add training slots.
    const at = (k, L, f) => { p.b = orig.slice(); p.b[0] = 6; p.b[3] = Math.max(1, p.b[3]); p.b[k] = L; return f() };
    let cav = at(5, 6, () => recruitAmount(p, 3)) - at(5, 1, () => recruitAmount(p, 3)), mag = at(6, 6, () => recruitAmount(p, 4)) - at(6, 1, () => recruitAmount(p, 4));
    let slotsBy = [0, 1, 2, 3, 4, 5, 6].map(L => at(3, L, () => trainingSlots(p))).join(',');
    if (cav < 25) bad.push('Stables 6 adds ' + cav + ' cavalry per recruitment over Stables 1, expected at least 25');
    if (mag < 15) bad.push('Mage tower 6 adds ' + mag + ' mages per recruitment over level 1, expected at least 15');
    if (slotsBy !== '1,2,3,3,4,4,5') bad.push('training slots by Barracks level ' + slotsBy + ', expected 1,2,3,3,4,4,5');
    p.b = orig; p.branch = branch;
    // Rival houses use the same buildings: bigger batches from Barracks 4/6, extra cavalry and mages, and they build them.
    { let q = { ...p, b: [5, 0, 0, 6, 0, 4, 3, 0] }, u = [10, 0, 0, 20, 5, 0, 0], v = rivalBuildingBonus(q, u);
      if (v[3] !== 20 + 15 || v[4] !== 5 + 6 || v[0] !== 10) bad.push('rival batch bonus ' + v.join(',') + ', expected 10,0,0,35,11,0,0');
      if (rivalBuildingBonus(q, [10, 0, 0, 0, 0, 0, 0])[3] !== 0) bad.push('rival batch without cavalry gained cavalry');
      if (Math.abs(rivalBarracksFactor(q) - 5 / 3) > 1e-9 || rivalBarracksFactor({ ...q, b: [5, 0, 0, 3, 0, 0, 0, 0] }) !== 1) bad.push('rival Barracks batch factor wrong'); }
    { let h = houses.indexOf('Sun'), lands = S.p.map((q, i) => q.owner === h ? i : -1).filter(i => i >= 0);
      if (h > 0 && lands.length) {
        let keep = lands.map(i => S.p[i].b.slice()), k = kingdomState(), proj = k.projects[h], gold = S.rivalTreasury[h], turn = S.turn;
        lands.forEach(i => { let q = S.p[i]; q.b = [5, 1, 1, 3, 2, 0, 0, 3]; q.branch = q.branch || 'Sword' }); delete k.projects[h]; S.rivalTreasury[h] = 4000; S.turn = Math.max(S.turn, 6);
        kingdomBuild(h, lands); let chosen = k.projects[h];
        if (chosen?.b !== 5) bad.push('Sun Horsemen (55% cavalry) chose ' + (chosen ? buildings[chosen.b][0] : 'nothing') + ' instead of Stables');
        lands.forEach((i, n) => { S.p[i].b = keep[n] }); if (proj) k.projects[h] = proj; else delete k.projects[h]; S.rivalTreasury[h] = gold; S.turn = turn;
      } else bad.push('House Sun missing from a new campaign'); }
    // Castle rules (Mark, 2026-12-20): no building above its castle, Stables and Mage towers need a level 2 castle,
    // castles reach level 6, and buildings already above their castle are kept but cannot be upgraded.
    { const blocked = (k, castle, levels) => { p.b = orig.slice(); p.jobs = []; Object.assign(p.b, levels, { 0: castle }); return buildingUpgradeInfo(p, k).blockers.some(x => /castle at level/.test(x)) };
      if (!blocked(5, 1, {}) || blocked(5, 2, {})) bad.push('Stables should need a level 2 castle');
      if (!blocked(6, 1, {}) || blocked(6, 2, {})) bad.push('Mage tower should need a level 2 castle');
      if (blocked(1, 1, { 1: 0 })) bad.push('a first Farm should not need a higher castle');
      if (!blocked(1, 2, { 1: 2 }) || blocked(1, 3, { 1: 2 })) bad.push('Farm 3 should need castle 3');
      if (!blocked(2, 2, { 2: 4 })) bad.push('a Market above its castle could still be upgraded');
      p.b = orig.slice(); p.b[0] = 5; p.jobs = []; let up = buildingUpgradeInfo(p, 0); p.b[0] = 6; let top = buildingUpgradeInfo(p, 0);
      if (up.complete || !top.complete || standingGarrison(p) <= castleGuardLevels[5] || chains[0].length !== 6) bad.push('castles should reach level 6 (Imperial Fortress)');
      p.b = orig; p.branch = branch;
      let h = houses.indexOf('Sun'), lands = S.p.map((q, i) => q.owner === h ? i : -1).filter(i => i >= 0), keep = lands.map(i => S.p[i].b.slice()), k = kingdomState(), proj = k.projects[h], gold = S.rivalTreasury[h], turn = S.turn;
      lands.forEach(i => { S.p[i].b = [1, 1, 1, 1, 1, 0, 0, 1] }); delete k.projects[h]; S.rivalTreasury[h] = 4800; S.turn = Math.max(S.turn, 6);
      kingdomBuild(h, lands); let c = k.projects[h];
      if (c && c.b !== 0 && (c.b === 5 || c.b === 6 || c.level > territoryCastleLevel(S.p[c.i]))) bad.push('rival with level 1 castles chose ' + buildings[c.b][0] + ' ' + c.level);
      lands.forEach((i, n) => { S.p[i].b = keep[n] }); if (proj) k.projects[h] = proj; else delete k.projects[h]; S.rivalTreasury[h] = gold; S.turn = turn; }
    for (const d of dead) if (!known.includes(d)) bad.push(d + ' does nothing: give it an effect');
    for (const d of known) if (!dead.includes(d)) bad.push(d + ' now has an effect: remove it from KNOWN_NO_EFFECT');
    return { bad, techs: techs.length, levels, dead: dead.length };
  }, KNOWN_NO_EFFECT);
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
  return `${res.techs} techs and ${res.levels} building levels; ${res.dead} levels still do nothing (listed)`;
});

// ---------- DEV-051. Second castles: found one at seat level 4, another at 6; full castles; 15% dearer; rivals too ----------
check('second castles', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    await hm.newCampaign(0); try { toggleAdvisor() } catch {}
    let bad = [];
    const check = (ok, msg) => { if (!ok) bad.push(msg) };
    const blockers = (q, i) => buildingUpgradeInfo(q, i).blockers.join(' · ');
    let cap = playerCapital(), t = territoryOf(cap), seat = S.p[cap];
    t.members.forEach(k => { S.p[k].owner = 0; S.p[k].jobs = []; S.p[k].training = [] });
    let [v, v2] = t.members.filter(k => k !== t.seat && territoryLinked(S.p[k])), P = S.p[v], P2 = S.p[v2];
    check(v !== undefined && v2 !== undefined, 'territory needs two connected villages'); if (!P2) return { bad };
    P.b = [0, 1, 0, 0, 0, 0, 0, 0]; P2.b = [0, 1, 0, 0, 0, 0, 0, 0]; S.gold = 1e6;
    seat.b[0] = 3; check(!villageBuildingAllowed(P, 0) && !isCapital(v), 'castle offered before the seat reached level 4');
    seat.b[0] = 4; check(villageBuildingAllowed(P, 0) && !blockers(P, 0), 'founding blocked at seat level 4: ' + blockers(P, 0));
    let plain = Math.ceil(buildings[0][1] * 1 * (1 - governorBenefits(P).buildCost) * 1.15);
    check(governorBuildCost(P, 0) === plain, 'founding cost ' + governorBuildCost(P, 0) + ', expected ' + plain + ' (castle level 1 +15%)');
    let card = document.createElement('div'); card.innerHTML = buildingRequirementsMarkup(P, 0);
    check(/\+15% second castle/.test(card.textContent) && /costs 15% more/.test(card.textContent), 'card does not mention the 15%');
    sel = v; build(0); check(P.jobs.some(j => j.i === 0), 'founding did not start');
    check(/One second castle per territory/.test(blockers(P2, 0)), 'a second founding was allowed at seat level 4');
    let turn = S.turn; for (let k = 0; k < 4 && !P.extraCastle; k++) { P.owner = 0; seat.owner = 0; await hm.seasons(1) }
    check(P.extraCastle && isCapital(v) && P.b[0] === 1, 'castle did not complete as a second castle');
    if (!P.extraCastle) return { bad };
    check(standingGarrison(P) >= castleGuardLevels[1] && buildingSlotLimit(P) === 4 && villageBuildingAllowed(P, 3) && villageBuildingAllowed(P, 5), 'second castle is not a full castle');
    check(governorBuildCost(P, 3) === Math.ceil(buildings[3][1] * (P.b[3] + 1) * (1 - governorBenefits(P).buildCost) * (hasTech(0, 4) ? .8 : 1) * 1.15), 'buildings at a second castle are not 15% dearer');
    check(governorBuildCost(seat, 3) === Math.ceil(buildings[3][1] * (seat.b[3] + 1) * (1 - governorBenefits(seat).buildCost) * (hasTech(0, 4) ? .8 : 1)), 'the seat was charged the second-castle surcharge');
    P.jobs = []; P.b[0] = 4; seat.b[0] = 4; check(/Cannot exceed/.test(blockers(P, 0)), 'second castle could pass the seat');
    seat.b[0] = 5; check(!/Cannot exceed/.test(blockers(P, 0)), 'second castle could not rise to the seat level');
    P.b[0] = 2; P.b[1] = 2; check(/castle at level 3/.test(blockers(P, 1)), 'second castle buildings ignore its own castle level');
    seat.b[0] = 5; check(/One second castle per territory/.test(blockers(P2, 0)), 'another second castle allowed below seat level 6');
    seat.b[0] = 6; P2.b = [0, 1, 1, 0, 0, 0, 0, 1]; check(!blockers(P2, 0), 'second extra castle blocked at seat level 6 (village with full building slots): ' + blockers(P2, 0));
    let terr = document.createElement('div'); terr.innerHTML = territoryPanel(P); check(/Second castle/.test(terr.textContent), 'territory panel does not label the second castle');
    // Rival houses found second castles under the same rule.
    let h = houses.indexOf('Raven'), lands = S.p.map((q, i) => q.owner === h ? i : -1).filter(i => i >= 0), rt = lands.map(i => territoryOf(i)).find(x => x && S.p[x.seat].owner === h);
    check(!!rt, 'Raven holds no territory seat');
    if (rt) {
      rt.members.forEach(k => { let q = S.p[k]; q.owner = h; q.jobs = []; q.extraCastle = false; q.b = k === rt.seat ? [4, 1, 1, 3, 2, 0, 0, 3] : [0, 1, 1, 0, 0, 0, 0, 1] });
      lands = S.p.map((q, i) => q.owner === h ? i : -1).filter(i => i >= 0);
      lands.forEach(i => { if (isCapital(i) && i !== rt.seat) S.p[i].b = [4, 1, 1, 3, 2, 0, 0, 3] });
      let k = kingdomState(); delete k.projects[h]; S.rivalTreasury[h] = 4800; S.turn = Math.max(S.turn, 6);
      kingdomBuild(h, lands); let pr = k.projects[h];
      check(pr && pr.b === 0 && rt.members.includes(pr.i) && pr.i !== rt.seat, 'rival did not found a second castle (chose ' + (pr ? buildings[pr.b][0] + ' at ' + S.p[pr.i].name : 'nothing') + ')');
      if (pr) { pr.left = 1; kingdomBuild(h, lands); check(S.p[pr.i].extraCastle && isCapital(pr.i), 'rival second castle did not complete') }
    }
    return { bad };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
});

// ---------- Territory panel: the castle is the wide button at the bottom ----------
check('territory panel lists the castle last', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    await hm.newCampaign(0); try { toggleAdvisor() } catch {}
    let bad = [], cap = playerCapital(), t = territoryOf(cap);
    for (const i of [cap, t.members.find(k => k !== t.seat)]) {
      castleOverview(i); await hm.wait(250);
      let b = [...document.querySelectorAll('#campaignDrawer .territoryTabs button')];
      if (b.length !== t.members.length) bad.push('territory buttons missing');
      let last = b.at(-1);
      if (!last?.classList.contains('territorySeat') || !last.textContent.includes(S.p[t.seat].name)) bad.push('castle is not the last button');
      if (b.slice(0, -1).some(x => x.classList.contains('territorySeat'))) bad.push('castle listed twice');
      if (last && b.length > 1 && last.getBoundingClientRect().width < b[0].getBoundingClientRect().width * 1.5) bad.push('castle button is not the wide one');
    }
    return { bad };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
});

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

// ---------- DEV-042. Wizard advisor: guided lessons, on/off with progress kept, contextual advice ----------
check('wizard advisor', async () => {
  const { ctx, page, problems } = await openGame();
  const card = `(()=>{let c=document.getElementById(S.tactical?'advisorBattleCard':'advisorCard');return c&&!c.hidden?c.querySelector('.advisorHead strong')?.textContent:''})()`;
  const press = `(label=>{let b=[...document.querySelectorAll('#advisorCard button,#advisorBattleCard button,#advisorSettings button')].find(b=>b.textContent.trim()===label);if(!b)throw Error('no advisor button '+label);b.click()})`;
  const res = await page.evaluate(async ({ card, press }) => {
    const title = () => eval(card), click = eval(press), bad = [];
    await hm.newCampaign(0); await hm.wait(300);
    if (title() !== 'Shall I teach you the realm?') bad.push('no welcome: ' + title());
    { let im = document.querySelector('#advisorAvatar img'); if (!im || !/\/assets\/art\/[0-9a-f]{16}\.webp$/.test(im.src)) bad.push('wizard portrait missing'); else { if (!im.complete) await new Promise(z => { im.onload = im.onerror = z; setTimeout(z, 3000) }); if (!im.naturalWidth) bad.push('wizard portrait did not load'); } }
    click('Begin lessons'); await hm.wait(200);
    if (title() !== 'Survey your castle') bad.push('first lesson: ' + title());
    await hm.wait(300); if (document.getElementById('advisorPointer')?.hidden !== false) bad.push('Orrin is not pointing at the castle');
    castleOverview(playerCapital()); await hm.wait(200);
    if (title() !== 'Order a construction') bad.push('castle lesson did not complete: ' + title());
    if (!/I recommend/.test(document.querySelector('#advisorCard .advisorRec')?.textContent || '')) bad.push('no building recommendation');
    if (!document.querySelector('#advisorCard .advisorStep')) bad.push('no step-by-step instruction');
    let i = buildings.findIndex((_, k) => buildingUpgradeInfo(S.p[sel], k).blockers.length === 0); build(i); await hm.wait(100);
    if (title() !== 'Train new soldiers') bad.push('build lesson did not complete: ' + title());
    if (S.advisor !== undefined || JSON.stringify(S).includes('Master Orrin')) bad.push('advisor data leaked into the campaign save');
    closePanel(); click('Turn off advisor'); await hm.wait(200);
    if (!document.getElementById('advisorAvatar').hidden || title()) bad.push('advisor still visible when off');
    return { bad };
  }, { card, press });
  await page.reload({ waitUntil: 'load' }); await page.waitForFunction(() => typeof advisorState === 'function', null, { timeout: 60000 }); await page.evaluate(HELPERS);
  const res2 = await page.evaluate(async ({ card, press }) => {
    const title = () => eval(card), click = eval(press), bad = [];
    if (advisorState().on || !document.getElementById('advisorAvatar').hidden) bad.push('off setting not kept after reload');
    toggleAdvisor(); await hm.wait(200);
    if (title() !== 'Train new soldiers') bad.push('progress lost after off/on: ' + title());
    openRealmMenu(); await hm.wait(100);
    if (!document.querySelector('.advisorTile')) bad.push('council advisor tile missing');
    openAdvisorSettings(); click('Skip lessons'); await hm.confirm(); await hm.wait(200);
    if (!advisorState().skipped || advisorState().steps.build !== true) bad.push('skip lost completed lessons');
    closePanel(); S.armies.find(x => x.owner === 0).units[0] += 4000; render(); await hm.wait(200);
    if (net() >= 0 || title() !== 'The treasury is bleeding') bad.push('no warning for negative income: ' + title() + ' (net ' + net() + ')');
    click('Understood'); await hm.wait(200);
    if (title() !== 'The granaries are emptying') bad.push('no warning for food shortfall: ' + title());
    return { bad };
  }, { card, press });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length && !res2.bad.length, [...res.bad, ...res2.bad].join(' | '));
});

// ---------- DEV-042. Tapping only where Orrin points finishes every lesson, including the first battle ----------
check('wizard advisor pointing walk-through', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    await hm.newCampaign(0); await hm.wait(300);
    const card = () => S.tactical ? document.getElementById('advisorBattleCard') : document.getElementById('advisorCard');
    const step = () => card().querySelector('.advisorHead strong')?.textContent + ': ' + (card().querySelector('.advisorStep')?.textContent || '-');
    [...document.querySelectorAll('#advisorCard button')].find(b => b.textContent === 'Begin lessons').click(); await hm.wait(600);
    let taps = 0, seen = new Set();
    for (; taps < 120 && !advisorState().complete; taps++) {
      let p = document.getElementById('advisorPointer');
      for (let k = 0; k < 24 && p.hidden && !advisorState().complete; k++) await hm.wait(500);
      if (advisorState().complete) break;
      if (p.hidden) return { bad: ['Orrin stopped pointing at ' + step()], taps };
      let now = step(); seen.add(card().querySelector('.advisorHead strong')?.textContent);
      let x = parseFloat(p.style.left), y = parseFloat(p.style.top), e = document.elementsFromPoint(x, y).find(v => !v.closest('#advisorPointer'));
      if (e === c) { mapTap(x, y); if (/Double-tap/.test(now)) { await hm.wait(80); mapTap(x, y); } }
      else if (e.closest('.tile')) { let i = [...document.getElementById('battleGrid').children].indexOf(e.closest('.tile')), w = battleWidth(S.tactical); await battleTap(i % w, Math.floor(i / w)); }
      else (e.closest('button') || e).click();
      await hm.wait(S.tactical ? 1100 : 800);
    }
    return { bad: advisorState().complete ? [] : ['lessons not finished after ' + taps + ' taps, at ' + step()], taps, lessons: seen.size };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
  return `${res.taps} taps, ${res.lessons} lessons`;
});

check('wizard counsel and season forecast', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    let bad = [], hits = 0, seasons = 0;
    const check = (ok, msg) => { if (!ok) bad.push(msg) };
    await hm.newCampaign(0); await hm.wait(300);
    let eng = advisorEngine();
    check(eng.builds.length && eng.builds[0].dG + eng.builds[0].dF > 0, 'best building shows no gain');
    check(eng.research.length && eng.troops.best.length, 'research or troop advice missing');
    let items = advisorCounsel();
    check(items.length >= 1 && items.length <= 3 && items.every(x => x.title && x.text), 'counsel briefing empty or malformed');
    openCounsel(); await hm.wait(2500);
    check(document.querySelectorAll('#advisorCard .advisorItem .advisorShow').length === items.length, 'counsel card is missing Show me buttons');
    closeCounsel();
    for (const house of [0, 10]) {
      await hm.newCampaign(house); await hm.wait(300);
      for (let s = 0; s < 9; s++) {
        try { if (campaignDepth().council) resolveWarCouncil(0) } catch {}
        document.querySelectorAll('dialog[open]').forEach(d => { try { d.close() } catch {} });
        if (pendingDefense()) { resolveDefense('auto'); await hm.wait(80); continue }
        let mine = new Set(S.p.filter(own).map(p => p.name)), before = JSON.stringify(S), store = localStorage.getItem('metal-v1'), selBefore = sel, marchBefore = march;
        let f = advisorForecast();
        check(f, 'forecast unavailable in house ' + house + ' season ' + s);
        check(JSON.stringify(S) === before && localStorage.getItem('metal-v1') === store && sel === selBefore && march === marchBefore, 'forecast changed the real campaign');
        check(!document.querySelector('dialog[open]'), 'forecast opened a dialog');
        advance(); await hm.wait(80); seasons++;
        let real = [...new Set([...S.defenseQueue.map(z => S.p[z.intended ?? z.target].name), ...S.sieges.filter(z => S.armies.find(a => a.id === z.armyId)?.owner !== 0).map(z => S.p[z.target].name)].filter(n => mine.has(n)))].sort().join();
        let said = [...new Set((f?.hits || []).map(x => x.at))].sort().join();
        hits += real ? real.split(',').length : 0;
        check(real === said, 'forecast said [' + said + '] but [' + real + '] was attacked (house ' + house + ' season ' + s + ')');
        if (pendingDefense()) resolveDefense('auto');
        document.querySelectorAll('dialog[open]').forEach(d => { try { d.close() } catch {} }); await hm.wait(40);
      }
    }
    return { bad, hits, seasons };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
  return `${res.seasons} seasons forecast exactly, ${res.hits} attacks foreseen`;
});

// ---------- DEV-035. Governors: recruitment, management UI, authority, defense and escape ----------
check('local nobility and progressive governors', async () => {
  const { ctx, page, problems } = await openGame();
  const res = await page.evaluate(async () => {
    await hm.newCampaign(0);
    let bad = [], cap = playerCapital(), t = territoryOf(cap);
    const check = (ok, msg) => { if (!ok) bad.push(msg) };
    check(new Set(governorPortraitArt).size === 54, 'governor portrait roster incomplete');
    for (let turn = 1; turn <= 3; turn++) {
      S.turn = turn; governorSeasonStart();
      if (turn < 3) check(!governorRecords().some(g => g.owner === 0), 'noble emerged before third eligible season');
    }
    let g = governorRecords().find(x => x.owner === 0);
    if (!g) return { bad: [...bad, 'no local noble after three seasons'] };
    check(g.age >= 60 && g.status === 'candidate', 'noble should be an elderly candidate');
    check(governorRecords().some(x => x.owner !== 0 && x.status === 'appointed'), 'AI governors not appointed');
    openRoyalPanel('Governors'); await hm.wait(200);
    check(!!document.querySelector('.governorCard .governorPortrait'), 'governor portrait missing from council');
    governorAssign(g.id, cap); await hm.wait(150);
    check(g.status === 'appointed' && g.home === cap && governorCoverage(g).length === 1, 'level 1 appointment or coverage incorrect');
    check(governorBenefits(cap).income > 0 && governorBuildCost(S.p[cap],0) < buildings[0][1]*(S.p[cap].b[0]+1), 'economy/build bonus absent');
    const initial = g.stats.slice(); governorEarn(g, governorGoal(g), 'test advancement');
    check(g.level === 2 && g.statPoints === 1 && g.stats.reduce((n,v,i)=>n+v-initial[i],0) === 2, 'hybrid growth incorrect');
    const first = g.lastGrowth.join(','); governorEarn(g, governorGoal(g), 'test advancement');
    check(g.level === 3 && g.lastGrowth.join(',') !== first && g.statPoints === 2, 'growth repeated or mastery level missing');
    const before = g.stats[0]; governorChooseStat(g.id,0);
    check(g.stats[0] === before+1 && g.statPoints === 1, 'discretionary stat failed');
    governorChooseMastery(g.id,0); await hm.confirm();
    check(g.mastery === 0, 'mastery selection failed');
    governorChooseMastery(g.id,1); check(g.mastery === 0, 'mastery was not permanent');
    const second = governorCoverage(g)[1];
    check(governorCoverage(g).length === 2 && governorShare(g,second) === .5, 'level 3 secondary seat strength incorrect');
    const battle = { target: cap, defensive: true, log: [] }; governorBattleSnapshot(battle);
    check(battle.governorSupport?.id === g.id && governorBattleBenefit(battle,{side:0},'defense') > 0 && governorBattleBenefit(battle,{side:1},'defense') === 0 && governorBattleBenefit(battle,{side:0,hero:'Mark'},'defense') === 0, 'defensive command applied to wrong units');
    const field = { target: cap, field: true, log: [] }; governorBattleSnapshot(field);
    check(!field.governorSupport, 'governor support leaked into field battle');
    const defenses = g.defenses; governorVictoryXP(battle,true); governorVictoryXP(battle,true);
    check(g.defenses === defenses + 1,'defense award not once-only');
    g.level=5; check(governorCoverage(g).length === 3,'level 5 authority incorrect');
    g.level=7; check(governorCoverage(g).length === t.members.length && governorShare(g,second) === .75,'level 7 authority incorrect');
    g.level=10; check(governorShare(g,second) === 1,'level 10 authority incorrect');
    S.p[cap].owner=1; governorSweep();
    check(g.status === 'available' && g.home === null && g.level === 10 && g.mastery === 0,'defeated governor did not escape with progress');
    check(g.haven >= 0 && S.p[g.haven].owner === 0,'escape refuge not friendly');
    governorAssign(g.id,g.haven); check(g.status === 'appointed','escaped governor cannot be reassigned');
    save(); const snapshot=JSON.parse(localStorage.getItem(campaignSlot(0)));
    check(snapshot.localGovernors.some(x=>x.id===g.id && x.mastery===g.mastery && x.home===g.home && x.level===g.level),'save lost governor progression');
    return { bad };
  });
  await ctx.close();
  expect(!problems.length, problems.join(' | '));
  expect(!res.bad.length, res.bad.join(' | '));
});

// DEV-037: the western Ashenhold ridge is visual only and visible at every map LOD.
check('Ashenhold western ridge and haunted groves', async () => {
  const {ctx,page,problems}=await openGame();
  const result=await page.evaluate(() => {
    const bad=[],expect=(v,m)=>{if(!v)bad.push(m)},before=JSON.stringify(S.p),cap=geom.centers[ASHBORNE_SEAT],poly=geom.polys[ASHBORNE_SEAT];
    expect(S.p.length===232,'province count changed');
    expect(S.p[ASHBORNE_SEAT].terrain==='forest','castle province gameplay terrain changed');
    expect(neighbors(ASHBORNE_SEAT).length===1&&neighbors(ASHBORNE_SEAT)[0]===198&&seaCrossing(ASHBORNE_SEAT,198),'castle approach changed');
    expect(ashborneRidgeHeight(cap.x,cap.y)===0,'castle site elevated');
    let peak=0,offshore=0;
    const reports=[];
    for(const step of [1.5,.9,.62]){
      const mesh=ashborneRidgeMesh(step);expect(mesh.length>100,'missing ridge mesh at '+step);
      for(const f of mesh)for(const v of f.v){peak=Math.max(peak,v.z);if(v.z>1&&(!pointInPoly(v.x,v.y,poly)||!pointInPoly(v.x,v.y-v.z*.60,poly)))offshore++}
      reports.push(mesh.length);
    }
    expect(peak>20&&peak<45,'ridge height not distinct from the volcano');
    expect(offshore===0,'ridge vertices projected outside Ashenhold');
    expect(ashborneVolcanoSite().x<geom.centers[212].x,'volcano no longer west of Vesperhold');
    const oldCtx=ctx,oldZoom=mapZoom,oldBounds=frameBounds,drawPixels=[],treeCounts=[];
    try{
      for(const level of [1,6,12]){
        const canvas=document.createElement('canvas');canvas.width=180;canvas.height=300;ctx=canvas.getContext('2d');ctx.setTransform(3,0,0,3,-600*3,-140*3);mapZoom=level;frameBounds=null;
        drawAshborneWesternRidge();
        const pixels=ctx.getImageData(0,0,canvas.width,canvas.height).data;let n=0;for(let i=3;i<pixels.length;i+=4)if(pixels[i]>10)n++;
        drawPixels.push(n);expect(n>500,'ridge not rendered at zoom '+level);
      }
      for(const i of [197,198,199,200,201]){
        const trees=ashborneWoodlandLayout(i);treeCounts.push(trees.length);
        expect(trees.length>0&&trees.every(t=>t.kind==='bareoak'||t.kind==='barebirch'),'haunted grove missing at '+i);
        if(i===ASHBORNE_SEAT)expect(trees.every(t=>!ashborneRidgeFootprint(t,.4)&&!ashborneRidgeFootprint({x:t.cx,y:t.cy},.4)),'trees collide with exposed ridge');
      }
    }finally{ctx=oldCtx;mapZoom=oldZoom;frameBounds=oldBounds}
    expect(JSON.stringify(S.p)===before,'visual ridge changed campaign data');
    return {bad,peak:Math.round(peak),reports,drawPixels,treeCounts};
  });
  await ctx.close();
  expect(!problems.length,problems.join(' | '));
  expect(!result.bad.length,result.bad.join(' | '));
  return `peak ${result.peak}, mesh triangles ${result.reports.join('/')}, drawn pixels ${result.drawPixels.join('/')}, groves ${result.treeCounts.join('/')}`;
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
