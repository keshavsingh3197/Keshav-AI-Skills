// rangmanch DEVOTIONAL PACK 4: the Mahabharata (Arjun, Karna), Durga Maa with her eight arms and her lion, Narasimha and
// Prahlad, and the two asura kings those stories need (Hiranyakashipu, Mahishasur). Also: festival dress for the gods of
// packs 1 and 2. Loads after the show_*.js files and only ADDS: every wrapper falls through to the function it replaces.
// Gods, heroes and Durga's lion carry respect:true (they never fall, trip or stagger). Our own cut-paper designs.
'use strict';

// ---------- palette ----------
Object.assign(SKIN, { narasimha: '#d79a45', asura: '#6e5848', mahisha: '#54444a', wheat: '#b98050' });
Object.assign(CLOTH, {
  arjun_blue: ['#1f4f8c', '#f0c75e', '#123260'], ivory: ['#ead9b0', '#c08a32', '#bfa878'], surya_red: ['#b5361f', '#f3c75e', '#7a2012'], durga_red: ['#b3202a', '#f3cd7a', '#74121c'],
  asura_plum: ['#54204a', '#d8a443', '#2e1028'], prahlad_gold: ['#e0a52e', '#b5361f', '#a87418'], mahisha_green: ['#24483c', '#d8a443', '#122820'],
});

// ---------- the cast ----------
const BHAKTI4_TYPES = {
  arjun: { costume: 'dhoti', dhotiColor: 'ivory', border: 'arjun_blue', sashColor: 'arjun_blue', headwear: 'mukut', crownH: .68, beard: 'none', moustache: true, held: 'dhanush', quiverBack: true, skin: 'wheat', face: 'calm', longHair: true, jewel: true, tilak: true, kavach: 'steel', respect: true, scale: 1.02, label: 'Arjun' },
  karna: { costume: 'dhoti', dhotiColor: 'surya_red', border: 'pitambar', sashColor: 'pitambar', headwear: 'mukut', crownH: .8, beard: 'none', moustache: true, held: 'dhanush', quiverBack: true, skin: 'light', face: 'calm', longHair: true, jewel: true, tilak: true, kavach: 'sun', respect: true, scale: 1.05, label: 'Karna' },
  durga: { costume: 'dress', sari: true, color: 'durga_red', pattern: 'buti', headwear: 'mukut', crownH: .95, beard: 'none', held: 'none', manyArms: ['chakra', 'trishul', 'padma', 'sword', 'shankh', 'dhanush'], skin: 'light', face: 'calm', thirdEye: true, longHair: true, female: true, jewel: true, respect: true, scale: 1.0, label: 'Durga Maa' },
  narasimha: { costume: 'dhoti', dhotiColor: 'pitambar', border: 'oxblood', sashColor: 'oxblood', headwear: 'mukut', crownH: .95, beard: 'none', held: 'none', fourArms: ['chakra', 'shankh'], skin: 'narasimha', face: 'lion', broad: true, jewel: true, respect: true, scale: 1.14, label: 'Narasimha' },
  prahlad: { costume: 'dhoti', dhotiColor: 'prahlad_gold', border: 'surya_red', short: true, sashColor: 'surya_red', headwear: 'topknot', beard: 'none', held: 'none', namaskar: true, skin: 'light', face: 'calm', tilak: 'u', child: true, jewel: true, scale: .64, headScale: 1.3, respect: true, label: 'Prahlad' },
  hiranyakashipu: { costume: 'dark_armor', color: 'asura_plum', pattern: 'scale', headwear: 'mukut', crownH: .85, beard: 'short', beardColor: '#120c0a', held: 'gada', skin: 'asura', face: 'ravan', hair: '#120c0a', jewel: true, broad: true, scale: 1.12, label: 'Hiranyakashipu' },
  mahishasur: { costume: 'dark_armor', color: 'mahisha_green', pattern: 'scale', headwear: 'horns', beard: 'short', beardColor: '#16110d', held: 'gada', skin: 'mahisha', face: 'rakshasa', hair: '#16110d', jewel: true, broad: true, scale: 1.14, label: 'Mahishasur' },
};
Object.assign(PERSON_TYPES, BHAKTI4_TYPES);
Object.assign(PERSON_ALIAS, { arjuna: 'arjun', karn: 'karna', durga_maa: 'durga', durga_ma: 'durga', maa_durga: 'durga', sherawali: 'durga', narsimha: 'narasimha', narasimh: 'narasimha', narsingh: 'narasimha', nrisimha: 'narasimha', prahlada: 'prahlad', prahalad: 'prahlad',
  hiranyakashyap: 'hiranyakashipu', hiranyakashyapu: 'hiranyakashipu', hiranyakashyipu: 'hiranyakashipu', mahishasura: 'mahishasur', mahisasur: 'mahishasur', buffalo_demon: 'mahishasur' });
// festival dress (halo, garland, scarf) for more of the gods; "rich": false in a plan's opts keeps the plain dress
Object.assign(RICH, { lakshman: { garland: 'jasmine', scarf: 'teal' }, vishnu: { halo: 1, scarf: 'saffron' }, krishna: { halo: 1, scarf: 'teal' }, ganesha: { halo: 1, garland: 'red', scarf: 'ganesha_red' }, garuda: { garland: 'marigold' }, shani: { scarf: 'shani_blue' },
  luv: { scarf: null }, kush: { scarf: null }, arjun: { scarf: 'arjun_blue' }, karna: { sun: 1, scarf: 'surya_red' }, narasimha: { halo: 1, garland: 'marigold', scarf: 'oxblood' }, prahlad: { garland: 'marigold', scarf: null },
  lakshmi: { halo: 1 }, parvati: { halo: 1 }, sita: { halo: 1 }, durga: { halo: 1, garland: 'red' } });

// Shiva keeps his ash, snake and tiger skin: only the halo and bare feet with anklets, and only when he stands
RICH.shiva = { halo: 1 };
const _m4opts = personOpts;
personOpts = function (type, opts = {}) { const o = _m4opts(type, opts); if (o.rich === RICH.shiva && o.pose && o.pose !== 'stand') o.rich = null; return o; };
const _m4belt = beltArt;
beltArt = function (o) { return o.tigerSkin && o.rich ? _m4belt({ ...o, rich: null }) : _m4belt(o); };

