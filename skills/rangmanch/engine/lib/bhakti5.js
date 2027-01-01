// rangmanch DEVOTIONAL PACK 5: figures the granths describe that the earlier packs lacked, so plans stop using wrong
// stand-ins. Brahma with his four faces (three shown), Narad Muni with his veena, Indra with the vajra on Airavata,
// Kamdev with the sugarcane bow, Rati, Balaram with the plough, Yashoda Maiya, the Kirata hunter and Shiva as the
// Kirata; the cow and calf, Brahma's hamsa, the boar (a demon boar only, never Lord Varaha); the Shiva linga on its
// yoni pitha; a white elephant tone and a tusk count for the elephant.
// Fixes for every pack: opts.garland draws a real flower mala on any person; held "none" (or opts quiver:false) puts
// the bow's quiver away (Arjun empty-handed in tapas); "bless" by a trishul-holding Shiva (and Shiva as the Kirata)
// outside darshan raises the OTHER hand in abhaya mudra while the weapon hand stays still.
// Loads after bhakti4.js and only ADDS: every wrapper falls through to the function it replaces.
// Deities, sages and revered figures carry respect:true (never fall, trip or stagger). Our own cut-paper designs.
'use strict';

// ---------- palette ----------
Object.assign(SKIN, { brahma: '#d89052', balaram: '#e8d8bc', kirata: '#7e5638', indra: '#d2a678' });
Object.assign(CLOTH, {
  brahma_red: ['#b8321e', '#f3c75e', '#7e1e12'], nila: ['#2a4a8a', '#e8c66a', '#18305c'], kama_green: ['#3f8a4a', '#f3c7d0', '#27603a'],
  kama_pink: ['#d0607e', '#f6d58a', '#9a3a56'], rati_rose: ['#c9506e', '#f3d38a', '#8e2e48'], yashoda_ochre: ['#d8902a', '#2f6a3a', '#9a6216'],
  kirata_brown: ['#6a4a2a', '#c9a050', '#4a3018'], kirata_leaf: ['#4f6a2e', '#d8c070', '#34481e'], narad_saffron: ['#d98a34', '#f6dc9a', '#a3601c'], yashoda_green: ['#2f6a3a', '#e8c25a', '#1c4426'],
});

// ---------- the cast ----------
const BHAKTI5_TYPES = {
  brahma: { costume: 'dhoti', dhotiColor: 'brahma_red', border: 'pitambar', sashColor: 'saffron', headwear: 'mukut', crownH: .9, beard: 'full', beardColor: '#ece6da', hair: '#e4ddce', held: 'akshamala', heldBack: 'kamandalu', fourArms: ['veda', 'padma'], fourFaces: true, skin: 'brahma', face: 'calm', longHair: true, jewel: true, tilak: true, respect: true, scale: 1.04, label: 'Brahma' },
  narad: { costume: 'dhoti', dhotiColor: 'narad_saffron', border: 'oxblood', sashColor: 'white', headwear: 'topknot', beard: 'none', held: 'veena', skin: 'light', face: 'calm', tilak: 'u', tulsi: true, respect: true, scale: .98, label: 'Narad Muni' },
  indra: { costume: 'dhoti', dhotiColor: 'pitambar', border: 'royal_red', sashColor: 'royal_red', headwear: 'mukut', crownH: .95, beard: 'none', held: 'vajra', skin: 'indra', face: 'calm', longHair: true, jewel: true, tilak: true, respect: true, scale: 1.04, label: 'Indra' },
  kamdev: { costume: 'dhoti', dhotiColor: 'kama_green', border: 'kama_pink', sashColor: 'kama_pink', headwear: 'mukut', crownH: .5, beard: 'none', held: 'ikshu_dhanush', flowerQuiver: true, skin: 'light', face: 'calm', longHair: true, jewel: true, scale: .98, label: 'Kamdev' },
  rati: { costume: 'dress', sari: true, color: 'rati_rose', pattern: 'buti', headwear: 'bun', beard: 'none', held: 'none', skin: 'light', face: 'calm', female: true, jewel: true, scale: .92, label: 'Rati' },
  balaram: { costume: 'dhoti', dhotiColor: 'nila', border: 'pitambar', sashColor: 'pitambar', headwear: 'mukut', crownH: .8, beard: 'none', held: 'hal', skin: 'balaram', face: 'calm', tilak: 'u', longHair: true, jewel: true, broad: true, respect: true, scale: 1.07, label: 'Balaram' },
  yashoda: { costume: 'dress', sari: true, color: 'yashoda_ochre', pattern: 'leaf', headwear: 'veil', veilColor: 'yashoda_green', tiara: false, beard: 'none', held: 'none', skin: 'medium', face: 'calm', female: true, jewel: true, respect: true, scale: .92, label: 'Yashoda' },
  kirata: { costume: 'dhoti', dhotiColor: 'kirata_brown', border: 'kirata_leaf', short: true, sashColor: 'kirata_leaf', headwear: 'leafband', beard: 'short', beardColor: '#1a1210', hair: '#1a1210', held: 'bow', quiver: true, skin: 'kirata', face: 'calm', longHair: true, scale: 1.0, label: 'Kirata' },
  kirata_shiva: { costume: 'dhoti', dhotiColor: 'kirata_brown', border: 'kirata_leaf', short: true, sashColor: 'kirata_leaf', headwear: 'kirata_jata', beard: 'none', hair: '#2a1c14', held: 'bow', quiver: true, skin: 'kirata', face: 'calm', thirdEye: true, longHair: true, rudraksha: true, faintHalo: true, respect: true, scale: 1.03, label: 'Shiva as the Kirata' },
};
Object.assign(PERSON_TYPES, BHAKTI5_TYPES);
Object.assign(PERSON_ALIAS, { brahmaji: 'brahma', brahmadev: 'brahma', pitamah: 'brahma', narada: 'narad', narad_muni: 'narad', naradmuni: 'narad', devarshi_narad: 'narad',
  indradev: 'indra', devraj: 'indra', devendra: 'indra', kama: 'kamdev', kamadeva: 'kamdev', madan: 'kamdev', manmatha: 'kamdev', rati_devi: 'rati',
  balarama: 'balaram', baldev: 'balaram', balbhadra: 'balaram', balabhadra: 'balaram', haladhar: 'balaram', yashoda_maa: 'yashoda', yashoda_ma: 'yashoda', yashoda_maiya: 'yashoda', yasoda: 'yashoda',
  kirat: 'kirata', hunter: 'kirata', kirat_shiva: 'kirata_shiva', kiratarjuniya_shiva: 'kirata_shiva' });
Object.assign(RICH, { brahma: { halo: 1, garland: 'red', scarf: 'saffron' }, indra: { halo: 1, garland: 'marigold', scarf: 'royal_red' }, balaram: { halo: 1, garland: 'jasmine', scarf: 'nila' },
  kamdev: { garland: 'red', scarf: 'kama_pink' }, narad: { scarf: null } });
Object.assign(BLOUSE, { rati_rose: '#2f6a64', yashoda_ochre: '#2f6a3a' });

