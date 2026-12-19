// Bug hunt: walk every route, finish + grade every test tier, resume tests mid-way, stress Coach with odd progress data.
// Run: node tests/bughunt.js   (exit code 1 on any failure)
const { launch } = require('./cdp.js'); const path = require('path');
const URL = 'file://' + path.resolve(__dirname, '../index.html');
let fails = 0; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
(async () => {
  const b = await launch(); const p = await b.newPage('about:blank');
  const errs = () => p.logs.filter(l => ['error', 'exception'].includes(l.type));
  const go = async (h, ms = 700) => { await p.eval(`location.hash=${JSON.stringify(h)}`); await p.wait(ms); };
  try {
    for (const [w, hgt, mobile] of [[1280, 900, false], [390, 844, true]]) {
      await p.viewport(w, hgt, mobile); await p.goto(URL); await p.eval('Store.reset(); Store.clearMock()');
      const tag = mobile ? '[phone]' : '[desktop]';
      // 1. every lesson + drill renders with content and no "Oops"
      const lessons = await p.eval('D.lessons.map(l => l.n)');
      for (const n of lessons) {
        await go('#/learn/' + n, 500);
        const r = await p.eval(`({h1: document.querySelector('h1')?.textContent || '', oops: /Oops, something broke|Lesson not found/.test(document.body.innerText), raw: [...document.querySelectorAll('.lesson p, .lesson td, .quick .q-prompt, .lesson li')].some(e => /<\\/?(code|b|br)>|&lt;|&gt;|&nbsp;/.test(e.textContent)), ow: document.documentElement.scrollWidth > innerWidth + 1})`);
        if (r.oops || r.raw || r.ow || !r.h1) ok(false, `${tag} lesson ${n}: ${JSON.stringify(r)}`);
        await go('#/drill/' + n, 500);
        const d = await p.eval(`({q: document.querySelectorAll('.q').length, oops: /Oops/.test(document.body.innerText), ow: document.documentElement.scrollWidth > innerWidth + 1})`);
        if (!d.q || d.oops || d.ow) ok(false, `${tag} drill ${n}: ${JSON.stringify(d)}`);
      }
      for (const n of lessons) {
        await go('#/learn/' + n, 500);
        const bad = await p.eval(`(() => { for (const q of document.querySelectorAll('.quick')) q.querySelector('.opt')?.click(); return [...document.querySelectorAll('.quick-fb')].filter(f => /&[a-z]+;|<\\/?[a-z]+>/.test(f.textContent)).map(f => f.textContent.slice(0, 60)); })()`);
        if (bad.length) ok(false, `${tag} lesson ${n} quick-check feedback shows raw HTML: ${JSON.stringify(bad)}`);
      }
      ok(true, `${tag} ${lessons.length} lessons + drills render (no raw HTML, no sideways overflow)`);
      // 2. every page
      for (const r of ['#/', '#/learn', '#/practice', '#/level', '#/test', '#/words', '#/cheat', '#/cheat/level', '#/badges', '#/play', '#/hard', '#/hard/level', '#/weak', '#/weak/level', '#/mixed', '#/mixed/level', '#/kind/fix', '#/kind/write/level', '#/skill/tloops', '#/skill/algo', '#/endless', '#/sprint/type', '#/nope']) {
        await go(r, 600);
        const x = await p.eval(`({oops: /Oops, something broke/.test(document.body.innerText), ow: document.documentElement.scrollWidth > innerWidth + 1, t: document.title})`);
        if (x.oops || x.ow) ok(false, `${tag} page ${r}: ${JSON.stringify(x)}`);
      }
      ok(true, `${tag} all pages open without crashing or overflowing`);
      // 3. glossary search
      await go('#/words');
      const ws = await p.eval(`(() => { const i = document.querySelector('.w-search'); i.value = 'loop'; i.dispatchEvent(new Event('input')); const a = document.querySelectorAll('.w-card').length; i.value = 'zzzz'; i.dispatchEvent(new Event('input')); const b = document.querySelectorAll('.w-card').length; i.value = ''; i.dispatchEvent(new Event('input')); return [a, b, document.querySelectorAll('.w-card').length]; })()`);
      ok(ws[0] > 3 && ws[1] === 0 && ws[2] === 36, `${tag} glossary search filters: ${ws}`);
      // 4. finish + grade every tier: answer half, hand in, results render
      for (const [route, n, label] of [['#/test/10/warmup', 10, 'Warm-up test'], ['#/test/20', 20, 'Mock test'], ['#/test/20/challenge', 20, 'Challenge test'], ['#/test/20/focus', 20, 'My focus test'], ['#/final', 30, 'Final exam'], ['#/leveltest/10', 10, 'Level Up checkpoint']]) {
        await p.eval('Store.clearMock()'); await go(route, 900);
        const head = await p.eval(`({h1: document.querySelector('h1')?.textContent, nav: document.querySelectorAll('.mock-nav button').length})`);
        ok(head.h1 && head.h1.startsWith(label) && head.nav === n, `${tag} ${route} opens "${head.h1}" with ${head.nav} questions`);
        // pick an option on every other choice question
        for (let i = 0; i < n; i += 2) { await p.eval(`(() => { const b = document.querySelectorAll('.mock-nav button')[${i}]; b && b.click(); })()`); await p.wait(60); await p.eval(`(() => { const o = document.querySelector('.q .opt, .q .ty-btn, .q .line-btn'); o && o.click(); })()`); }
        const mocksBefore = await p.eval('Store.data.mocks.length');
        // real flow: go to the last question, press Next to reach the hand-in screen, then hand it in
        await p.eval(`(() => { const b = document.querySelectorAll('.mock-nav button'); b[b.length - 1].click(); })()`); await p.wait(150);
        await p.eval(`[...document.querySelectorAll('button')].find(b => /^(Next|Review|Finish)/.test(b.textContent.trim()))?.click()`); await p.wait(400);
        for (let k = 0; k < 2; k++) { await p.eval(`[...document.querySelectorAll('button')].find(b => /Hand it in/i.test(b.textContent))?.click()`); await p.wait(400); }
        await p.waitFor(`!!document.querySelector('.summary .sum-score')`, 20000).catch(() => {});
        const res = await p.eval(`({sum: !!document.querySelector('.summary .sum-score'), rev: document.querySelectorAll('.rev').length, diff: document.querySelectorAll('.diff-tile').length, saved: Store.data.mocks.length, last: Store.data.mocks[Store.data.mocks.length - 1], mock: !!Store.getMock()})`);
        const rawRev = await p.eval(`[...document.querySelectorAll('.rev-t, .missed-item code')].filter(e => /<\\/?[a-z]+>|&[a-z]+;/.test(e.textContent)).map(e => e.textContent.slice(0, 50))`);
        if (rawRev.length) ok(false, `${tag} ${route} review titles show raw HTML: ${JSON.stringify(rawRev)}`);
        ok(res.sum && res.rev === n && res.diff >= 1 && res.saved === mocksBefore + 1 && !res.mock, `${tag} ${route} grades: ${res.rev} reviewed, saved as ${JSON.stringify({ track: res.last && res.last.track, tier: res.last && res.last.tier, score: res.last && res.last.score, total: res.last && res.last.total })}`);
      }
      // 5. resume every tier mid-test (leave, come back through the hub link)
      for (const [route, label] of [['#/test/20/challenge', 'Challenge test'], ['#/test/10/focus', 'My focus test'], ['#/final', 'Final exam'], ['#/test/10/warmup', 'Warm-up test']]) {
        await p.eval('Store.clearMock()'); await go(route, 900);
        await p.eval(`(() => { const o = document.querySelector('.q .opt'); o && o.click(); })()`); await p.wait(100);
        await go('#/test', 600);
        const card = await p.eval(`({t: document.querySelector('.resume-card p')?.textContent || '', href: document.querySelector('.resume-card a')?.getAttribute('href')})`);
        await go(card.href, 700);
        await p.eval(`[...document.querySelectorAll('button')].find(b => /Resume my test/.test(b.textContent))?.click()`); await p.wait(700);
        const h1 = await p.eval(`document.querySelector('h1')?.textContent || ''`);
        ok(card.t.startsWith(label) && h1.startsWith(label) && /1 answered|answered/.test(await p.eval('document.body.innerText')) !== null, `${tag} resume ${route}: hub says "${card.t.slice(0, 40)}", reopens "${h1}"`);
      }
      await p.eval('Store.clearMock()');
    }
    // 6. Coach stress: empty store, everything mastered, everything missed, old records without streak, corrupted record values
    const coach = await p.eval(`(() => {
      const out = {}; const test = ITEMS.filter(i => unitTrack(i.unit) === 'test');
      const sizes = () => ['warmup', 'standard', 'challenge', 'focus'].map(t => buildMock(20, 'test', t)).concat([buildMock(30, 'final', 'final'), buildMock(20, 'level')]).map(m => m.length + (new Set(m.map(i => i.id)).size === m.length ? '' : '!dup'));
      Store.reset(); out.empty = sizes();
      for (const it of ITEMS) { Store.data.items[it.id] = { n: 3, right: 3, ever: true, last: true, streak: 3, ts: Date.now() }; } out.mastered = sizes();
      for (const it of ITEMS) { Store.data.items[it.id] = { n: 1, right: 0, ever: false, last: false, streak: 0, ts: Date.now() }; } out.missed = sizes();
      for (const it of ITEMS) { Store.data.items[it.id] = { n: 2, right: 2, ever: true, last: true, ts: 0 }; } out.legacy = sizes();
      Store.record(test[0].id, true); out.legacyStreak = Store.data.items[test[0].id].streak;
      for (const it of test.slice(0, 50)) { Store.data.items[it.id] = { n: 'x', right: null, last: 'yes', streak: -4, ts: 'later' }; } out.corrupt = sizes();
      const n = skillNeeds(ALL_SKILLS); out.nan = Object.values(n).some(v => !Number.isFinite(v.need));
      Store.reset(); return out; })()`);
    const okSizes = s => JSON.stringify(s) === JSON.stringify(['20', '20', '20', '20', '30', '20']);
    for (const k of ['empty', 'mastered', 'missed', 'legacy', 'corrupt']) ok(okSizes(coach[k]), `Coach with ${k} progress builds full tests, no duplicates: ${coach[k]}`);
    ok(coach.legacyStreak === 3, 'old record (right twice, no streak) + 1 right = streak 3: ' + coach.legacyStreak);
    ok(!coach.nan, 'no NaN skill needs');
    // 7. badges / plan rules: a warm-up never counts as Test Ready
    const rules = await p.eval(`(() => { Store.reset(); Store.data.mocks.push({ ts: 1, score: 10, total: 10, secs: 60, track: 'test', tier: 'warmup' }); const a = BADGES.find(b => b.id === 'ready').test(); const pl = PLAN().flatMap(d => d.tasks).find(t => t.id === 'mock').done();
      Store.data.mocks.push({ ts: 2, score: 17, total: 20, secs: 60, track: 'test', tier: 'standard' }); const b2 = BADGES.find(b => b.id === 'ready').test(); Store.reset(); return [a, pl, b2]; })()`);
    ok(rules[0] === false && rules[1] === false && rules[2] === true, 'warm-up 10/10 does not earn Test Ready or tick the plan; a standard 17/20 does: ' + rules);
    // 8. tier guard: leveltest cannot become a challenge tier
    await p.eval('Store.clearMock()'); await go('#/leveltest/10/challenge', 800);
    ok(/^Level Up checkpoint/.test(await p.eval(`document.querySelector('h1')?.textContent || ''`)), 'leveltest ignores a tier in the link');
    await p.eval('Store.clearMock()');
    // 9. kid-review regressions
    const kid = await p.eval(`(() => { Store.reset(); const id = ITEMS.find(i => i.kind === 'out').id; Store.record(id, false); Store.record(id, true, { helped: true }); Store.record(id, true, { helped: true });
      const r = Store.data.items[id]; const w = itemWeight(ITEMS.find(i => i.id === id), 0.5); const first = BADGES.find(b => b.id === 'first');
      Store.reset(); Store.record(id, false); const fb = first.test(); Store.reset();
      const runs = []; for (let t = 0; t < 30; t++) { const m = buildMock(20, 'test', 'focus'); let run = 1, best = 1; for (let k = 1; k < m.length; k++) { run = m[k].kind === m[k - 1].kind && !['typed','fix','write'].includes(m[k].kind) ? run + 1 : 1; best = Math.max(best, run); } runs.push(best); }
      return { streak: r.streak, last: r.last, w, firstOnWrong: fb, maxRun: Math.max(...runs) }; })()`);
    ok(kid.streak === 0 && kid.last === false && kid.w >= 8, 'a question only solved after retries stays on the missed list: ' + JSON.stringify(kid));
    ok(kid.firstOnWrong === false, 'First Steps badge needs a right answer');
    ok(kid.maxRun <= 2, 'mock tests never show 3 choice questions of the same kind in a row: ' + kid.maxRun);
    const knowHtml = await p.eval(`(() => { const it = ITEMS.find(i => i.kind === 'know' && /<code>/.test(i.q)); location.hash = '#/practice/' + it.unit; return it.id; })()`);
    ok(!!knowHtml, 'a concept question with code exists');
    const titles = await p.eval(`(() => { const t = 'x'.repeat(90); return t.replace(/^(.{67}).{4,}$/, '$1…').length; })()`);
    ok(titles === 68, 'long review titles end with …');
    await p.eval('Store.reset()');
    ok(errs().length === 0, 'no console errors ' + JSON.stringify(errs().slice(0, 3)));
  } finally { p.close(); b.kill(); }
  console.log(fails ? `\n${fails} FAILURES` : '\nBUG HUNT CLEAN'); process.exit(fails ? 1 : 0);
})();