// ---------- heads ----------
// Narasimha: a lion's face in profile, three rows of mane, a crown; stern and noble, the mouth on a jaw joint
function maneRow(R0, R1, n, a0, a1, fill, line, cx = 2, cy = -70) { // pointed, slightly curled locks from angle a0 to a1 (degrees, 0 = right, clockwise)
  let s = ''; for (let i = 0; i < n; i++) { const a = a0 + (a1 - a0) * i / (n - 1), k = 1 + .1 * Math.sin(i * 2.3); s += `<g transform="translate(${cx},${cy}) rotate(${r1(a)})">` + piece(`M${R0},-15 C${r1(R0 + (R1 - R0) * .5)},-20 ${r1(R1 * k - 8)},-12 ${r1(R1 * k)},7 C${r1(R1 * k - 16)},6 ${r1(R0 + (R1 - R0) * .5)},18 ${R0},15 Z`, fill, { cw: 3, ew: 1.6, shs: .6, extra: `<path d="M${R0 + 4},0 C${r1(R0 + (R1 - R0) * .5)},-3 ${r1(R1 * k - 20)},-3 ${r1(R1 * k - 8)},4" fill="none" stroke="${line}" stroke-width="1.8"/>` }) + '</g>'; } return s;
}
function narasimhaHead(p, o) {
  const f = '#e0a24a', lt = '#f6d79a', kids = [];
  kids.push(A(piece('M-18,8 L-17,-36 L20,-36 L22,8 Z', f, { cw: 5 })));
  kids.push(J(p + 'mane', 2, -70, 0, [A(maneRow(52, 112, 15, 78, 292, '#8a3a18', '#c96a2a') + maneRow(44, 92, 14, 84, 288, '#c8641f', '#f0a04a') + maneRow(34, 72, 12, 92, 282, '#efa93c', '#fbe09a'))]));
  const skull = 'M-26,-42 C-34,-74 -24,-104 4,-110 C24,-114 38,-106 44,-94 C54,-90 64,-82 72,-72 C78,-64 76,-54 68,-50 L42,-48 C36,-36 22,-28 6,-28 C-10,-28 -22,-32 -26,-42 Z';
  const muzz = 'M44,-86 C56,-84 68,-76 73,-68 C76,-60 74,-54 68,-51 C58,-48 46,-49 38,-54 C32,-64 34,-80 44,-86 Z';
  kids.push(A(piece('M34,-50 C46,-46 58,-46 67,-50 C66,-38 56,-30 44,-32 C36,-34 32,-42 34,-50 Z', '#6a1714', { cw: 3, sh: false, extra: '<path d="M44,-36 C50,-32 58,-34 62,-40 C56,-42 48,-42 44,-36 Z" fill="#c4574a"/>' })));
  kids.push(J(p + 'jaw', 14, -44, 0, [A(piece('M14,-44 C24,-34 42,-28 60,-34 C68,-32 64,-20 50,-15 C34,-10 14,-14 6,-28 Z', lt, { cw: 4, extra: '<path d="M54,-32 L57,-42 L61,-33 Z" fill="#fff8e8" stroke="#3a2410" stroke-width="1.2"/>' + '<path d="M22,-22 C32,-16 44,-16 54,-20" fill="none" stroke="#b9873c" stroke-width="1.8"/>' })) ]));
  kids.push(A(piece(skull, f, { extra: piece(muzz, lt, { card: false, sh: false, ew: 1.8 }) +
    '<path d="M62,-80 C70,-80 77,-73 75,-66 C69,-63 62,-67 59,-74 Z" fill="#5a2018" stroke="#2a120c" stroke-width="1.6"/><circle cx="50" cy="-62" r="1.8" fill="#8a5a24"/><circle cx="56" cy="-59" r="1.8" fill="#8a5a24"/><circle cx="49" cy="-55" r="1.8" fill="#8a5a24"/>' +
    '<path d="M58,-51 L60,-41 L65,-51 Z" fill="#fff8e8" stroke="#3a2410" stroke-width="1.2"/>' +
    '<path d="M18,-82 C24,-90 36,-90 42,-81 C36,-75 24,-75 18,-82 Z" fill="#fff0c0" stroke="#2a120c" stroke-width="2.2"/><circle cx="32" cy="-82" r="5" fill="#d2721c"/><circle cx="33" cy="-82" r="2.4" fill="#120c08"/><path d="M12,-94 C22,-100 36,-98 46,-88" fill="none" stroke="#5a2410" stroke-width="4.6" stroke-linecap="round"/>' +
    '<path d="M44,-94 C50,-88 54,-84 60,-80" fill="none" stroke="#a8642a" stroke-width="2"/><path d="M30,-108 C28,-100 31,-97 34,-97 C37,-97 41,-100 41,-106" fill="none" stroke="#f1e6cb" stroke-width="2.8" stroke-linecap="round"/><path d="M36,-108 L35,-99" stroke="#c0261e" stroke-width="3" stroke-linecap="round"/>' })));
  kids.push(A(piece('M-12,-92 C-30,-104 -36,-88 -28,-74 C-20,-66 -8,-70 -4,-80 Z', '#c8762c', { cw: 4, extra: '<path d="M-14,-88 C-24,-92 -26,-84 -22,-78" fill="none" stroke="#7a3a18" stroke-width="3"/>' }) + '<g transform="translate(-4,-14)">' + kundal(true) + '</g>'));
  kids.push(...headwear(p, o, '#8a3a18')); kids.push(K(p + 'face', 24, -70, 90));
  return kids;
}
function hornsArt(o) { // Mahishasur: two tall ringed horns, a gold brow band with a skull-free red jewel, wild hair
  const horn = (dx, k) => `<g transform="translate(${dx},-104) scale(${k},1)">` + piece('M-12,4 C-44,-10 -76,-50 -70,-104 C-68,-126 -56,-142 -40,-152 C-48,-122 -42,-92 -20,-66 C-6,-50 10,-34 14,-8 Z', '#5e5148', { cw: 5, extra: '<path d="M-66,-88 C-58,-84 -50,-84 -44,-88 M-64,-68 C-54,-62 -44,-62 -36,-68 M-54,-46 C-44,-42 -32,-44 -24,-52 M-38,-26 C-30,-26 -18,-30 -10,-38" fill="none" stroke="#2a211c" stroke-width="2.8"/>' }) + piece('M-68,-118 C-64,-134 -54,-146 -40,-152 C-46,-138 -48,-126 -48,-114 C-54,-112 -62,-114 -68,-118 Z', GOLD, { cw: 3, ew: 1.4, sh: false }) + '</g>';
  return horn(-14, 1) + horn(30, -1) + wildHair(o.hair || '#16110d') + piece('M-32,-92 C-8,-102 24,-102 48,-92 L48,-108 C24,-118 -8,-118 -32,-108 Z', GOLD, { cw: 4, extra: '<circle cx="24" cy="-107" r="6" fill="#9c2a22" stroke="#3b2608" stroke-width="1.4"/><circle cx="4" cy="-107" r="3.4" fill="#2c6a5a"/><circle cx="40" cy="-103" r="3.4" fill="#2c6a5a"/>' });
}
const _m4headTree = headTree;
headTree = function (p, o) { if (o.face === 'lion') return narasimhaHead(p, o); return _m4headTree(p, o); };
const _m4headwear = headwear;
headwear = function (p, o, hairC) { if (o.headwear === 'horns') return [A(hornsArt(o))]; return _m4headwear(p, o, hairC); };