// ---------- held items (forearm-local: the hand is at (0,100); items point up, -y, from the hand) ----------
const M5 = {};
M5.veda = () => piece('M-48,-48 L48,-48 L48,-10 L-48,-10 Z', '#b8321e', { cw: 4, trim: 'url(#goldV)', tw: 5, extra: '<path d="M-48,-30 H48" stroke="#f3cd7a" stroke-width="3"/><path d="M-16,-48 V-10 M16,-48 V-10" stroke="#f3cd7a" stroke-width="3.4"/><circle cx="0" cy="-29" r="5.4" fill="url(#goldV)" stroke="#5a3a10" stroke-width="1.2"/>' }) +
  piece('M-52,-54 L52,-54 L52,-46 L-52,-46 Z', '#6a4526', { cw: 3, sh: false }) + piece('M-52,-12 L52,-12 L52,-4 L-52,-4 Z', '#6a4526', { cw: 3, sh: false });
M5.kamandalu = () => // hangs from the hand by its arched handle; a round brass pot with a spout
  '<path d="M-20,40 C-24,8 -12,-4 0,-4 C12,-4 24,8 20,40" fill="none" stroke="#3b2608" stroke-width="9"/><path d="M-20,40 C-24,8 -12,-4 0,-4 C12,-4 24,8 20,40" fill="none" stroke="url(#goldV)" stroke-width="5"/>' +
  piece('M30,44 C48,40 56,30 62,18 L68,22 C62,40 52,52 34,58 Z', 'url(#bronze)', { cw: 3, ew: 2 }) +
  piece('M-14,34 L14,34 L16,42 C34,48 40,64 38,78 C34,96 18,104 0,104 C-18,104 -34,96 -38,78 C-40,64 -34,48 -16,42 Z', 'url(#bronze)', { cw: 4, extra: '<path d="M-36,66 C-12,74 12,74 36,66" stroke="#7a2a22" stroke-width="3" fill="none"/><path d="M-30,84 C-10,90 10,90 30,84" stroke="#8a5f1f" stroke-width="2" fill="none"/><path d="M-22,52 C-28,62 -30,72 -28,82" stroke="#fff0c4" stroke-width="3" fill="none" opacity=".6"/>' });
M5.akshamala = () => { let s = ''; for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2; s += `<circle cx="${r1(12 * Math.sin(a))}" cy="${r1(38 - 34 * Math.cos(a))}" r="4.2" fill="${i % 2 ? '#8a2a1e' : '#a8402a'}" stroke="#3b1a10" stroke-width="1"/>`; }
  return s + '<path d="M0,72 L-4,92 M0,72 L4,92 M0,72 L0,94" stroke="#c0261e" stroke-width="3"/><circle cx="0" cy="72" r="5" fill="url(#goldV)" stroke="#3b2608" stroke-width="1"/>'; };
M5.veena = () => { // Narad's mahati veena: a long dandi, two gourds (tumba) hung under it, a curled finial, frets and strings
  const tumba = (y, r) => `<path d="M6,${y - r * .7} L${30 - r * .5},${y - r * .75}" stroke="#3b2608" stroke-width="5"/>` + piece(ell(30, y, r, r * .92), '#c9873a', { cw: 4, extra: `<path d="M${r1(30 - r * .7)},${r1(y - r * .3)} C${r1(30 - r * .2)},${r1(y - r * .5)} ${r1(30 + r * .3)},${r1(y - r * .5)} ${r1(30 + r * .7)},${r1(y - r * .25)}" stroke="#7a4a1a" stroke-width="2" fill="none"/><circle cx="${r1(30 - r * .35)}" cy="${r1(y - r * .35)}" r="${r1(r * .18)}" fill="#f0c070" opacity=".6"/>` });
  let fr = ''; for (let y = -200; y <= 40; y += 20) fr += `<path d="M-7,${y} H7" stroke="#f3cd7a" stroke-width="2.4"/>`;
  return tumba(-190, 34) + tumba(46, 38) + piece('M-7,-262 L7,-262 L7,96 L-7,96 Z', '#7a4524', { cw: 4, extra: fr + '<path d="M-2,-250 V90 M2,-250 V90" stroke="#efe4c8" stroke-width=".9"/>' }) +
    piece('M-8,-262 C-10,-282 4,-300 18,-292 C28,-284 22,-270 12,-272 C6,-272 4,-266 8,-262 Z', GOLD, { cw: 3 }) + piece('M-9,92 L9,92 L7,106 L-7,106 Z', GOLD, { cw: 3, sh: false });
};
M5.kartal = () => piece('M-10,-34 L10,-34 L10,-4 L-10,-4 Z', '#8a5a2a', { cw: 3, extra: '<circle cx="0" cy="-26" r="3.4" fill="url(#goldV)"/><circle cx="0" cy="-12" r="3.4" fill="url(#goldV)"/>' }) +
  piece('M-4,-36 L18,-40 L20,-10 L-2,-6 Z', '#a06a32', { cw: 3, extra: '<circle cx="9" cy="-30" r="3.4" fill="url(#goldV)"/><circle cx="10" cy="-16" r="3.4" fill="url(#goldV)"/>' });
M5.vajra = () => { // the thunderbolt: a round grip, two lotus-bud ends, each with a central spike and four curved prongs closing on it
  const end = k => { const y0 = -26 * k, y1 = -92 * k, f = dx => `M${r1(dx * .4)},${y0} C${r1(dx * 1.6)},${r1(y0 - 22 * k)} ${r1(dx * 1.4)},${r1(y1 + 22 * k)} 0,${y1}`;
    return [[-26, '#e0a848'], [26, '#e0a848'], [-14, '#f3cd7a'], [14, '#f3cd7a']].map(([dx, c]) => `<path d="${f(dx)}" fill="none" stroke="#3b2608" stroke-width="9" stroke-linecap="round"/><path d="${f(dx)}" fill="none" stroke="${c}" stroke-width="5" stroke-linecap="round"/>`).join('') +
      piece(`M-6,${y0} L6,${y0} L3,${r1(y1 - 6 * k)} L-3,${r1(y1 - 6 * k)} Z`, 'url(#steel)', { cw: 3, ew: 2, sh: false }) + piece(ell(0, r1(y0 - 2 * k), 20, 9), GOLD, { cw: 3, ew: 2, sh: false, extra: [-12, 0, 12].map(x => `<path d="M${x},${r1(y0 - 2 * k)} l-4,${-8 * k} h8 Z" fill="#f3cd7a" stroke="#5a3a10" stroke-width="1"/>`).join('') }); };
  return end(1) + end(-1) + piece('M-9,-26 L9,-26 L9,26 L-9,26 Z', GOLD, { cw: 3, extra: '<path d="M-9,-14 H9 M-9,0 H9 M-9,14 H9" stroke="#8a2f24" stroke-width="2.4"/>' }) + gem(0, 0, 5.4);
};
M5.ikshu = () => { // Kamdev's bow of sugarcane: green, segmented at the nodes, a leaf at each tip; its string is a line of bees
  const d = 'M-30,-252 C20,-200 34,-90 30,-10 L30,10 C34,90 20,200 -30,252 L-38,246 C8,190 20,90 18,10 L18,-10 C20,-90 8,-190 -38,-246 Z';
  let nodes = ''; for (const t of [-210, -160, -110, -60, 60, 110, 160, 210]) { const x = 26 - 30 * Math.pow(Math.abs(t) / 252, 2.2); nodes += `<path d="M${r1(x - 9)},${t - 3} L${r1(x + 9)},${t + 3}" stroke="#2f5a22" stroke-width="3"/><path d="M${r1(x - 8)},${t - 7} L${r1(x + 8)},${t - 1}" stroke="#bfe08a" stroke-width="1.6"/>`; }
  let bees = ''; for (let y = -232; y <= 232; y += 18) bees += `<ellipse cx="${r1(-32 + 1.5 * Math.sin(y))}" cy="${y}" rx="4.6" ry="3.2" fill="#1a1410"/><path d="M${r1(-35 + 1.5 * Math.sin(y))},${y - 1} h6" stroke="#e8c040" stroke-width="1.6"/>`;
  const leaf = (y, s) => piece(`M-34,${y} C-58,${y - s * 20} -64,${y - s * 50} -50,${y - s * 72} C-36,${y - s * 50} -26,${y - s * 24} -34,${y} Z`, '#4f8a2e', { cw: 3, ew: 1.6, sh: false, extra: `<path d="M-34,${y} C-44,${y - s * 30} -48,${y - s * 50} -50,${y - s * 68}" stroke="#a8d070" stroke-width="1.4" fill="none"/>` });
  return '<path d="M-32,-246 C-34,-120 -34,120 -32,246" fill="none" stroke="#3a2a10" stroke-width="1.4" opacity=".7"/>' + bees + leaf(-248, 1) + leaf(248, -1) + piece(d, '#6fa840', { cw: 4, card: '#e8f0c0', extra: nodes }) +
    piece('M14,-18 L34,-18 L34,18 L14,18 Z', '#d0607e', { cw: 3, extra: '<path d="M14,-8 H34 M14,0 H34 M14,8 H34" stroke="#f6d58a" stroke-width="1.6"/>' });
};
M5.hal = () => // Balaram's plough (hala): a long shaft, a curved iron share at the top bound with gold, a blue cord with a tassel
  piece('M-5,-300 L5,-300 L5,170 L-5,170 Z', '#7a4a24', { cw: 4, extra: '<path d="M-5,-260 H5 M-5,-130 H5 M-5,140 H5" stroke="#d8a443" stroke-width="4"/>' }) +
  piece('M-6,-296 C-8,-330 10,-372 46,-388 C74,-398 96,-388 104,-372 C86,-376 68,-370 54,-360 C70,-350 82,-334 86,-316 C64,-332 40,-336 22,-326 C12,-318 6,-306 6,-296 Z', 'url(#steel)', { cw: 4, extra: '<path d="M8,-302 C14,-336 40,-368 90,-376" stroke="#8d8676" stroke-width="1.8" fill="none"/>' }) +
  piece('M-10,-310 L10,-310 L9,-292 L-9,-292 Z', GOLD, { cw: 3, extra: '<circle cx="0" cy="-301" r="3.4" fill="#9c2a22"/>' }) +
  '<path d="M4,-292 C20,-276 22,-256 14,-240" stroke="#2a4a8a" stroke-width="4" fill="none"/><circle cx="14" cy="-238" r="5" fill="url(#goldV)" stroke="#3b2608" stroke-width="1"/>';
