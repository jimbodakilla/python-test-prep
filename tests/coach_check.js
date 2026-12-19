// Coach (adaptive tests) check: simulate a kid who took a 50-question test and got 25 right, then build many
// next tests and measure what they contain. Run: node tests/coach_check.js
const { launch } = require('./cdp.js'); const path = require('path');
const URL = 'file://' + path.resolve(__dirname, '../index.html');
(async () => {
  const b = await launch(); const p = await b.newPage('about:blank'); let fails = 0;
  const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
  try {
    await p.goto(URL);
    const r = await p.eval(`(() => {
      Store.reset();
      const test = ITEMS.filter(i => unitTrack(i.unit) === 'test');
      // baseline: share of loop questions in 100 standard tests for a brand-new kid
      const share = (tier, f) => { let a = 0, n = 0; for (let k = 0; k < 400; k++) { const t = buildMock(20, "test", tier); n += t.length; a += t.filter(f).length; } return a / n; };
      const base = share('standard', i => i.skill === 'tloops'); const baseWeak = share('standard', i => i.skill === 'tloops' || i.skill === 'convert');
      // the kid's first test: 50 questions. Weak at loops + convert (all wrong), strong elsewhere (right twice).
      const first = shuffle(test).slice(0, 50);
      const weak = new Set(['tloops', 'convert']);
      let right = 0; const missed = new Set(), known = new Set();
      for (const it of first) { const good = !weak.has(it.skill) && right < 25; if (good) { Store.record(it.id, true); Store.record(it.id, true); right++; known.add(it.id); } else { Store.record(it.id, false); missed.add(it.id); } }
      const stats = tier => { let n = 0, kn = 0, mi = 0, wk = 0; for (let k = 0; k < 400; k++) { const t = buildMock(20, "test", tier); n += t.length; kn += t.filter(i => known.has(i.id)).length; mi += t.filter(i => missed.has(i.id)).length; wk += t.filter(i => weak.has(i.skill)).length; } return { known: kn / n, missed: mi / n, weak: wk / n }; };
      const plan = coachPlan('test');
      return { right, missedN: missed.size, base, baseWeak,
        knownShareRandom: known.size / test.length, std: stats('standard'), focus: stats('focus'), weakNames: plan.weak, rested: plan.rested, missedPlan: plan.missed };
    })()`);
    console.log(JSON.stringify(r, null, 1));
    ok(r.right === 25 && r.missedN === 25, 'simulated kid: 25 of 50 right');
    ok(r.std.known < r.knownShareRandom * 0.5, `standard test: known questions are rested (${(r.std.known * 100).toFixed(1)}% vs ${(r.knownShareRandom * 100).toFixed(1)}% if random)`);
    ok(r.std.weak > r.baseWeak * 1.04 && r.std.weak < r.focus.weak, `standard test: a gentle tilt to weak skills, less than a focus test (${(r.std.weak * 100).toFixed(0)}% vs ${(r.baseWeak * 100).toFixed(0)}% before)`);
    ok(r.focus.weak > r.std.weak && r.focus.weak >= 0.5, `focus test: mostly weak skills (${(r.focus.weak * 100).toFixed(0)}%)`);
    ok(r.focus.missed > 0.15, `focus test: missed questions come back (${(r.focus.missed * 100).toFixed(0)}% of questions)`);
    ok(r.focus.known < 0.03, `focus test: almost no already-known questions (${(r.focus.known * 100).toFixed(1)}%)`);
    ok(r.weakNames.includes('tloops') && r.weakNames.includes('convert'), 'Coach names the weak skills: ' + r.weakNames.join(', '));
    // UI: hub card + focus test opens
    await p.eval(`location.hash='#/test'`); await p.wait(600);
    ok(await p.eval(`/Coach looked at your answers/.test(document.querySelector('.focus-card').textContent)`), 'test hub shows the Coach card');
    await p.eval(`Store.clearMock(); location.hash='#/test/20/focus'`); await p.wait(800);
    ok(await p.eval(`/My focus test/.test(document.querySelector('h1').textContent) && document.querySelectorAll('.mock-nav button, .mock-nav a').length === 20`), 'focus test opens with 20 questions');
    await p.eval(`Store.clearMock(); Store.reset()`);
    // the final kid review's case: bombed loops (2 of 11), tried a little else, never touched most skills -> focus test must hammer loops
    const kid = await p.eval(`(() => { Store.reset(); const L = ITEMS.filter(i => i.skill === 'tloops'); L.slice(0, 11).forEach((it, k) => Store.record(it.id, k < 2));
      ITEMS.filter(i => i.skill === 'convert').slice(0, 4).forEach((it, k) => Store.record(it.id, k < 2));
      let n = 0, lp = 0; for (let k = 0; k < 100; k++) { const t = buildMock(20, 'test', 'focus'); n += t.length; lp += t.filter(i => i.skill === 'tloops').length; } Store.reset(); return lp / n; })()`);
    ok(kid >= 0.35, `kid who bombed loops: focus test is ${(kid * 100).toFixed(0)}% loops (never-tried skills do not steal the slots)`);
    ok(!p.logs.some(l => ['error', 'exception'].includes(l.type)), 'no console errors ' + JSON.stringify(p.logs.filter(l => ['error', 'exception'].includes(l.type))));
  } finally { p.close(); b.kill(); }
  console.log(fails ? `\n${fails} FAILURES` : '\nALL COACH CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