// ---------- armour, sari jewels ----------
function kavachArt(o) { // a shaped breastplate: 'steel' (Arjun, silver scales, a lotus) or 'sun' (Karna, born with golden armour)
  const sun = o.kavach === 'sun', d = 'M-37,-148 C-26,-160 -14,-164 -4,-158 C4,-150 16,-150 22,-158 C32,-162 42,-156 46,-142 C51,-104 47,-60 41,-22 C18,-12 -16,-12 -39,-22 C-46,-66 -46,-112 -37,-148 Z';
  let sc = ''; if (!sun) for (let j = 0; j < 7; j++) for (let i = -5; i < 6; i++) sc += `<path d="M${i * 13 + (j % 2) * 6.5 - 6},${-92 + j * 11} a6.5,7.5 0 0 0 13,0" fill="none" stroke="#4a5a70" stroke-width="1.8"/>`;
  return piece(d, sun ? 'url(#goldV)' : 'url(#steel)', { cw: 5, trim: sun ? '#8a2f1c' : 'url(#goldV)', tw: sun ? 5 : 8, extra: (sun ? '<path d="M4,-150 C2,-110 4,-60 2,-18 M-34,-70 C-14,-60 22,-60 44,-72 M-34,-46 C-14,-36 22,-36 43,-47" fill="none" stroke="#8a5f1f" stroke-width="2.4"/>' : `<clipPath id="kv"><path d="M-44,-96 H50 V-20 H-44 Z"/></clipPath><g clip-path="url(#kv)">${sc}</g><path d="M-42,-96 C-16,-88 22,-88 48,-98" fill="none" stroke="url(#goldV)" stroke-width="6"/>`) }) +
    (sun ? `<path d="${star(6, -104, 30, 19, 16)}" fill="#c8401f" stroke="#5a1c10" stroke-width="1.6"/>` + piece(ell(6, -104, 17, 17), 'url(#wSun)', { cw: 3, ew: 1.6, sh: false, extra: '<circle cx="0" cy="-107" r="1.8" fill="#7a2a12"/><circle cx="12" cy="-107" r="1.8" fill="#7a2a12"/><path d="M0,-99 C4,-95 9,-95 12,-99" fill="none" stroke="#7a2a12" stroke-width="1.8"/>' })
      : lotusTile(6, -122, 17, '#1f4f8c') + `<circle cx="6" cy="-122" r="5" fill="url(#sGem)" stroke="#fff0c4" stroke-width="1.4"/>`) +
    piece('M-32,-166 C-10,-144 22,-144 44,-162 L46,-148 C22,-128 -10,-128 -34,-150 Z', GOLD, { cw: 4, extra: [-16, 6, 28].map((x, i) => gem(x, i === 1 ? -141 : -147, 4, i % 2)).join('') });
}
const BLOUSE = { durga_red: '#1f6b57', lakshmi_red: '#c98a2c', parvati_green: '#a8321f', sari: '#c98a2c', mohini_rose: '#2f6a64', urmila_teal: '#a8481f' };
function sariTorso(o) {
  const fab = fabric(o.pattern || 'buti', o.color || 'sari'), bl = BLOUSE[o.color] || '#c98a2c', torso = 'M-32,8 C-40,-40 -44,-104 -38,-142 C-34,-162 -18,-172 2,-172 C22,-171 36,-160 40,-136 C44,-110 38,-60 32,8 Z';
  return piece(torso, bl, { trim: 'url(#goldV)', tw: 4, dots: '#ffe2a0', extra: '<path d="M-34,-60 C-12,-50 14,-50 38,-60 M-35,-34 C-12,-24 14,-24 36,-34" fill="none" stroke="#00000030" stroke-width="2"/>' }) +
    piece('M-38,-158 C-22,-174 2,-172 14,-162 C30,-122 40,-62 41,-2 L2,8 C-2,-46 -10,-98 -30,-134 C-35,-142 -38,-150 -38,-158 Z', fab, { trim: 'url(#goldV)', tw: 8, dots: '#fff0c4', extra: '<path d="M-20,-162 C0,-120 14,-60 16,2 M-4,-166 C16,-122 27,-62 29,0" fill="none" stroke="#00000038" stroke-width="2"/>' }) +
    piece('M-28,-162 C-8,-140 20,-140 38,-156 L40,-146 C20,-126 -8,-126 -30,-151 Z', GOLD, { cw: 4, extra: gem(6, -136, 4) });
}
const _m4torsoArt = torsoArt;
torsoArt = function (o) {
  let s = o.sari && o.jewel && o.rich ? sariTorso(o) : _m4torsoArt(o); if (o.kavach) return s + kavachArt(o);
  if (o.sari && o.jewel && o.rich) { // a long gold necklace, pearls, a waist belt
    s += pearls(quad([-22, -146], [8, -84], [34, -144], 15), 3) + '<path d="M-24,-146 Q8,-58 36,-144" fill="none" stroke="#5a3a10" stroke-width="5"/><path d="M-24,-146 Q8,-58 36,-144" fill="none" stroke="#f3cd7a" stroke-width="2.8"/>' + piece('M8,-108 C16,-106 20,-98 16,-92 L8,-82 L0,-92 C-4,-98 0,-106 8,-108 Z', GOLD, { cw: 3, ew: 1.4, extra: gem(8, -96, 4.6) });
    if (o.rich.garland) s += flowers(quad([-30, -150], [4, 52], [38, -148], 26), 6, GARL[o.rich.garland]);
  } return s;
};
const _m4lowerArt = lowerArt;
lowerArt = function (o) {
  const s = _m4lowerArt(o); if (!o.sari || !o.rich || !o.jewel) return s; // a wide jewelled hem and a belt with hanging pearls
  const hem = k => `M${-90 + k * .22},${218 - k} C-38,${229 - k} 40,${229 - k} ${97 - k * .2},${218 - k}`; let sw = ''; for (const [a, b] of [[-32, -10], [-10, 12], [12, 36]]) sw += pearls(quad([a, 8], [(a + b) / 2, 34], [b, 8], 7), 2.5);
  return s + `<path d="${hem(24)}" fill="none" stroke="${C.gold}" stroke-width="3"/><path d="${hem(14)}" fill="none" stroke="#ffe9b0" stroke-width="5" stroke-dasharray="0.1 11" stroke-linecap="round"/>` + sw + piece('M-37,-10 C-12,-2 16,-2 41,-10 L42,8 C16,16 -12,16 -38,8 Z', GOLD, { cw: 4, extra: [-22, 2, 26].map((x, i) => gem(x, 2, 3.8, i % 2)).join('') });
};

// ---------- shoulder guards, eight arms, halos ----------
function sunHalo() { // Karna: long and short rays of the Sun behind the head
  const x = 14, y = -72; let s = ''; for (let i = 0; i < 24; i++) s += `<path transform="translate(${x},${y}) rotate(${i * 15})" d="M-9,-90 L0,${i % 2 ? -150 : -124} L9,-90 Z" fill="${i % 2 ? '#ffcf6a' : '#f2873a'}" stroke="#7a3412" stroke-width="1.4"/>`;
  return s + piece(ell(x, y, 96, 96), 'url(#sHalo)', { card: '#fbe3ac', cw: 5, to: .6, extra: `<circle cx="${x}" cy="${y}" r="84" fill="none" stroke="#a8481f" stroke-width="3"/>` });
}
const _m4armTree = armTree;
armTree = function (p, side, o, skin) {
  const n = _m4armTree(p, side, o, skin); if (!o.kavach) return n; const ua = findJ(n, p + side + 'ua'), sun = o.kavach === 'sun'; if (!ua) return n;
  ua.kids.splice(1, 0, A(piece('M-21,-4 C-22,-26 22,-26 21,-4 L20,16 C10,26 -10,26 -20,16 Z', sun ? 'url(#goldV)' : 'url(#steel)', { cw: 4, trim: sun ? '#8a2f1c' : 'url(#goldV)', tw: 5, extra: '<path d="M-19,4 C-8,12 8,12 19,4" fill="none" stroke="#5a4a2a" stroke-width="2"/>' })));
  return n;
};
const ARMS8 = [[-143, -6, 0], [-92, -6, 3], [-46, -34, 6], [146, 8, -26], [112, 8, -8], [68, 6, -24]]; // forward: chakra, trishul, lotus · behind: sword, conch, bow · [arm, forearm, lean of the item]; her own front hand blesses
const _m4build = buildPerson;
buildPerson = function (p, o) {
  const b = _m4build(p, o), skin = skinColor(o.skin); if (o.pose === 'darshan') return b;
  if (Array.isArray(o.manyArms)) b.back.push(J(p + 'torso', 0, 0, 0, o.manyArms.map((h, i) => J(p + 'ma' + i, -2, -140, 0, [T(-2, -140, [armTree(p + 'm' + i + '.', 'f', { ...o, held: h, heldBack: null, manyArms: null }, shade(skin, -.1))], .97, .97)]))));
  if (o.kavach && o.quiverBack) b.main.unshift(J(p + 'torso', 0, 0, 0, [A(`<g transform="translate(-30,6) rotate(-24 -20 -80)">${quiverArt()}</g>`)]));
  if (o.sari && o.rich && o.rich.halo && o.halo !== false) b.back.unshift(J(p + 'torso', 0, 0, 0, [T(8, -168, [A(haloArt())], 1.16)]));
  if (o.rich && o.rich.sun && o.halo !== false) b.back.unshift(J(p + 'torso', 0, 0, 0, [T(8, -168, [A(sunHalo())], 1.16)]));
  return b;
};
const _m4rest = personRest;
personRest = function (p, o, mode = 'stand') {
  const P = _m4rest(p, o, mode), set = (k, v) => { P[p + k] = v; };
  if (Array.isArray(o.manyArms)) o.manyArms.forEach((h, i) => { const [a, f, l] = ARMS8[i] || ARMS8[0]; set('ma' + i, a); set('m' + i + '.fua', 0); set('m' + i + '.ffa', f); set('m' + i + '.held', (h === 'sword' ? 180 : 0) + l - (a + f)); });
  if (Array.isArray(o.manyArms)) { set('fua', -34); set('ffa', -112); set('bua', 26); set('bfa', -34); }
  if (o.sari && mode !== 'stand') { set('fth', -30); set('fsh', 34); set('bth', -18); set('bsh', 26); set('skirt', .86); } // seated sideways: the sari falls over the lion's side
  if (o.face === 'lion' && mode === 'stand') { set('fua', -34); set('ffa', -78); set('bua', 22); set('bfa', -44); set('va0', -122); set('v0.ffa', -8); set('v0.held', 130); }
  return P;
};
(window.PS_HOOKS = window.PS_HOOKS || { idle: [] }).idle.push((a, P, tau, add) => {
  const o = a.po, rp = 'r.'; if (!o) return;
  if (Array.isArray(o.manyArms)) o.manyArms.forEach((h, i) => { add(rp + 'ma' + i, 2.6 * Math.sin(2 * Math.PI * tau / (3.1 + i * .3) + i * 1.3 + a.phase)); if (h === 'chakra') P[rp + 'm' + i + '.chakra'] = (tau * 120) % 360; });
  if (o.face === 'lion') add(rp + 'mane', 1.6 * Math.sin(2 * Math.PI * tau / 2.7 + a.phase));
});