const HELD5 = { veda: 'veda', pustak: 'veda', pustaka: 'veda', book: 'veda', kamandalu: 'kamandalu', kamandal: 'kamandalu', akshamala: 'akshamala', japamala: 'akshamala', mala: 'akshamala',
  veena: 'veena', vina: 'veena', kartal: 'kartal', vajra: 'vajra', ikshu_dhanush: 'ikshu', sugarcane_bow: 'ikshu', hal: 'hal', hala: 'hal', plough: 'hal', plow: 'hal' };
const _m5heldArt = heldArt;
heldArt = function (kind, o, p = '') {
  const k = HELD5[kind]; if (k) return T(0, 100, [A(M5[k]())], k === 'ikshu' ? .8 : 1, k === 'ikshu' ? .8 : 1);
  return _m5heldArt(kind, o, p);
};

// ---------- headwear: the Kirata's leaf band, Shiva-Kirata's jata with the crescent ----------
function leafBand(o, feathers = 3) {
  let lv = ''; for (let i = 0; i < 7; i++) { const x = -30 + i * 12, y = -94 - 4 * Math.sin(Math.PI * i / 6), a = -60 + i * 20; lv += `<g transform="translate(${x},${r1(y)}) rotate(${a})">` + piece('M0,0 C-7,-8 -6,-20 0,-26 C6,-20 7,-8 0,0 Z', i % 2 ? '#4f7a2e' : '#6a9a3a', { cw: 2.4, ew: 1.4, sh: false, extra: '<path d="M0,-2 V-22" stroke="#cfe0a0" stroke-width="1"/>' }) + '</g>'; }
  const fe = (x, y, a, c, eye) => `<g transform="translate(${x},${y}) rotate(${a})">` + piece('M0,0 C-10,-20 -12,-56 -4,-84 C2,-90 8,-90 10,-84 C14,-56 10,-20 0,0 Z', c, { cw: 3, ew: 1.6, extra: '<path d="M1,-2 L3,-82" stroke="#f3ead2" stroke-width="1.6"/>' + (eye ? '<ellipse cx="3" cy="-72" rx="6" ry="9" fill="#1f5aa8" stroke="#c9a43a" stroke-width="2.4"/>' : '<path d="M-6,-30 L8,-38 M-7,-50 L9,-56" stroke="#3a2a1a" stroke-width="2"/>') }) + '</g>';
  const fs = [fe(-14, -102, -14, '#2f6a4a', true), fe(-24, -98, -34, '#e8dcc0', false), fe(-32, -94, -56, '#8a5a2a', false)].slice(0, feathers).reverse().join('');
  return fs + piece('M-34,-90 C-10,-102 24,-102 46,-92 L46,-82 C24,-92 -10,-92 -34,-80 Z', '#6a3a1e', { cw: 3, extra: '<path d="M-34,-85 C-10,-96 24,-96 46,-87" stroke="#c0261e" stroke-width="2.4" fill="none" stroke-dasharray="5 4"/>' }) + lv;
}
const _m5headwear = headwear;
headwear = function (p, o, hairC) {
  if (o.headwear === 'leafband') return [A(hairCapPiece(hairC) + leafBand(o, 3))];
  if (o.headwear === 'kirata_jata') return [A(jataBunArt({ ...o, crescent: true }, p) + leafBand(o, 1))];
  return _m5headwear(p, o, hairC);
};

// ---------- Brahma's faces: the near face, and two more behind it, slightly smaller (the fourth looks away from us) ----------
function sideFaces(p, o) {
  const k = .84, o2 = { ...o, skin: shade(skinColor(o.skin), -.1), fourFaces: false, rich: null, crownH: (o.crownH || 1) * .8 };
  return [T(-34, 6, humanBhaktiHead(p + 'fb.', o2), -k, k), T(30, 2, humanBhaktiHead(p + 'ff.', o2), k, k)];
}

