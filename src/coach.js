/* Coach: adaptive tests.
   Every answer updates a per-question record { n, right, last, streak, ts } (Store.record).
   From those records Coach works out
     1. how strong each skill is  (skillNeed: 0 = mastered ... 1 = needs a lot of work), and
     2. how useful it is to ask each question again (itemWeight).
   Tests then spend more of their questions on weak skills and missed questions, rest what is already known,
   and bring known questions back now and then (spaced review) so nothing is forgotten. All on the device, no network. */
'use strict';
const DAY_MS = 864e5;
/* records saved before Coach existed have no streak: right twice or more counts as 2 */
const streakOf = r => r.streak != null ? r.streak : r.last ? Math.min(r.right || 1, 2) : 0;
/* loops are a big part of the teacher's test, so they get a bigger slice of every test-track mock (about 1 in 4) */
const SKILL_SHARE = { tloops: 3 };

/* p = how likely the kid gets a question of this skill right now. Uses the LATEST answer on each question tried,
   smoothed so 1 lucky answer does not count as mastery. Untried skills are "unknown" (need 0.5): worth testing. */
function skillNeeds(skills) {
  const out = {};
  for (const s of skills) out[s] = { tried: 0, right: 0, missed: 0, rested: 0 };
  for (const it of ITEMS) {
    const o = out[it.skill]; if (!o) continue; const r = Store.data.items[it.id]; if (!r) continue;
    o.tried++; if (r.last) { o.right++; if (streakOf(r) >= 2) o.rested++; } else o.missed++;
  }
  for (const s of skills) { const o = out[s]; o.p = (o.right + 1) / (o.tried + 2); o.need = o.tried ? 1 - o.p : 0.5; }
  return out;
}
/* the difficulty that fits a skill right now: shaky -> easy first, solid -> hard */
const targetLevel = p => p < 0.45 ? 1 : p < 0.75 ? 2 : 3;
/* how much a question deserves a place in the next test */
function itemWeight(it, need, now = Date.now()) {
  const r = Store.data.items[it.id];
  if (!r) { const off = Math.abs(it.level - targetLevel(1 - need)); return 3 * [1, 0.55, 0.3][off]; }   // new question
  if (!r.last) return 8;                                                                               // missed last time: bring it back
  const streak = Math.max(1, streakOf(r)), age = (now - (r.ts || 0)) / DAY_MS;
  let w = streak >= 3 ? 0.05 : streak === 2 ? 0.12 : 0.8;                                             // known: rest it
  if (age > 2 * streak) w = Math.min(1.2, w * 4);                                                     // ...but review it after a while
  return w;
}
/* weighted random order without replacement (Efraimidis-Spirakis): bigger weight = earlier, still different every time */
const weightedOrder = (items, wOf) => items.map(it => ({ it, k: Math.pow(R(), 1 / Math.max(1e-6, wOf(it))) })).sort((a, b) => b.k - a.k).map(x => x.it);
/* pick a skill for the next slot.
   sharp (focus test): weak skills take most slots, strong ones only get spot checks.
   normal (warm-up / standard / challenge / final): a real-test mix with a gentle tilt (x0.75 .. x1.25) toward weak skills,
   so those scores stay an honest picture of test-readiness. */
function pickSkill(bySkill, needs, sharp) {
  const live = Object.keys(bySkill).filter(s => bySkill[s].length); if (!live.length) return null;
  const nd = s => needs[s] ? needs[s].need : 0.5;
  const tried = s => needs[s] && needs[s].tried;
  const w = s => sharp ? (tried(s) ? Math.pow(nd(s), 1.6) : 0.06) + 0.03 : (SKILL_SHARE[s] || 1) * (0.75 + 0.5 * nd(s));   // focus: never-tried skills are not weak spots
  let t = live.reduce((a, s) => a + w(s), 0) * R();
  for (const s of live) { t -= w(s); if (t <= 0) return s; }
  return live[live.length - 1];
}
/* plain-English summary of what the next adaptive test will focus on */
function coachPlan(track = 'test') {
  const skills = track === 'level' ? LEVEL_SKILLS : CORE_SKILLS; const needs = skillNeeds(skills);
  const tried = skills.filter(s => needs[s].tried);
  const weak = tried.filter(s => needs[s].missed > 0 && needs[s].need >= 0.3).sort((a, b) => needs[b].need - needs[a].need);   // weak = actually missed, not just few answers
  const strong = tried.filter(s => needs[s].need < 0.2);
  const untried = skills.filter(s => !needs[s].tried);
  const inTrack = it => unitTrack(it.unit) === track;
  const missed = ITEMS.filter(it => inTrack(it) && Store.data.items[it.id] && !Store.data.items[it.id].last).length;
  const rested = ITEMS.filter(it => { const r = Store.data.items[it.id]; return inTrack(it) && r && r.last && streakOf(r) >= 2; }).length;
  const answered = ITEMS.filter(it => inTrack(it) && Store.data.items[it.id]).length;
  return { needs, weak, strong, untried, missed, rested, answered, ready: answered >= 8 };
}
function CoachCard(track = 'test', { compact = false } = {}) {
  const c = coachPlan(track); const name = s => SKILL_NAMES[s] || s;
  if (!c.ready) return h('div', { class: 'coach' }, h('p', null, h('b', null, 'Coach is still getting to know you. '), 'Answer a few more questions (any test or drill) and your focus test will aim at exactly what you need.'));
  const rows = [...c.weak.slice(0, 4).map(s => ['weak', s]), ...c.untried.slice(0, compact ? 1 : 2).map(s => ['new', s])];
  return h('div', { class: 'coach' },
    h('p', null, h('b', null, 'Coach looked at your answers. '), `From all your tests and drills so far: ${c.missed} question${c.missed === 1 ? '' : 's'} you missed will come back, and ${c.rested} you got right twice in a row are resting.`),
    rows.length ? h('ul', { class: 'coach-list' }, rows.map(([k, s]) => h('li', null, h('span', { class: 'chip ' + (k === 'weak' ? 'need' : 'skill') }, k === 'weak' ? `${c.needs[s].right} of ${c.needs[s].tried} right` : 'not tried yet'), ' ', name(s)))) :
      h('p', { class: 'muted' }, 'No weak spots right now. Coach will mix review questions with harder ones.'),
    !compact && c.strong.length ? h('p', { class: 'muted small' }, 'Strong: ' + c.strong.map(name).join(', ') + '. Only a few spot checks from these.') : null);
}