// ---------- Durga's lion ----------
function buildSher(p, o = {}) { // a golden lion in festival trappings; he carries Durga Maa (rides: "sher")
  const c = '#dba04c', cd = shade(c, -.22), lt = '#f4d596';
  const body = 'M176,-24 C188,-72 160,-108 112,-112 C44,-120 -52,-112 -120,-104 C-178,-98 -204,-56 -196,-10 C-186,30 -152,42 -114,38 C-30,48 70,46 140,34 C164,26 172,6 176,-24 Z';
  const loc = (R0, R1, n, a0, a1, f, l) => maneRow(R0, R1, n, a0, a1, f, l, 0, 0);
  const face = 'M-40,-44 C-26,-74 22,-80 52,-60 C66,-54 84,-42 92,-26 C98,-14 94,2 82,8 L50,10 C40,28 14,36 -10,30 C-36,22 -48,-10 -40,-44 Z';
  const headG = J(p + 'head', 160, -96, 0, [T(160, -96, [
    J(p + 'mane', 0, 0, 0, [T(4, -10, [A(loc(66, 142, 24, 0, 345, '#8a3a18', '#c96a2a') + loc(56, 118, 22, 8, 350, '#c8641f', '#f0a04a') + loc(44, 92, 20, 20, 338, '#efa93c', '#fbe09a'))])]),
    J(p + 'jaw', 16, 8, 0, [A(piece('M14,8 C30,18 56,22 80,12 C88,18 80,34 62,38 C40,42 16,34 8,20 Z', lt, { cw: 4, sh: false, extra: '<path d="M70,14 L74,3 L79,13 Z" fill="#fff8e8" stroke="#3a2410" stroke-width="1.2"/>' }))]),
    A(piece('M-34,-58 C-52,-76 -34,-92 -16,-74 Z', c, { cw: 4, extra: '<path d="M-34,-64 C-38,-74 -28,-78 -22,-70" fill="none" stroke="#7a3a18" stroke-width="4"/>' }) + piece(face, c, { extra: piece('M50,-44 C68,-42 86,-32 92,-20 C96,-8 92,2 82,7 C66,11 50,8 42,0 C36,-16 38,-36 50,-44 Z', lt, { card: false, sh: false, ew: 1.8 }) +
      '<path d="M76,-40 C88,-40 97,-30 94,-20 C86,-16 76,-22 72,-32 Z" fill="#5a2018" stroke="#2a120c" stroke-width="1.8"/><path d="M78,7 L81,17 L86,6 Z" fill="#fff8e8" stroke="#3a2410" stroke-width="1.2"/><circle cx="60" cy="-14" r="2.2" fill="#8a5a24"/><circle cx="68" cy="-10" r="2.2" fill="#8a5a24"/><circle cx="60" cy="-5" r="2.2" fill="#8a5a24"/>' +
      '<path d="M16,-36 C24,-47 40,-47 48,-35 C40,-27 24,-27 16,-36 Z" fill="#fff0c0" stroke="#2a120c" stroke-width="2.4"/><circle cx="34" cy="-36" r="6" fill="#c2641a"/><circle cx="35" cy="-36" r="3" fill="#120c08"/><path d="M8,-50 C22,-58 42,-56 54,-44" fill="none" stroke="#5a2410" stroke-width="5" stroke-linecap="round"/>' }) +
      piece('M-22,-66 C-4,-84 30,-86 52,-68 L46,-56 C28,-70 0,-68 -14,-54 Z', GOLD, { cw: 3.4, ew: 1.6, extra: gem(20, -72, 6) + gem(-4, -67, 3.6, 1) + gem(41, -66, 3.6, 1) })),
    K(p + 'face', 34, -20, 100)], 1.04)]);
  const jh = 'M-104,-110 C-40,-122 30,-124 84,-118 C92,-70 92,-26 86,20 C30,34 -50,34 -106,20 C-114,-26 -114,-70 -104,-110 Z';
  let fr = ''; for (let x = -98; x <= 82; x += 15) fr += `<path d="M${x},${r1(24 + 9 * Math.sin(Math.PI * (x + 106) / 192))} l-4,18 h8 Z" fill="url(#goldV)" stroke="#3b2608" stroke-width="1"/>`;
  const cloth = fr + piece(jh, fabric('buti', 'durga_red'), { cw: 5, trim: '#1f5a52', tw: 26, extra: '<path d="M-86,-92 C-36,-102 24,-104 68,-99 C75,-60 75,-26 70,4 C24,15 -40,15 -88,4 C-95,-26 -94,-60 -86,-92 Z" fill="none" stroke="url(#goldV)" stroke-width="5"/>' + pearls(quad([-96, 10], [-10, 26], [78, 10], 17), 3.4) }) + `<path d="${jh}" fill="none" stroke="url(#goldV)" stroke-width="5"/>` + lotusTile(-10, -36, 30, '#e0a848') + gem(-10, -36, 9);
  const neck = flowers(quad([112, -122], [204, 6], [120, 44], 14), 10, GARL.marigold);
  const tail = J(p + 'tail', -190, -58, 0, [T(-190, -58, [A(piece('M0,-6 C-36,-14 -74,-4 -98,26 L-90,36 C-68,14 -36,6 2,8 Z', c, { cw: 4 })), J(p + 'tail2', -94, 31, 0, [T(-94, 31, [A(piece('M-5,-5 C-18,20 -20,44 -14,68 L-4,68 C-6,44 0,22 8,0 Z', c, { cw: 4 }) + piece('M-20,62 C-32,84 -18,106 -8,108 C4,98 8,80 0,62 Z', '#a8481c', { cw: 4, extra: '<path d="M-12,70 C-16,82 -12,94 -8,100" stroke="#f0a04a" stroke-width="2" fill="none"/>' }))])])]), A(pin(-190, -58, 8))]);
  const leg = (id, col, hind) => T(0, 0, [lionLeg(p, id, col, hind)], 1.24, 1.24);
  const main = [tail, A(piece(body, c, { extra: `<path d="M-170,-10 C-70,14 80,14 160,-8" stroke="${cd}" stroke-width="3" fill="none" opacity=".6"/><path d="M-120,30 C-30,40 60,38 130,28" stroke="${lt}" stroke-width="6" fill="none" opacity=".5"/>` })), T(122, 14, [leg('fn', c, false)]), T(-142, 6, [leg('hn', c, true)]), A(cloth + neck), headG];
  const back = [T(96, 12, [leg('ff', cd, false)]), T(-166, 4, [leg('hf', cd, true)])];
  return { back, main, foot: 14 + 164, seat: [-44, -108, .92], pivot: [-142, 178], height: 330 };
}
ANIMALS.sher = { build: buildSher, rest: lionRest, scale: 1.02, kin: 'lion', respect: true, sit: true, label: "Durga's lion" };
ANIMALS.simha = ANIMALS.durga_lion = ANIMALS.sher;

// ---------- the war chariot: two white horses, a canopy, a banner, a charioteer. "rides": "rath" ----------
// mount_opts: driver "krishna" (default) | "charioteer" | "none", flag "hanuman" (default) | "sun", color = the side cloth, coat = the horses
const rathDriver = o => o.driver === 'none' || o.driver === false ? null : personOpts(o.driver === 'charioteer' ? 'warrior' : (isPerson(o.driver) ? o.driver : 'krishna'), { held: 'none', flute: false, halo: false, ...(o.driver && o.driver !== 'krishna' ? {} : { rich: true }) });
function chakraWheel(r) { let q = ''; for (let i = 0; i < 12; i++) q += `<g transform="rotate(${i * 30})">` + piece(`M-6,${-r * .2} L-4.5,${-r * .82} L4.5,${-r * .82} L6,${-r * .2} Z`, '#a8612c', { cw: 2.4, ew: 1.6, sh: false, extra: `<circle cx="0" cy="${r1(-r * .52)}" r="4" fill="url(#goldV)" stroke="#3b2608" stroke-width="1"/>` }) + '</g>';
  const ring = `M${-r},0 a${r},${r} 0 1 0 ${2 * r},0 a${r},${r} 0 1 0 ${-2 * r},0 Z M${-r * .8},0 a${r * .8},${r * .8} 0 1 1 ${1.6 * r},0 a${r * .8},${r * .8} 0 1 1 ${-1.6 * r},0 Z`; let st = ''; for (let i = 0; i < 24; i++) st += `<circle cx="${r1(r * .9 * Math.cos(i * Math.PI / 12))}" cy="${r1(r * .9 * Math.sin(i * Math.PI / 12))}" r="3.4" fill="#8a2f1c"/>`;
  return q + piece(ring, 'url(#goldV)', { cw: 4 }) + st + piece(ell(0, 0, r * .22, r * .22), GOLD, { cw: 4, extra: `<circle r="${r1(r * .11)}" fill="#8a2f1c" stroke="#ffe3a0" stroke-width="2"/>` }); }