// ---------- a flower mala for anyone (opts.garland: true | 'marigold' | 'jasmine' | 'red' | 'head') ----------
function malaArt(kind) {
  const cols = GARL[kind] || GARL.marigold, alt = kind === 'jasmine' ? GARL.marigold : GARL.jasmine;
  return '<path d="M-30,-160 Q8,-30 44,-154" fill="none" stroke="#3e5228" stroke-width="3"/>' + flowers(quad([-30, -160], [8, -30], [44, -154], 16), 9, cols) + flowers(quad([-26, -150], [8, -40], [40, -146], 8), 4.4, alt) +
    flowers([[8, -84], [6, -70]], 8, cols) + '<path d="M6,-64 L4,-44 M8,-64 L12,-46" stroke="#c0261e" stroke-width="3"/>';
}
function headMala(kind) { const cols = GARL[kind] || GARL.marigold; return flowers(quad([-32, -94], [8, -112], [48, -92], 9), 7.4, cols); }
function flowerQuiverArt() { // Kamdev's five flower arrows (pancha bana): lotus, ashoka, mango blossom, jasmine, blue lotus
  const tips = ['#f0a8b8', '#e0452e', '#f3d58a', '#fff6e0', '#4a78c8'];
  return [[-50, -180, -64, -236], [-45, -182, -54, -244], [-40, -184, -44, -248], [-35, -186, -34, -246], [-30, -188, -24, -240]].map(([x0, y0, x1, y1], i) => `<path d="M${x0},${y0} L${x1},${y1}" stroke="#4f7a2e" stroke-width="4"/><path d="${star(x1, y1 - 6, 10, 6, 6, i * 13)}" fill="${tips[i]}" stroke="#4a2410" stroke-width="1.2"/><circle cx="${x1}" cy="${y1 - 6}" r="3" fill="#f3cd7a"/>`).join('') +
    piece('M-52,-176 L-30,-186 L-2,-10 L-24,-2 Z', '#d0607e', { trim: C.gold, tw: 5, extra: '<path d="M-44,-150 L-18,-160 M-34,-80 L-10,-88" stroke="url(#goldV)" stroke-width="5"/>' + flowers([[-30, -120], [-22, -60]], 6, GARL.jasmine) });
}
function tulsiMala() { return '<path d="M-24,-164 C-14,-120 10,-96 24,-90 C34,-110 40,-140 42,-162" fill="none" stroke="#2f5a22" stroke-width="4.6" stroke-dasharray="0.1 6.4" stroke-linecap="round"/><path d="M22,-92 l3,10 l3,-10 Z" fill="#2f5a22"/>'; }
const _m5torsoArt = torsoArt;
torsoArt = function (o) { let s = _m5torsoArt(o); if (o.tulsi) s += tulsiMala(); return s; };

const _m5opts = personOpts;
personOpts = function (type, opts = {}) {
  const o = _m5opts(type, opts), base = PERSON_TYPES[o.type] || {};
  if (opts.garland !== undefined && opts.garland !== false && !base.garland) { o.mala = opts.garland === true ? 'marigold' : opts.garland; o.garland = false; } // a type's own vanamala stays as it is
  const bowType = ['dhanush', 'bow', 'ikshu_dhanush', 'bow_x'].includes(base.held);
  if (opts.quiver === false || (opts.held === 'none' && bowType && opts.quiver === undefined)) { o.quiver = false; o.quiverBack = false; o.flowerQuiver = false; }
  return o;
};
const _m5build = buildPerson;
buildPerson = function (p, o) {
  const b = _m5build(p, o), last = b.main[b.main.length - 1], hj = findJ(last, p + 'head');
  if (o.fourFaces && hj && o.pose !== 'darshan') hj.kids.unshift(...sideFaces(p, o));
  if (o.flowerQuiver) b.main.unshift(J(p + 'torso', 0, 0, 0, [A(flowerQuiverArt())]));
  if (o.faintHalo && o.halo !== false) b.back.unshift(J(p + 'torso', 0, 0, 0, [T(8, -168, [A(`<g opacity=".42">${haloArt()}</g>`)], 1.16)]));
  if (o.mala && o.mala !== 'head') b.main.splice(b.main.length - 1, 0, J(p + 'torso', 0, 0, 0, [A(malaArt(o.mala))]));
  if (o.mala === 'head' && hj) hj.kids.push(A(headMala('marigold')));
  return b;
};
const _m5rest = personRest;
personRest = function (p, o, mode = 'stand') {
  const P = _m5rest(p, o, mode), set = (k, v) => { P[p + k] = v; }, stand = mode === 'stand' && (!o.pose || o.pose === 'stand'), h = HELD5[o.held], hb = HELD5[o.heldBack];
  if (stand && h === 'veena') { set('fua', -20); set('ffa', -40); set('held', 70); }
  if (h === 'vajra') { if (stand) { set('fua', -20); set('ffa', -80); set('held', 100); } else { set('fua', -50); set('ffa', -70); set('held', 120); } } // seated (on Airavata) the vajra is raised above the howdah rail
  if (h === 'hal') { if (stand) { set('fua', -30); set('ffa', -22); } set('held', stand ? 52 : 40); }
  if (h === 'ikshu') { if (stand) { set('fua', -8); set('ffa', -34); } set('held', stand ? 54 : 70); }
  if (stand && h === 'veda') { set('fua', -22); set('ffa', -70); set('held', 92); }
  if (h === 'akshamala' || h === 'kamandalu') set('held', -((P[p + 'fua'] || 0) + (P[p + 'ffa'] || 0))); // hangs straight down from the hand
  if (stand && hb === 'kamandalu') { set('bua', 6); set('bfa', -12); set('heldB', 6); }
  if (stand && hb === 'kartal') { set('bua', -24); set('bfa', -64); set('heldB', 88); }
  return P;
};

// ---------- bless with the free hand: Shiva keeps the trishul (or the Kirata's bow) still and raises the other hand ----------
const LONG_HELD = ['trishul', 'hal', 'hala', 'plough', 'plow', 'bow', 'dhanush', 'ikshu_dhanush', 'sugarcane_bow', 'gada', 'spear', 'vajra', 'veena', 'vina', 'staff', 'axe', 'chandrahas', 'sword'];
const BLESS_FREE = o => o && o.pose !== 'darshan' && o.pose !== 'meditate' && !o.fourArms && !o.manyArms && !o.extraArms && !o.heldBack && (o.type === 'shiva' || o.type === 'kirata_shiva' || LONG_HELD.includes(o.held)); // a weapon or long instrument never swings across the face
const M5SAVE = {};
PS_HOOKS.idle.unshift((a, P) => { const c = a.opts && a.opts.act; if (c && c.do === 'bless' && BLESS_FREE(a.po)) M5SAVE[a.id] = [P['r.fua'], P['r.ffa'], P['r.head']]; }); // before the bless act moves the weapon arm
PS_HOOKS.idle.push((a, P, tau, add, sn) => {
  const o = a.po; if (!o) return; const rp = 'r.', c = a.opts && a.opts.act;
  if (c && c.do === 'bless' && BLESS_FREE(o) && M5SAVE[a.id]) { // abhaya mudra: the far hand up before the chin, palm out, fingers up; the weapon hand stays where it was
    const [f0, f1, h0] = M5SAVE[a.id], k = smoother((tau - (c.at || 0)) / (c.dur || 1)); P[rp + 'fua'] = f0; P[rp + 'ffa'] = f1;
    P[rp + 'bua'] = lerp(P[rp + 'bua'] || 0, -58 + 1.4 * Math.sin(tau * 1.5), k); P[rp + 'bfa'] = lerp(P[rp + 'bfa'] || 0, -104 + 1.2 * Math.sin(tau * 1.5 + .6), k); P[rp + 'head'] = (h0 || 0) + 5 * k;
  }
  // the sugarcane bow, the plough and the veena stay upright whatever the arm or the torso does (as the library does for a staff)
  if ((['ikshu', 'hal', 'veena'].includes(HELD5[o.held]) || o.held === 'trishul') && typeof P[rp + 'held'] === 'number') {
    const R0 = a.rest; P[rp + 'held'] -= (P[rp + 'torso'] || 0) - (R0[rp + 'torso'] || 0) + (P[rp + 'fua'] || 0) - (R0[rp + 'fua'] || 0) + (P[rp + 'ffa'] || 0) - (R0[rp + 'ffa'] || 0);
    // Shiva's trishul stays upright in his fist when he walks or raises his arm; on a strike or throw it tips its
    // prongs forward toward the one he faces, then comes back upright
    if (o.held === 'trishul' && c && (c.do === 'strike' || c.do === 'throw')) {
      const u = (tau - (c.at || 0)) / (c.dur || 1), k = u < .5 ? smoother(u * 2) : smoother((1 - u) * 2);
      P[rp + 'held'] += TRISHUL_AIM * k;
    }
  }
  // a hanging pot or mala stays plumb while the arm sways
  if ((HELD5[o.held] === 'akshamala' || HELD5[o.held] === 'kamandalu') && typeof P[rp + 'held'] === 'number' && !(c && c.do === 'bless')) P[rp + 'held'] = -((P[rp + 'fua'] || 0) + (P[rp + 'ffa'] || 0) + (P[rp + 'torso'] || 0));
  if (HELD5[o.heldBack] === 'kamandalu' && typeof P[rp + 'heldB'] === 'number') P[rp + 'heldB'] = -((P[rp + 'bua'] || 0) + (P[rp + 'bfa'] || 0) + (P[rp + 'torso'] || 0));
});

