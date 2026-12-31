// PREMIUM STAGES: names, places to stand and joins for the show_*.js sets. Loads last, just before js/stage.js.
// Each stage says where feet stand (y) and how big a person is there (s), so a plan only needs "x" for its cast.
'use strict';
// 9:16 stages (drawn in pixels of a 1080 x 1920 frame, with a carved stage front under the picture that carries the captions)
const STAND = {
  dwar_v: { y: .722, s: 1 }, kaavad_v: { y: .64, s: .7 }, ayodhya_v: { y: .726, s: .85 }, sabha_v: { y: .722, s: 1.02 }, patal_v: { y: .47, s: .5 },
  vasuki_v: { y: .716, s: .62 }, rings_v: { y: .614, s: .46 }, yug_v: { y: .72, s: .5 }, kinara_v: { y: .722, s: 1 }, jhelum_v: { y: .722, s: .8 }, toofan_v: { y: .576, s: .51 },
  maidan_v: { y: .728, s: .8 }, sanjh_v: { y: .715, s: 1.04 }, shahi_tent_v: { y: .712, s: 1.04 }, jawab_v: { y: .712, s: 1.06 }, raj_v: { y: .724, s: .85 },
};
// the same places drawn for 16:9 (a 9:16 stage without one cannot be used in a 16:9 film: scripts/check_plan.py fails it)
const STAND_W = {}; // the same for 16:9 (stages that are drawn for both shapes)
const WIDE = { dwar_v: 'ram_dwar', sabha_v: 'ram_sabha', jhelum_v: 'jhelum', toofan_v: 'toofan', shahi_tent_v: 'shahi_tent' };
const NARROW = Object.fromEntries(Object.entries(WIDE).map(([v, w]) => [w, v]));
const PREMIUM = n => { n = PROP_ALIAS[n] || n; return !!(STAND[n] || NARROW[n]); };
// one name for the plan, the right drawing for the frame
function stagePiece(name) { const n = PROP_ALIAS[name] || name; if (STAGE.fmt === '16x9') return WIDE[n] || n; return NARROW[n] || n; }
Object.assign(PROP_ALIAS, { palace_gate: 'dwar_v', ayodhya: 'ayodhya_v', ram_court: 'sabha_v', folk_box: 'kaavad_v', patal_shaft: 'patal_v', vasuki_court: 'vasuki_v', ring_mountain: 'rings_v',
  yuga_wheel: 'yug_v', river_morning: 'kinara_v', river_armies: 'jhelum_v', storm_boat: 'toofan_v', battlefield: 'maidan_v', evening_field: 'sanjh_v', royal_tent: 'shahi_tent_v', arch_hall: 'jawab_v', festival_hall: 'raj_v',
  falling_ring: 'fall_ring' });
// small acts, written in a plan as ordinary actions: {"t": 1.0, "do": "plant"}. One per character per shot.
const ACTS = { plant: 'plant', pranam: 'pranam', offer: 'show', bless: 'bless', stagger: 'stagger', startle: 'startle', charge: 'charge', pound: 'pound', boat: 'boat' };
window.RESPECT_BLOCKED = [...new Set([...(window.RESPECT_BLOCKED || []), 'fall', 'trip', 'stagger'])];
// place-name boards carry Devanagari only in a Hindi film; a plan's own "name" always wins
for (const n of ['dwar_v', 'kaavad_v', 'ram_dwar']) { const f = PROPS[n]; PROPS[n] = (o, S, P, rnd) => f({ ...o, name: o.name !== undefined ? o.name : (window.PLAN_MODE === 'hindi' ? undefined : (n === 'kaavad_v' ? 'KATHA' : false)) }, S, P, rnd); }