function buildRath(p, o = {}) {
  const col = o.color || (o.flag === 'sun' ? 'surya_red' : 'arjun_blue'), coat = o.coat || 'white', drv = rathDriver(o), F = 62, R = 92, wx = -150, wy = HORSE_FOOT - R, sun = o.flag === 'sun';
  const team = (id, hp) => { const h = buildHorse(hp, { coat, color: col === 'arjun_blue' ? 'oxblood' : col, pattern: 'buti' }); return [...h.back, ...h.main]; };
  const pole = piece('M-60,96 L330,40 L332,54 L-60,114 Z', 'url(#goldV)', { cw: 4 });
  // canopy: two posts, a dome with a fringe, a pot on top
  const post = x => `<path d="M${x},60 V-330" stroke="#3a1c18" stroke-width="13"/><path d="M${x},60 V-330" stroke="#e0a848" stroke-width="7"/>`;
  let fr = ''; for (let x = -300; x <= -44; x += 32) fr += `<path d="M${x},-326 a16,20 0 0 0 32,0 Z" fill="#8a2f1c" stroke="#ffe3a0" stroke-width="2"/><circle cx="${x + 16}" cy="-300" r="4" fill="url(#goldV)"/>`;
  const dome = 'M-312,-326 C-306,-392 -232,-436 -166,-446 C-100,-436 -20,-392 -14,-326 Z';
  const canopy = A(post(-272) + post(-54)) ;
  const top = J(p + 'para', -163, -330, 0, [A(fr + piece(dome, fabric('buti', col), { cw: 5, trim: 'url(#goldV)', tw: 8, extra: '<path d="M-166,-444 C-206,-410 -226,-370 -230,-328 M-166,-444 C-126,-410 -106,-370 -100,-328" fill="none" stroke="#f3cd7a" stroke-width="3"/>' }) + piece(RR(-318, -334, -8, -316), 'url(#goldV)', { cw: 4, extra: pearls(quad([-310, -325], [-163, -325], [-16, -325], 26), 3) }) + kalash(-166, -444, .8))]);
  // banner: Hanuman on Arjun's flag, the Sun on Karna's
  const fx0 = -300, fy = -560, flagD = `M${fx0},${fy} C${fx0 - 50},${fy - 18} ${fx0 - 96},${fy + 16} ${fx0 - 172},${fy + 50} C${fx0 - 110},${fy + 66} ${fx0 - 60},${fy + 100} ${fx0},${fy + 112} Z`;
  const banner = [A(`<path d="M${fx0},60 V${fy - 14}" stroke="#3a1c18" stroke-width="12"/><path d="M${fx0},60 V${fy - 14}" stroke="#e0b878" stroke-width="6"/>` + kalash(fx0, fy - 10, .5)), J(p + 'flag', fx0, fy + 50, 0, [A(piece(flagD, sun ? '#b5361f' : '#e07a24', { card: '#ffe3a0', cw: 5, trim: 'url(#goldV)', tw: 5, extra: sun ? sunMark(fx0 - 52, fy + 54, 30) : '' })), ...(sun ? [] : [T(fx0 - 44, fy + 84, headTree(p + 'fh.', { ...personOpts('hanuman'), halo: false, rich: null }), -.36, .36)])])];
  const driver = drv ? (() => { const b = buildPerson(p + 'd.', drv), k = .74; return [T(-66, F - PERSON_FOOT * k, [...b.back, ...b.main], k)]; })() : [];
  const far = [J(p + 'wheel2', wx + 34, wy - 6, 0, [T(wx + 34, wy - 6, [A(chakraWheel(R * .94))])])];
  const rein = d => `<path d="${d}" fill="none" stroke="#3a1c18" stroke-width="6"/><path d="${d}" fill="none" stroke="#e0a848" stroke-width="3"/>`, reins = A(rein('M-2,-66 C120,-6 300,-30 466,-20')), reins2 = A(rein('M-2,-58 C110,22 280,20 420,2'));
  // the car: a curved front board, a carved side
  const side = `M-304,${F + 14} L-300,-20 C-296,-44 -262,-44 -258,-20 C-240,4 -150,6 -92,-14 C-60,-26 -44,-60 -22,-104 C-4,-118 14,-104 10,-84 C2,-30 4,30 -12,${F + 22} C-100,${F + 40} -220,${F + 38} -304,${F + 14} Z`;
  const car = piece(side, fabric('lozenge', col), { cw: 6, trim: 'url(#goldV)', tw: 12, dots: '#fff0c4', extra: lotusTile(-60, 28, 22, '#e0a848') + lotusTile(-246, 24, 20, '#e0a848') + '<path d="M-24,-88 C-40,-40 -60,-10 -96,4" fill="none" stroke="#f3cd7a" stroke-width="4"/>' }) + piece(RR(-314, F + 12, 6, F + 34), 'url(#goldV)', { cw: 5, extra: pearls(quad([-304, F + 23], [-150, F + 23], [-6, F + 23], 24), 3) }) + kalash(-1, -106, .42);
  const nearW = [J(p + 'wheel', wx, wy, 0, [T(wx, wy, [A(chakraWheel(R))])])];
  const back = [...banner, ...far, canopy, T(352, 14, team('b', p + 'b.'), .8, .8), A(pole)];
  const main = [...(drv ? [reins] : []), ...driver, A(car), ...nearW, T(300, HORSE_FOOT * (1 - .84), team('a', p), .84, .84), ...(drv ? [reins2] : []), top];
  const SX = -150; return { back: [T(SX, 0, back)], main: [T(SX, 0, main)], foot: HORSE_FOOT, seat: [-196 + SX, F - PERSON_FOOT * .84, .84], pivot: [-20 + SX, HORSE_FOOT], height: 640 };
}
function rathRest(p, o = {}) { const P = { ...horseRest(p), ...horseRest(p + 'b.') }, d = rathDriver(o); if (d) { Object.assign(P, personRest(p + 'd.', d, 'stand')); P[p + 'd.fua'] = -26; P[p + 'd.ffa'] = -52; P[p + 'd.bua'] = -20; P[p + 'd.bfa'] = -50; } return P; }
const HKEYS = ['neck', 'head', 'tail', 'fnu', 'fnl', 'fnh', 'ffu', 'ffl', 'ffh', 'hnu', 'hnl', 'hnh', 'hfu', 'hfl', 'hfh'];
ANIMALS.rath = { build: buildRath, rest: rathRest, scale: .92, kin: 'horse', respect: true, label: 'War chariot', after(P, ch, a, tau, sn) {
  for (const k of HKEYS) if (typeof P['m.' + k] === 'number') P['m.b.' + k] = P['m.' + k] * .9 + (k === 'neck' || k === 'head' ? 1.6 * sn(2.3, 1.7) : 0);
  const turn = (ch.x - a.x) * a.facing / (a.scale * 92) * 57.3; P['m.wheel'] = turn; P['m.wheel2'] = turn + 14; P['m.flag'] = 4 * sn(1.5) + 2 * sn(.9, 1); P['m.para'] = .7 * sn(2.6, .4); P['m.d.head'] = (P['m.d.head'] || 0) + 1.4 * sn(3.1, .5);
} };
ANIMALS.chariot = ANIMALS.ratha = ANIMALS.rath;