// ---------- a closed fist round a long shaft (trishul, plough): fingers wrap the shaft, the thumb over them ----------
const TRISHUL_AIM = 70; // degrees the trishul tips forward at the peak of a strike
const FIST_HELD = ['trishul', 'hal', 'hala', 'plough', 'plow'];
function fistArt(skin) { // in the forearm's frame, centred where the shaft passes (0, 100)
  const ed = typeof EDGE !== 'undefined' ? EDGE : '#1a120c';
  return piece('M-14,88 C-18,96 -17,110 -10,116 C-2,121 10,120 15,112 C19,104 17,92 11,87 C4,82 -8,83 -14,88 Z', skin, { cw: 5, shs: .6 }) +
    `<path d="M-15,97 C-8,95 2,96 13,99 M-15,104 C-8,102 2,103 14,106 M-13,111 C-6,109 3,110 12,113" fill="none" stroke="${ed}" stroke-width="2"/>` +
    piece('M-4,86 C4,83 12,86 14,92 C12,96 4,95 -2,93 Z', shade(skin, .08), { cw: 3, sh: false });
}
const _m5arm = armTree;
armTree = function (p, side, o, skin) {
  const t = _m5arm(p, side, o, skin);
  if (side !== 'f' || !FIST_HELD.includes(o.held)) return t;
  const fa = findJ(t, p + 'ffa'), inner = fa && fa.kids && fa.kids.find(n => n.k === 'T');
  if (!inner || !inner.kids) return t;
  const hi = inner.kids.findIndex(n => n && n.k === 'J' && n.name === p + 'held');
  if (hi < 0) return t;
  const handI = inner.kids.findIndex((n, i) => i > hi && n && n.k === 'A');
  if (handI >= 0) inner.kids[handI] = A(fistArt(shade(skin, 0)));
  return t;
};

if (typeof F2 !== 'undefined' && F2.arm) { // the front-facing (darshan) arms close on the shaft the same way
  const _m5F2arm = F2.arm;
  F2.arm = (p, id, o, skin, item, open) => {
    const t = _m5F2arm(p, id, o, skin, item, open);
    if (!FIST_HELD.includes(item)) return t;
    const fa = findJ(t, p + id + 'fa'), inner = fa && fa.kids && fa.kids.find(n => n.k === 'T');
    if (!inner || !inner.kids) return t;
    const hi = inner.kids.findIndex(n => n && n.k === 'J' && n.name === p + id + 'held');
    const handI = hi < 0 ? -1 : inner.kids.findIndex((n, i) => i > hi && n && n.k === 'A');
    if (handI >= 0) inner.kids[handI] = A(fistArt(skin));
    return t;
  };
}

// ---------- the elephant: a white tone (Airavata) and a tusk count ----------
const _m5ele = ANIMALS.elephant.build, ELE_GREY = '#7b746b';
function eleWalk(n, f) { if (!n) return; if (n.k === 'A') n.svg = f(n.svg); for (const k of n.kids || []) eleWalk(k, f); }
ANIMALS.elephant.build = (p, o = {}) => {
  const b = _m5ele(p, o), all = [...b.back, ...b.main, ...(b.rail || [])];
  if (o.tone === 'white') { // the grey of the plain build, its shades and its wrinkle lines, swapped for ivory white
    const map = [[ELE_GREY, '#ece6d8'], [shade(ELE_GREY, -.22), '#cfc7b4'], [shade(ELE_GREY, -.35), '#a89e88'], [shade(shade(ELE_GREY, -.22), -.35), '#958b76'], ['#3e3934', '#9a9080'], ['#5a544d', '#b3aa96']];
    for (const n of all) eleWalk(n, s => map.reduce((q, [x, y]) => q.split(x).join(y), s));
  }
  const n = o.tusks == null ? null : Math.round(+o.tusks);
  if (n != null && n !== 1) {
    let hd = null; for (const q of b.main) hd = hd || findJ(q, p + 'head');
    const t = hd && hd.kids[0] && hd.kids[0].k === 'T' ? hd.kids[0].kids : null;
    if (t) {
      const near = () => t.findIndex(q => q && q.k === 'A' && q.svg.includes('translate(96,70)')), tusk = 'M-6,-6 C14,18 46,30 76,22 C62,40 22,44 -6,20 Z';
      const tk = (x, y, k, c, rot = 0) => A(`<g transform="translate(${x},${y}) rotate(${rot}) scale(${k})">${piece(tusk, c, { cw: 5, extra: '<path d="M30,24 L34,40 M38,26 L42,38" stroke="url(#goldV)" stroke-width="6"/>' })}</g>`);
      if (n <= 0 && near() >= 0) t[near()] = A(t[near()].svg.replace(/<g transform="translate\(96,70\)">[\s\S]*?<\/g>/, ''));
      if (n >= 2) t.unshift(tk(84, 62, .9, '#d8ccb0')); // the far tusk, behind the trunk and head
      if (n >= 4) { t.unshift(tk(90, 50, .72, '#d0c4a6', -16)); const i = near(); if (i >= 0) t.splice(i + 1, 0, tk(100, 54, .78, '#efe4c8', -16)); }
    }
  }
  return b;
};
ANIMALS.airavata = { build: (p, o = {}) => ANIMALS.elephant.build(p, { tone: 'white', tusks: 4, color: 'royal_red', ...o }), rest: elephantRest, scale: .86, kin: 'elephant', respect: true, sit: true, label: 'Airavata' };
ANIMALS.airavat = ANIMALS.white_elephant = ANIMALS.airavata;