// ---------- Kurukshetra (9:16 and 16:9 from one drawing), Arjun's chariot, the pillar that opens ----------
Object.assign(SKIES, { kurukshetra: { top: '#3a1a3e', mid: '#b5482e', hor: '#ffc66a', bot: '#24100e', glow: '#ffd98a', ga: .6, gr: .6, gy: .46, stars: 0, haze: '#8a4030' }, asur_hall: { top: '#1c0f2a', mid: '#4a1c44', hor: '#a8482e', bot: '#120a14', glow: '#ff9a4a', ga: .45, gr: .5, gy: .5, stars: 0, haze: '#2e1430' } });
Object.assign(PROP_ALIAS, { kurukshetra_field: 'kurukshetra', dharmakshetra: 'kurukshetra', khamba: 'pillar', stambha: 'pillar', splitting_pillar: 'pillar', demon_hall: 'asur_hall', hiranya_hall: 'asur_hall' });
lg('kGround', [[0, '#b5683a'], [.5, '#7c3c26'], [1, '#3c1a18']]); lg('kDust', [[0, '#ffcf8a'], [1, '#c9683a']]); lg('kHill', [[0, '#8a3a3c'], [1, '#5c2434']]); lg('aWall', [[0, '#2a1436'], [.6, '#5a2244'], [1, '#7a3038']]);
const wideLip = (x0, x1) => A(fx(piece(RR(x0, 1000, x1, 1110), 'url(#sLip)', { card: '#e8b45c', cw: 5, extra: petals(x0, x1, 1003, 30, 15, '#8e3a34') })));
const flagOn = (x, y, h, k, c, art) => `<path d="M${x},${y} V${y - h}" stroke="#3a1c18" stroke-width="8"/><path d="M${x},${y} V${y - h}" stroke="#e0b878" stroke-width="4"/>` + piece(`M${x},${y - h} C${x + k * 34},${y - h - 14} ${x + k * 70},${y - h + 14} ${x + k * 118},${y - h + 4} L${x + k * 92},${y - h + 34} L${x + k * 118},${y - h + 66} C${x + k * 70},${y - h + 76} ${x + k * 34},${y - h + 48} ${x},${y - h + 62} Z`, c, { card: '#ffd9a0', cw: 4, trim: 'url(#goldV)', tw: 4 }) + (art ? art(x + k * 44, y - h + 32) : '');
// a war elephant far away, a rider's canopy on it (dir 1 = facing right)
const farEle = (x, y, s, dir, c, cloth) => `<g transform="translate(${x},${y}) scale(${s * dir},${s})">` + piece('M-96,0 L-94,-60 C-100,-118 -50,-134 10,-130 C40,-150 88,-142 96,-104 C102,-70 98,-30 104,6 C98,16 88,12 88,2 C86,-30 84,-46 74,-56 L70,0 L40,0 L36,-40 L-40,-40 L-44,0 L-74,0 Z', c, { card: '#ffc890', cw: 5 }) + piece('M-66,-124 C-30,-134 6,-134 26,-128 L30,-62 C0,-52 -40,-52 -70,-62 Z', cloth, { cw: 3, trim: 'url(#goldV)', tw: 5 }) + piece('M-54,-134 L16,-134 L10,-160 L-48,-160 Z', '#6a3a22', { cw: 3 }) + '<path d="M-46,-160 V-206 M8,-160 V-206" stroke="#e0b878" stroke-width="5"/>' + piece('M-62,-202 C-40,-236 2,-236 24,-202 Z', cloth, { cw: 3, trim: 'url(#goldV)', tw: 4 }) + '<path d="M66,-98 a5,5 0 1 0 .1,0" fill="#1a0c0c"/><path d="M84,-64 C104,-54 116,-58 124,-68" stroke="#fff0d0" stroke-width="7" fill="none" stroke-linecap="round"/></g>';
PROPS.kurukshetra = (o, S, P, rnd) => { // two armies of the Mahabharata face to face; opts: calm true = nobody moves (the Gita), arrows true = arrows in the sky
  const v = STAGE.fmt !== '16x9', w = v ? 1080 : 1920, cx = w / 2, F = v ? 1080 : 800, bot = v ? 1470 : 1100, sy = v ? 470 : 330, x0 = -160, x1 = w + 160, lip = v ? lipV(P) : null, K = v ? 1 : .8;
  const sun = bigSun(cx, sy, v ? 200 : 132, 44, 1.6);
  const back = cloudV(cx - w * .36, sy - 150 * K, 1.3 * K, '#8a3040', '#ffb880') + cloudV(cx + w * .37, sy - 190 * K, 1.4 * K, '#a83c3a', '#ffb880') + (v ? '' : cloudV(260, 420, 1, '#a04038', '#ffb880') + cloudV(1690, 400, 1.1, '#93343c', '#ffb880')) + hillsB(F - 250 * K, 90 * K, .0085, 1.2, 'url(#kHill)', '#ffb880', x0, x1);
  const blue = '#1f4f8c', red = '#a3271f', HAN = (x, y) => lotusTile(x, y, 17, '#ffe2a0'), SNK = (x, y) => sunMark(x, y, 17), half = w / 2;
  const flags = (dir, c, art) => Array.from({ length: v ? 3 : 5 }, (_, i) => flagOn(cx + dir * (half * .34 + i * half * (v ? .27 : .15)), F - 150 * K + (i % 2) * 22, (250 + (i % 2) * 60) * K, dir, i % 2 ? '#c9762c' : c, art)).join('');
  const eles = farEle(cx - half * .72, F - 104 * K, .92 * K, 1, '#6a4a4e', blue) + farEle(cx + half * .72, F - 104 * K, .92 * K, -1, '#5e4246', red) + (v ? '' : farEle(cx - half * .42, F - 112 * K, .74 * K, 1, '#5e4246', '#c9762c') + farEle(cx + half * .42, F - 112 * K, .74 * K, -1, '#6a4a4e', '#7a3a6a'));
  const man = (x, y, s, dir, c, turb) => `<g transform="translate(${r1(x)},${r1(y)}) scale(${r1(s * dir * 100) / 100},${s})"><path d="M38,40 L52,-206" stroke="#3a1c18" stroke-width="8"/><path d="M38,40 L52,-206" stroke="#e0b878" stroke-width="4"/><path d="M53,-248 l11,32 l-11,12 l-11,-12 Z" fill="#f3ead2" stroke="#3a1c18" stroke-width="2.4"/><path d="M-44,46 C-46,-48 -26,-64 0,-66 C26,-64 44,-48 44,46 Z" fill="${c}" stroke="#ffd9a0" stroke-width="3"/><path d="M-20,-104 H22 L30,-86 L20,-80 V-58 H-16 Z" fill="#a06a42"/><path d="M-34,-94 C-46,-134 -12,-152 2,-176 C14,-152 44,-134 36,-98 C14,-90 -12,-88 -34,-94 Z" fill="${turb}" stroke="#3a1c18" stroke-width="2.6"/><circle cx="6" cy="-10" r="40" fill="${turb}" stroke="#f3cd7a" stroke-width="5"/><circle cx="6" cy="-10" r="24" fill="${c}" stroke="#f3cd7a" stroke-width="3"/><circle cx="6" cy="-10" r="8" fill="url(#goldV)"/></g>`;
  const row = (dir, y, s, n, step, gap, c, t) => Array.from({ length: n }, (_, i) => man(cx + dir * (gap + i * step), y + 8 * Math.sin(i * 2.1), s, -dir, c, t)).join('');
  const n1 = v ? 5 : 9, n2 = v ? 4 : 8, L1 = row(-1, F - 62 * K, .72 * K, n1 + 1, 96 * K, 190 * K, blue, '#e8b84a'), R1 = row(1, F - 62 * K, .72 * K, n1 + 1, 96 * K, 190 * K, red, '#4a4650'), L2 = row(-1, F + 22 * K, .98 * K, n2 + 1, 126 * K, 270 * K, '#2a63a8', '#f0c75e'), R2 = row(1, F + 22 * K, .98 * K, n2 + 1, 126 * K, 270 * K, '#b8342a', '#5a5460');
  let tx = ''; for (let i = 0; i < (v ? 90 : 150); i++) tx += `<path d="M${r1(x0 + 40 + rnd() * (x1 - x0 - 80))},${r1(F + 50 + rnd() * (bot - F - 70))} h${r1(14 + rnd() * 42)}" stroke="#ffcf8a" stroke-width="2.4" opacity="${r1(.1 + rnd() * .22)}"/>`;
  const ground = piece(`M${x0},${F + 20} C${w * .25},${F - 6} ${w * .75},${F - 6} ${x1},${F + 20} L${x1},${bot} L${x0},${bot} Z`, 'url(#kGround)', { card: '#ffb880', cw: 7, extra: tx });
  const wheel = (x, y, r, a) => { let q = ''; for (let i = 0; i < 8; i++) q += `<path d="M0,0 L${r1(r * .84 * Math.cos(i * Math.PI / 4))},${r1(r * .84 * Math.sin(i * Math.PI / 4))}" stroke="#3a1c14" stroke-width="${r * .15}"/><path d="M0,0 L${r1(r * .84 * Math.cos(i * Math.PI / 4))},${r1(r * .84 * Math.sin(i * Math.PI / 4))}" stroke="#c9843a" stroke-width="${r * .09}"/>`; return `<g transform="translate(${x},${y}) scale(1,.62) rotate(${a})">` + piece(ell(0, 0, r, r) + ' ' + ell(0, 0, r * .8, r * .8), 'url(#goldV)', { cw: 4, extra: '' }).replace(/<path /g, '<path fill-rule="evenodd" ') + q + piece(ell(0, 0, r * .2, r * .2), GOLD, { cw: 3 }) + '</g>'; };
  const lost = (o.wheel === false ? '' : wheel(v ? 940 : 1640, bot - (v ? 118 : 160), v ? 74 : 62, 14)) + [[v ? 90 : 230, bot - (v ? 100 : 150), 1], [v ? 170 : 330, bot - (v ? 60 : 118), .8]].map(([x, y, k]) => `<g transform="translate(${x},${y}) rotate(-24) scale(${k})"><path d="M0,60 V-70" stroke="#2a0f10" stroke-width="9"/><path d="M0,60 V-70" stroke="#ffdf9a" stroke-width="4.4"/><path d="M0,-74 l-12,-20 l12,8 l12,-8 Z M0,-54 l-12,-20 l12,8 l12,-8 Z" fill="#e0453a" stroke="#2a0f10" stroke-width="2"/></g>`).join('');
  const R = mulberry(29), AR = Array.from({ length: 26 }, (_, i) => ({ d: i % 2 ? 1 : -1, t0: .2 + i * .17 + R() * .1, dur: 1.4 + R() * .5, y0: F - 220 * K + R() * 70, h: (330 + R() * 220) * K, x: -130 - R() * 120, w: w * (1.0 + R() * .3), s: (.7 + R() * .4) * K }));
  const arrows = Lv((ctx, pose) => { if (!o.arrows) return; const t = pose._t || 0; for (const q of AR) { const u = (t - q.t0) / q.dur; if (u < 0 || u > 1) continue; ctx.save(); if (q.d < 0) { ctx.translate(w, 0); ctx.scale(-1, 1); } ctx.translate(q.x + q.w * u, q.y0 - q.h * 4 * u * (1 - u)); ctx.rotate(Math.atan2(-q.h * 4 * (1 - 2 * u), q.w)); ctx.scale(q.s, q.s); ctx.lineCap = 'round'; ctx.strokeStyle = '#2a0f10'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(-62, 0); ctx.lineTo(48, 0); ctx.stroke(); ctx.strokeStyle = '#ffdf9a'; ctx.lineWidth = 4; ctx.stroke(); ctx.fillStyle = '#fff6dc'; ctx.beginPath(); ctx.moveTo(74, 0); ctx.lineTo(44, -11); ctx.lineTo(50, 0); ctx.lineTo(44, 11); ctx.closePath(); ctx.fill(); ctx.fillStyle = q.d > 0 ? '#4a86d9' : '#e0453a'; ctx.beginPath(); ctx.moveTo(-66, 0); ctx.lineTo(-80, -12); ctx.lineTo(-50, -11); ctx.lineTo(-38, 0); ctx.lineTo(-50, 11); ctx.lineTo(-80, 12); ctx.closePath(); ctx.fill(); ctx.restore(); } });
  const mv = o.calm ? 0 : 1, tf = (v ? [[26, 1.5], [1050, 1.6]] : [[40, 1.4], [150, 1], [1780, 1.1], [1890, 1.5]]).map(([x, s]) => tuft(x, v ? 1424 : 1004, s, '#5a3020')).join('');
  return { layer: 0, static: true, ground: true, nodes: [A(fx(sun)), A(fx(back)), A(fx(flags(-1, blue, HAN) + flags(1, red, SNK) + eles))], extra: [
    { layer: 1, ground: true, fore: true, nodes: [liveGlow(cx, sy, v ? 480 : 380, '#ffb75a', .32, P, P + 'G'), J(P + 'a1', 0, 0, 0, [A(L1)]), J(P + 'b1', 0, 0, 0, [A(R1)]), arrows, J(P + 'a2', 0, 0, 0, [A(L2)]), J(P + 'b2', 0, 0, 0, [A(R2)]), A(fx(ground)), A(fx(lost))],
      anim: (t, p) => { p[P + 'G'] = 1 + .04 * Math.sin(t * 1.4); const st = (k, h, f) => -h * (.5 - .5 * Math.cos(t * k + f)) * (mv || .25); p[P + 'a1'] = { a: 0, x: mv * 7 * t, y: st(3.4, 7, 0) }; p[P + 'b1'] = { a: 0, x: -mv * 7 * t, y: st(3.6, 7, 1) }; p[P + 'a2'] = { a: 0, x: mv * 9 * t, y: st(3.1, 8, 2) }; p[P + 'b2'] = { a: 0, x: -mv * 9 * t, y: st(3.3, 8, 3) }; } },
    { layer: 3, nodes: [petalFall(9, 77, [0, 60, w, v ? 1380 : 980], ['#ffcf7a', '#f0912a', '#e8a86a']), A(fx(tf)), ...(v ? [] : [wideLip(-190, 2110)])] }, ...(v ? [{ layer: 'front', nodes: lip.nodes, anim: lip.anim }] : [])] };
};
STAND.kurukshetra = { y: .724, s: .96 }; STAND_W.kurukshetra = { y: .868, s: 1.02 };

// Hiranyakashipu's hall: dark plum walls, fire bowls, one great arch of red light (9:16 and 16:9)
lg('aCol', [[0, '#2a1238'], [.32, '#7a3a5c'], [.62, '#5a2648'], [1, '#22102c']], true); lg('aFloor', [[0, '#5e2a3a'], [.5, '#3a1a2c'], [1, '#1c0e1a']]);
PROPS.asur_hall = (o, S, P, rnd) => {
  const v = STAGE.fmt !== '16x9', w = v ? 1080 : 1920, cx = w / 2, F = v ? 1180 : 800, bot = v ? 1470 : 1100, x0 = -160, x1 = w + 160, top = v ? 190 : 80, lip = v ? lipV(P) : null, aw = v ? 262 : 230, ay = F - (v ? 470 : 330), ar = v ? 230 : 170;
  const wall = piece(RR(x0, -60, x1, F + 20), 'url(#aWall)', { card: '#c9763a', cw: 4, extra: `<rect x="${x0}" y="-60" width="${x1 - x0}" height="${F + 80}" fill="url(#sBrickP)" opacity=".8"/>` });
  const arch = piece(foil(cx, aw + 44, F, ay, ar + 40), 'url(#goldV)', { cw: 6, extra: `<path d="${foil(cx, aw + 24, F, ay, ar + 22)}" fill="#3a1424" stroke="#5a1c18" stroke-width="3"/>` }) + `<path d="${foil(cx, aw, F, ay, ar)}" fill="url(#sBay)" stroke="#ffcf7a" stroke-width="4"/>` + clipIn(foil(cx, aw, F, ay, ar), `<path d="${foil(cx, aw * .62, F, ay + ar * .5, ar * .6)}" fill="#ffb45a" opacity=".34"/><path d="${foil(cx, aw * .34, F, ay + ar * .9, ar * .4)}" fill="#ffe0a0" opacity=".5"/>`);
  const cols = (v ? [70, 1010] : [140, 560, 1360, 1780]).map(x => shaft(x, top + 96, F + 6, v ? 104 : 92, { fill: 'url(#aCol)' })).join('');
  const bays = (v ? [] : [350, 1570]).map(x => piece(foil(x, 120, F, F - 300, 110), 'url(#goldV)', { cw: 5, extra: `<path d="${foil(x, 104, F, F - 300, 98)}" fill="#1c0f2a" stroke="#5a1c18" stroke-width="3"/>` }) + sunMark(x, F - 250, 46)).join('');
  const frieze = moulding(x0, x1, top + 40, 40) + petals(x0, x1, top + 82, 40, 26, '#8a2f3c') + rowOf(x0 + 60, x1 - 60, v ? 120 : 128, x => `<path d="${foil(x, 34, top + 34, top - 14, 30, 5)}" fill="#2a1030" stroke="#c9843a" stroke-width="4"/>`);
  let tl = ''; for (let i = -9; i <= 9; i++) tl += `<path d="M${r1(cx + i * (v ? 74 : 110))},${F} L${r1(cx + i * (v ? 150 : 210))},${bot}" stroke="#c9763a" stroke-width="2" opacity=".28"/>`; for (const k of [.16, .4, .72]) tl += `<path d="M${x0},${r1(F + (bot - F) * k)} H${x1}" stroke="#c9763a" stroke-width="2" opacity=".28"/>`;
  const floor = piece(RR(x0, F, x1, bot), 'url(#aFloor)', { card: '#e0a058', cw: 6, extra: tl });
  const rug = piece(`M${cx - aw * .9},${F + 8} L${cx + aw * .9},${F + 8} L${cx + aw * 1.5},${bot - 10} L${cx - aw * 1.5},${bot - 10} Z`, fabric('lozenge', 'oxblood'), { cw: 4, trim: 'url(#goldV)', tw: 9 });
  const bx = v ? [214, 866] : [252, 700, 1220, 1668], bowl = bx.map(x => piece(`M${x - 9},${F + 30} L${x - 5},${F - 90} L${x + 5},${F - 90} L${x + 9},${F + 30} Z`, GOLD, { cw: 3 }) + piece(`M${x - 46},${F - 118} C${x - 40},${F - 78} ${x + 40},${F - 78} ${x + 46},${F - 118} Z`, GOLD, { cw: 4 }) + piece(`M${x - 34},${F + 40} C${x - 26},${F + 22} ${x + 26},${F + 22} ${x + 34},${F + 40} Z`, GOLD, { cw: 3 })).join('');
  return { layer: 0, static: true, ground: true, nodes: [A(fx(wall)), A(fx(bays + arch)), A(fx(floor)), ...(o.rug === false ? [] : [A(fx(rug))]), A(fx(cols + frieze)), A(fx(bowl))], extra: [
    { layer: 1, ground: true, fore: true, nodes: [liveGlow(cx, F - (v ? 330 : 240), v ? 480 : 420, '#ff8a3c', .3, P, P + 'G'), ...bx.flatMap((x, i) => [liveGlow(x, F - 150, 170, '#ffa04a', .34, P, P + 'g' + i), flame(x, F - 112, 1.05, P, 'f' + i)])], anim: (t, p) => { p[P + 'G'] = 1 + .05 * Math.sin(t * 2.1); bx.forEach((_, i) => { p[P + 'f' + i] = flick('', '', t + i * .8, i); p[P + 'g' + i] = 1 + .07 * Math.sin(t * 7.3 + i * 2); }); } },
    ...(v ? [{ layer: 'front', nodes: lip.nodes, anim: lip.anim }] : [{ layer: 3, nodes: [wideLip(-190, 2110)] }])] };
};
STAND.asur_hall = { y: .724, s: .96 }; STAND_W.asur_hall = { y: .868, s: 1.0 };