// ---------- the cow and calf: no hump, small horns (or none), an udder, a gentle face, a bell on a red cord ----------
const COW_COATS = { white: ['#ece6d8', '#d2cab6', null], brown: ['#9a5f34', '#7a4826', null], spotted: ['#ece6d8', '#d2cab6', '#8a5230'], black: ['#3a3234', '#26201f', null], kapila: ['#c8925a', '#a8743e', null] };
function cowHead(p, c, cd, x, y, o) {
  const horns = o.horns === false || o.calf ? '' : piece('M8,-38 C4,-54 10,-66 20,-70 C18,-60 20,-50 26,-44 Z', '#d8cfb4', { cw: 3, extra: '<circle cx="20" cy="-70" r="3" fill="url(#goldV)"/>' });
  const muz = c === '#3a3234' ? '#5a4a4a' : '#d9a898';
  const face = piece('M-10,-44 C14,-58 40,-50 56,-30 C70,-12 86,14 94,34 C98,48 90,58 76,58 C60,58 46,50 36,40 C20,24 0,8 -10,-6 C-18,-20 -18,-34 -10,-44 Z', c, { extra: `<path d="M72,22 C86,22 98,38 94,50 C88,60 72,60 62,52 C62,40 64,28 72,22 Z" fill="${muz}"/><circle cx="86" cy="42" r="2.4" fill="#3a2a1a"/><path d="M64,54 C72,58 82,58 88,54" stroke="#3a2a1a" stroke-width="1.6" fill="none"/>` +
    '<path d="M22,-22 C27,-29 39,-29 43,-21 C37,-16 28,-16 22,-22 Z" fill="#fff4dc" stroke="#2a1a10" stroke-width="2"/><circle cx="34" cy="-21.5" r="4.2" fill="#3a2418"/><circle cx="35" cy="-22" r="1.6" fill="#fff"/><path d="M22,-24 C28,-31 38,-31 44,-23" stroke="#2a1a10" stroke-width="2.6" fill="none" stroke-linecap="round"/><path d="M24,-25 l-3,-5 M29,-28 l-1,-5 M35,-29 l1,-5" stroke="#2a1a10" stroke-width="1.4"/>' +
    '<circle cx="34" cy="-42" r="3.4" fill="#c0261e"/>' });
  const ear = piece('M-4,-34 C-26,-44 -40,-36 -36,-26 C-28,-20 -14,-24 -4,-30 Z', cd, { cw: 4, extra: '<path d="M-10,-31 C-20,-35 -28,-33 -30,-28" stroke="#d9a898" stroke-width="3" fill="none"/>' });
  return J(p + 'head', x, y, 0, [T(x, y, [T(0, 0, [A(horns + face + ear), K(p + 'face', 40, 0, 56)], 1, 1)], o.calf ? 1.3 : 1.15), A(pin(x, y, 8))]);
}
function buildCow(p, o = {}) {
  const [c, cd, spot] = COW_COATS[o.coat] || COW_COATS[o.calf ? 'kapila' : 'white'];
  const body = 'M176,-36 C182,-84 160,-108 124,-114 C60,-122 -60,-122 -130,-116 C-150,-128 -170,-122 -180,-104 C-206,-90 -214,-60 -206,-20 C-198,20 -170,38 -130,38 C-40,46 60,46 142,32 C164,24 172,0 176,-36 Z';
  let spots = ''; if (spot) { const id = uid('cw'); spots = `<clipPath id="${id}"><path d="${body}"/></clipPath><g clip-path="url(#${id})" fill="${spot}">` + ['M-140,-120 C-90,-128 -70,-90 -96,-60 C-120,-40 -170,-60 -176,-90 Z', 'M10,-124 C50,-126 70,-96 50,-70 C30,-50 -10,-70 -6,-100 Z', 'M110,-60 C140,-70 170,-40 160,0 C140,20 100,0 100,-30 Z', 'M-60,0 C-30,-12 0,4 -10,30 C-30,44 -70,34 -60,0 Z'].map(d => `<path d="${d}"/>`).join('') + '</g>'; }
  const udder = o.calf ? '' : piece('M-104,28 C-104,60 -62,70 -50,52 C-46,42 -48,32 -54,26 Z', '#e8b0a4', { cw: 3, ew: 2, extra: '<path d="M-92,58 L-92,70 M-78,62 L-78,74 M-64,60 L-64,70" stroke="#c98a80" stroke-width="5" stroke-linecap="round"/>' });
  const dew = piece('M150,-30 C158,-6 154,18 142,32 L130,28 C140,10 140,-10 138,-30 Z', c, { cw: 4 });
  const tail = J(p + 'tail', -200, -96, 0, [T(-200, -96, [A(piece('M0,-4 C-16,24 -20,70 -14,120 L-6,120 C-10,72 -4,28 6,2 Z', c, { cw: 4 }) + piece('M-20,114 C-28,132 -18,146 -10,148 C-2,140 0,126 -6,114 Z', '#5a4a3a', { cw: 4 }))])]);
  const bell = '<path d="M126,-96 C138,-60 146,-24 144,6" stroke="#c0261e" stroke-width="6" fill="none"/><path d="M126,-96 C138,-60 146,-24 144,6" stroke="#f3cd7a" stroke-width="2" fill="none" stroke-dasharray="0.1 8" stroke-linecap="round"/>' + piece('M136,6 L152,6 L156,26 L132,26 Z', 'url(#goldV)', { cw: 3, ew: 1.8, extra: '<circle cx="144" cy="28" r="3" fill="#3b2608"/>' });
  const neck = piece('M104,-116 C140,-132 178,-120 196,-96 C206,-80 204,-60 192,-46 C176,-40 160,-36 150,-30 C146,-60 130,-92 104,-116 Z', c, { cw: 4 });
  const main = [tail, A(piece(body, c, { extra: spots + '<path d="M-180,-20 C-80,0 60,4 150,-10" stroke="#00000018" stroke-width="3" fill="none"/><path d="M-150,-110 C-140,-96 -138,-84 -142,-72" stroke="#00000022" stroke-width="2.4" fill="none"/>' }) + dew + udder + neck + bell),
    T(110, 22, [horseLeg(p, 'fn', c, false)]), T(-150, 12, [horseLeg(p, 'hn', c, true)]), cowHead(p, c, cd, 184, -96, o)];
  const back = [T(84, 20, [horseLeg(p, 'ff', cd, false)]), T(-176, 10, [horseLeg(p, 'hf', cd, true)])];
  return { back, main, foot: 210, seat: [-20, -120, .84], pivot: [-150, 210], height: 400 };
}