// A stone pillar that splits with light at time "at" (Narasimha steps out). Without "at" it stays whole
PROPS.pillar = (o, S, P, rnd) => {
  const v = STAGE.fmt !== '16x9', x = X(o, .5), yb = Y(o, v ? .69 : .80), s = SC(o) * (v ? 1 : .8), h = (v ? 830 : 760) * s, w = 104 * s, at = o.at == null ? 1e9 : +o.at, yt = yb - h, R = mulberry(17);
  const jag = []; for (let i = 0; i <= 14; i++) jag.push([x + (i % 2 ? 1 : -1) * (8 + 20 * R()) * s, yt + h * i / 14]);
  const half = k => { const d = `M${pt(x + k * w * 1.9, yt - 10)} ` + 'L' + jag.map((q, i) => pt(i === 0 ? x : q[0], i === 0 ? yt - 10 : i === 14 ? yb + 40 : q[1])).join(' L') + ` L${pt(x + k * w * 1.9, yb + 40)} Z`; return clipIn(d, fx(shaft(x, yt, yb, w * 1.35, { bands: 5 }) + [.3, .5, .7].map(f => lotusTile(x, yb - h * f, 24 * s, '#8a2f1c')).join(''))) + `<path d="M${jag.map((q, i) => pt(i === 0 ? x : q[0], q[1])).join(' L')}" fill="none" stroke="#5a2a14" stroke-width="2" opacity="0"/>`; };
  const crack = `M${jag.map((q, i) => pt(i === 0 ? x : q[0], q[1])).join(' L')}`, cp = new Path2D(crack), bits = Array.from({ length: 34 }, () => ({ x: x + (R() - .5) * w * 1.4, y: yt + R() * h, vx: (R() - .5) * 760 * s, vy: -(120 + R() * 420) * s, r: (6 + R() * 15) * s, f: R(), a: R() * 6, va: (R() - .5) * 9, c: ['#e6c795', '#b98f62', '#f6da92'][R() * 3 | 0] }));
  const light = Lv((ctx, pose) => { const t = pose._t || 0, u = clamp((t - at + .7) / .7, 0, 1), b = clamp((t - at) / .35, 0, 1); if (u <= 0) return; ctx.save(); const ga = ctx.globalAlpha; ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round';
    ctx.globalAlpha = ga * u * (1 - .55 * clamp((t - at - .6) / 1.4, 0, 1)); if (b < 1) for (const [lw, c] of [[34 * s, '#ff8a2c44'], [16 * s, '#ffc46a88'], [6 * s, '#fff6d0']]) { ctx.strokeStyle = c; ctx.lineWidth = lw * (.4 + .6 * u) * (1 + 2.4 * b); ctx.globalAlpha = ga * u * (1 - b); ctx.stroke(cp); }
    ctx.restore(); });
  const chips = Lv((ctx, pose) => { const t = (pose._t || 0) - at; if (t < 0 || t > 1.7) return; ctx.save(); const ga = ctx.globalAlpha; for (const q of bits) { const X1 = q.x + q.vx * t, Y1 = Math.min(yb + 14 + 70 * s * q.f, q.y + q.vy * t + 980 * s * t * t); ctx.save(); ctx.translate(X1, Y1); ctx.rotate(q.a + q.va * t); ctx.globalAlpha = ga * clamp((1.7 - t) / .5, 0, 1); ctx.fillStyle = q.c; ctx.strokeStyle = '#5a2a14'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-q.r, -q.r * .5); ctx.lineTo(q.r * .4, -q.r); ctx.lineTo(q.r, q.r * .3); ctx.lineTo(-q.r * .3, q.r * .8); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); } ctx.restore(); });
  const e = q => 1 - Math.pow(1 - clamp(q, 0, 1), 3), S1 = clamp((o.spread ?? 1.3), .4, 2);
  return { layer: o.layer ?? 1, ground: true, fore: true, nodes: [J(P + 'gl', x, yb - h * .5, 0, [liveGlow(x, yb - h * .5, 420 * s, '#ffb54a', .8, P, P + 'g')]), J(P + 'L', x - w, yb, 0, [A(half(-1))]), J(P + 'R', x + w, yb, 0, [A(half(1))]), light], extra: [{ layer: 3, nodes: [chips] }],
    anim: (t, p) => { const u = e((t - at) / .9), pre = clamp((t - at + .7) / .7, 0, 1) * (t < at ? 1 : 0), sh = pre * 2.4 * s * Math.sin(t * 70); p[P + 'L'] = { a: -5 * u, x: -118 * s * S1 * u + sh, y: 0 }; p[P + 'R'] = { a: 5 * u, x: 118 * s * S1 * u + sh, y: 0 }; const g = clamp((t - at + .7) / 1.1, 0, 1); p[P + 'g'] = .001 + g * (1 + .05 * Math.sin(t * 5)); p[P + 'gl'] = { a: 0, o: g }; } };
};