// ---------- the hamsa: Brahma's great white swan, a small crown and a jewelled collar; carries Brahma (rides: "hamsa") ----------
function buildHamsa(p, o = {}) {
  const c = '#f4efe2', cd = '#e2dac6', line = '#b8ac90';
  const body = 'M170,-60 C176,-20 130,24 40,30 C-40,36 -130,26 -190,-6 C-224,-26 -244,-72 -236,-120 C-206,-98 -170,-90 -130,-94 C-60,-104 20,-112 90,-104 C140,-98 166,-86 170,-60 Z';
  let sc = ''; for (let i = 0; i < 6; i++) sc += `<path d="M${-150 + i * 46},-56 a22,16 0 0 0 44,0" fill="none" stroke="${line}" stroke-width="2"/>`;
  const wing = 'M130,-100 C70,-150 -40,-158 -150,-136 C-196,-128 -226,-128 -248,-146 C-232,-110 -196,-74 -110,-60 C-20,-48 80,-56 130,-100 Z';
  let fe = ''; for (let i = 0; i < 7; i++) { const x = -210 + i * 46; fe += `<path d="M${x},${r1(-80 - 10 * Math.sin(i))} C${x + 20},${r1(-110 - 6 * Math.sin(i))} ${x + 40},${r1(-116 - 4 * Math.sin(i))} ${x + 60},-110" fill="none" stroke="${line}" stroke-width="2.2"/>`; }
  const tail = [[-34, '#e8e0cc'], [-14, c], [6, c]].map(([a, f]) => `<g transform="translate(-226,-112) rotate(${a})">` + piece('M0,8 C-14,-4 -30,-26 -36,-62 C-20,-48 -6,-30 10,-6 Z', f, { cw: 4, extra: `<path d="M0,4 C-12,-14 -24,-34 -32,-56" stroke="${line}" stroke-width="2" fill="none"/>` }) + '</g>').join('');
  const neckD = 'M110,-60 C150,-90 190,-130 180,-190 C172,-236 146,-262 152,-306 L184,-306 C178,-268 204,-236 212,-190 C222,-120 180,-60 150,-36 Z';
  const head = J(p + 'head', 166, -300, 0, [A(piece('M140,-312 C140,-344 170,-358 196,-346 C210,-338 214,-322 206,-306 C190,-294 160,-292 140,-312 Z', c, { extra:
    '<circle cx="184" cy="-328" r="4.4" fill="#1a120a"/><circle cx="185" cy="-329" r="1.4" fill="#fff"/>' }) + piece('M200,-338 C212,-338 240,-330 262,-318 C240,-312 216,-308 204,-310 Z', '#e8862a', { cw: 3, extra: '<path d="M204,-322 L256,-318" stroke="#8a4a12" stroke-width="1.6"/>' }) +
    piece('M196,-346 C202,-350 210,-348 212,-340 C208,-334 200,-334 196,-338 Z', '#1a120a', { cw: 2, sh: false }) +
    piece('M150,-350 L156,-370 L166,-356 L176,-374 L184,-356 L194,-366 L196,-346 C180,-352 166,-354 150,-350 Z', GOLD, { cw: 3, extra: '<circle cx="176" cy="-358" r="3.4" fill="#9c2a22"/>' })), K(p + 'face', 184, -328, 40)]);
  const neck = J(p + 'neck', 130, -60, 0, [A(piece(neckD, c, { extra: `<path d="M150,-90 C186,-130 196,-170 186,-210" stroke="${line}" stroke-width="2" fill="none"/>` }) + pearls(quad([118, -70], [146, -40], [170, -60], 9), 4) + gem(146, -46, 6)), head]);
  const saddle = o.saddle === false ? '' : piece('M-120,-136 C-70,-150 20,-152 60,-140 L54,-96 C10,-88 -70,-88 -116,-96 Z', fabric('buti', o.color || 'brahma_red'), { cw: 4, trim: 'url(#goldV)', tw: 8, extra: pearls(quad([-114, -96], [-30, -84], [54, -96], 14), 3) });
  const leg = (x, k) => `<path d="M${x},20 L${x + 4},66" stroke="#8a4a12" stroke-width="11" stroke-linecap="round"/><path d="M${x},20 L${x + 4},66" stroke="${k}" stroke-width="7" stroke-linecap="round"/>` + piece(`M${x - 14},70 L${x + 30},70 L${x + 22},60 L${x + 4},62 Z`, k, { cw: 3, ew: 1.8, sh: false });
  const back = [A(leg(-34, '#c96a1a'))];
  const main = [A(tail + piece(body, c, { extra: sc })), neck, A(piece(wing, cd, { card: '#fffbea', extra: fe }) + saddle + leg(0, '#e8862a'))];
  return { back, main, foot: 72, seat: [-40, -130, .84], pivot: [0, 72], height: 440 };
}
function hamsaRest(p) { return { [p + 'neck']: 0, [p + 'head']: 0 }; }

// ---------- the boar: a demon boar (e.g. the asura Muka in the Kirata story); NEVER Lord Varaha ----------
function buildBoar(p, o = {}) {
  const c = o.color || '#4e3c32', cd = shade(c, -.25), hl = '#7a6456';
  const body = 'M150,-40 C160,-90 124,-128 50,-132 C-20,-138 -100,-120 -146,-92 C-180,-70 -186,-24 -168,4 C-150,28 -100,30 -60,28 L80,28 C124,24 146,6 150,-40 Z';
  let br = ''; for (let x = -150; x <= 110; x += 13) { const y = -96 - 34 * Math.sin(Math.PI * (x + 160) / 290); br += `<path d="M${x},${r1(y + 8)} L${x + 5},${r1(y - 14)} L${x + 10},${r1(y + 8)}" fill="#241a16" stroke="#8a7060" stroke-width="1"/>`; }
  const head = J(p + 'head', 124, -64, 0, [T(124, -64, [A(piece('M-14,-44 C20,-50 60,-32 96,-6 C108,2 110,20 100,26 C72,34 34,34 0,26 C-14,10 -20,-24 -14,-44 Z', c, { extra:
    '<path d="M94,-10 C108,-10 116,6 110,24 L98,28 C100,14 100,2 94,-10 Z" fill="#b08070" stroke="#2a1a14" stroke-width="1.6"/><circle cx="104" cy="8" r="2" fill="#120e0c"/><circle cx="104" cy="16" r="2" fill="#120e0c"/>' +
    '<path d="M30,-20 C34,-25 42,-25 46,-19 C42,-15 34,-15 30,-20 Z" fill="#e8c080" stroke="#120e0c" stroke-width="1.6"/><circle cx="39" cy="-19.5" r="2.6" fill="#7a1a10"/><path d="M26,-28 L48,-22" stroke="#120e0c" stroke-width="3.6" stroke-linecap="round"/>' }) +
    piece('M72,22 C82,10 84,-6 78,-20 C90,-8 94,10 84,26 Z', '#f3ead2', { cw: 3, ew: 1.8 }) + piece('M-6,-40 C-14,-62 -4,-74 6,-70 C10,-60 8,-48 2,-40 Z', cd, { cw: 3 })), K(p + 'face', 40, -10, 44)]), A(pin(124, -64, 8))]);
  const tail = J(p + 'tail', -172, -50, 0, [T(-172, -50, [A('<path d="M0,0 C-16,6 -20,22 -12,30 C-6,36 -16,44 -22,40" stroke="#120e0c" stroke-width="5" fill="none" stroke-linecap="round"/>')])]);
  const lg = (id, col, hind, x) => T(x, 14, [horseLeg(p, id, col, hind)], .74, .54);
  const main = [tail, A(piece(body, c, { extra: `<path d="M-160,-10 C-70,10 60,12 140,-4" stroke="${hl}" stroke-width="3" fill="none" opacity=".6"/>` }) + br), lg('fn', c, false, 96), lg('hn', c, true, -126), head];
  const back = [lg('ff', cd, false, 76), lg('hf', cd, true, -146)];
  return { back, main, foot: 14 + 106, pivot: [-126, 120], height: 260 };
}

Object.assign(ANIMALS, {
  cow: { build: buildCow, rest: quadRest, scale: .94, respect: true, label: 'Cow (gau mata)' },
  calf: { build: (p, o) => buildCow(p, { ...o, calf: true }), rest: quadRest, scale: .55, respect: true, label: 'Calf' },
  hamsa: { build: buildHamsa, rest: hamsaRest, scale: 1.0, respect: true, sit: true, label: "Brahma's hamsa" },
  boar: { build: buildBoar, rest: quadRest, scale: .9, label: 'Wild boar' },
});
ANIMALS.gau = ANIMALS.gai = ANIMALS.gomata = ANIMALS.kamadhenu = ANIMALS.cow; ANIMALS.bachhda = ANIMALS.vatsa = ANIMALS.calf; ANIMALS.swan = ANIMALS.hans = ANIMALS.hamsa;
ANIMALS.varaha_boar = ANIMALS.wild_boar = ANIMALS.sukar = ANIMALS.boar; // a DEMON boar only (Muka). Lord Varaha is never this animal
PS_HOOKS.idle.push((a, P, tau) => {
  if (a.po && !a.rides) return; const t = a.rides || a.type, mp = 'm.', S = (per, o = 0) => Math.sin(2 * Math.PI * tau / per + a.phase + o), add = (k, v) => { P[k] = (P[k] || 0) + v; };
  if (['cow', 'calf', 'gau', 'gai', 'gomata', 'kamadhenu', 'bachhda', 'vatsa'].includes(t)) { add(mp + 'head', 2.4 * S(3.1)); add(mp + 'tail', 9 * S(1.5)); }
  if (['hamsa', 'swan', 'hans'].includes(t)) { add(mp + 'neck', 2.2 * S(2.9)); add(mp + 'head', 3 * S(2.3, .8)); }
  if (['boar', 'varaha_boar', 'wild_boar', 'sukar'].includes(t)) { add(mp + 'head', 3 * S(1.3)); add(mp + 'tail', 12 * S(.7)); }
});

// ---------- the Shiva linga on its yoni pitha ----------
// {x, y (the foot of the pedestal), scale, offering: true (bel leaves + flowers; false = bare), spout: 'right' | 'left', glow: true, layer}
PROPS.shivling = (o, S, P, rnd) => {
  const x = X(o, .5), y = Y(o, STAGE.floorY / H), s = SC(o) * (STAGE.fmt === '16x9' ? 1.05 : 1.2), k = o.spout === 'left' ? -1 : 1, L = (dx, dy) => `${r1(x + dx * s * k)},${r1(y + dy * s)}`, sx = v => r1(x + v * s * k), sy = v => r1(y + v * s);
  const stone = '#2a2628', stoneL = '#4a4446', card = '#c9b48a';
  const t1 = piece(`M${L(-120, 0)} L${L(120, 0)} L${L(112, -30)} L${L(-112, -30)} Z`, stone, { card, cw: 5, extra: `<path d="M${L(-112, -22)} L${L(112, -22)}" stroke="${stoneL}" stroke-width="3"/>` });
  const t2 = piece(`M${L(-98, -30)} L${L(98, -30)} L${L(92, -58)} L${L(-92, -58)} Z`, stone, { card, cw: 5, extra: `<path d="M${L(-92, -50)} L${L(92, -50)}" stroke="${stoneL}" stroke-width="3"/>` });
  const neck = piece(`M${L(-62, -58)} L${L(62, -58)} L${L(70, -76)} L${L(-70, -76)} Z`, stone, { card, cw: 4 });
  // the pitha: a broad dish seen a little from above, its spout (pranala) running out to one side
  const side = piece(`M${L(-150, -100)} C${L(-150, -74)} ${L(-80, -66)} ${L(0, -66)} C${L(80, -66)} ${L(150, -74)} ${L(150, -100)} L${L(240, -98)} C${L(252, -96)} ${L(252, -84)} ${L(242, -82)} L${L(144, -80)} C${L(120, -70)} ${L(70, -62)} ${L(0, -62)} C${L(-90, -62)} ${L(-150, -74)} ${L(-150, -100)} Z`, stone, { card, cw: 5 });
  const top = piece(`M${L(-150, -100)} C${L(-150, -124)} ${L(-80, -134)} ${L(0, -134)} C${L(80, -134)} ${L(150, -124)} ${L(150, -100)} L${L(240, -98)} L${L(240, -94)} L${L(150, -92)} C${L(130, -78)} ${L(70, -72)} ${L(0, -72)} C${L(-80, -72)} ${L(-150, -80)} ${L(-150, -100)} Z`, '#363234', { card, cw: 5, extra:
    `<path d="M${L(-122, -102)} C${L(-118, -118)} ${L(-60, -124)} ${L(0, -124)} C${L(60, -124)} ${L(118, -118)} ${L(122, -102)} C${L(110, -88)} ${L(60, -82)} ${L(0, -82)} C${L(-60, -82)} ${L(-110, -88)} ${L(-122, -102)} Z" fill="#1c1a1c" stroke="${stoneL}" stroke-width="2.4"/>` +
    `<path d="M${L(150, -96)} L${L(236, -96)}" stroke="#1c1a1c" stroke-width="${r1(6 * s)}" stroke-linecap="round"/>` });
  // the linga: a smooth black stone with a domed top, ash bands (tripundra) and a red bindu
  const lin = `M${L(-48, -104)} L${L(-48, -214)} C${L(-48, -260)} ${L(-26, -278)} ${L(0, -278)} C${L(26, -278)} ${L(48, -260)} ${L(48, -214)} L${L(48, -104)} C${L(30, -96)} ${L(-30, -96)} ${L(-48, -104)} Z`;
  const tri = [-196, -182, -168].map(v => `<path d="M${L(-46, v + 4)} C${L(-20, v - 4)} ${L(20, v - 4)} ${L(46, v + 4)}" stroke="#eeeae0" stroke-width="${r1(6 * s)}" fill="none" stroke-linecap="round"/>`).join('') + `<circle cx="${sx(0)}" cy="${sy(-176)}" r="${r1(6.5 * s)}" fill="#c0261e" stroke="#5a0e0a" stroke-width="1.2"/>`;
  const linga = piece(lin, stone, { card, cw: 6, extra: `<path d="M${L(-30, -120)} L${L(-30, -226)} C${L(-30, -250)} ${L(-20, -262)} ${L(-6, -266)}" stroke="#6a6466" stroke-width="${r1(7 * s)}" fill="none" stroke-linecap="round" opacity=".7"/>` + tri });
  const front = `<path d="M${L(-58, -100)} C${L(-40, -88)} ${L(40, -88)} ${L(58, -100)}" stroke="#1c1a1c" stroke-width="${r1(5 * s)}" fill="none"/>`; // the dish's rim in front of the linga's foot
  let off = ''; if (o.offering !== false) { // three-leaved bilva on the crown, flowers in the dish
    const bel = (dx, dy, a) => `<g transform="translate(${sx(dx)},${sy(dy)}) rotate(${a * k}) scale(${r1(s * 100) / 100})">` + [-46, 0, 46].map(r => `<g transform="rotate(${r})">${piece('M0,0 C-10,-8 -10,-26 0,-34 C10,-26 10,-8 0,0 Z', '#4f8a2e', { cw: 2.4, ew: 1.4, sh: false, extra: '<path d="M0,-2 V-30" stroke="#bfe08a" stroke-width="1.2"/>' })}</g>`).join('') + '</g>';
    off = bel(-6, -274, -10) + bel(22, -268, 30) + flowers([[sx(-96), sy(-106)], [sx(-74), sy(-94)], [sx(92), sy(-104)], [sx(118), sy(-100)]], r1(9 * s), ['#f0862a', '#fff6e0', '#f7a93c', '#e0452e']) + flowers([[sx(-14), sy(-280)]], r1(8 * s), ['#fff6e0']);
  }
  const art = t1 + t2 + neck + side + top + linga + front + off;
  const nodes = [...(o.glow ? [liveGlow(x, y - 200 * s, 300 * s, '#ffd27a', .4, P, P + 'g')] : []), A(fx(art))];
  return { layer: o.layer ?? 2, avoid: [Math.min(x - 160 * s * k, x + 260 * s * k), y - 300 * s, Math.max(x - 160 * s * k, x + 260 * s * k), y], nodes, anim: (t, p) => { p[P + 'g'] = 1 + .05 * Math.sin(t * 2.2); } };
};
Object.assign(PROP_ALIAS, { shivlinga: 'shivling', shiv_ling: 'shivling', shivalinga: 'shivling', shiva_linga: 'shivling', linga: 'shivling', lingam: 'shivling' });
