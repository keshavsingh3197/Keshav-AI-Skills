// SHOW cast: the same puppets in festival dress (halo, layered jewels, block-print dhoti with a jewelled front panel,
// armlets, bare feet with anklets, a flowing scarf) and Yama's buffalo in full trappings. Loads after show.js.
'use strict';
const RICH = { ram: { halo: 1, garland: 'jasmine', scarf: 'saffron' }, hanuman: { halo: 1, garland: 'marigold', scarf: 'pitambar' }, yama: { scarf: 'pitambar', garland: 'red' }, vanara: { jewel: true, scarf: null } };
rg('sHalo', [[0, '#fff0b8'], [.55, '#f9c765'], [.86, '#ea8f3a'], [1, '#c9602a']], .5, .5, .5);
rg('sGem', [[0, '#ff9a86'], [.5, '#d0302c'], [1, '#7a1218']], .38, .32, .7);
rg('sGemG', [[0, '#a4f0d0'], [.5, '#1f8f74'], [1, '#0d4a40']], .38, .32, .7);
rg('sPearl', [[0, '#ffffff'], [.6, '#f0e2c4'], [1, '#b99d70']], .36, .32, .75);
const _spOpts = personOpts;
personOpts = function (type, opts = {}) { const o = _spOpts(type, opts), R = opts.rich === false ? null : RICH[o.type]; if (R) { o.rich = R; if (R.jewel) o.jewel = true; } return o; };
const gem = (x, y, r, g) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r)}" fill="url(#${g ? 'sGemG' : 'sGem'})" stroke="#fff0c4" stroke-width="${r1(r * .32)}"/><circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r * 1.2)}" fill="none" stroke="#3b2608" stroke-width="1"/>`;
const quad = (a, c, b, n) => Array.from({ length: n + 1 }, (_, i) => { const t = i / n, m = 1 - t; return [m * m * a[0] + 2 * m * t * c[0] + t * t * b[0], m * m * a[1] + 2 * m * t * c[1] + t * t * b[1]]; });
const pearls = (pts, r) => pts.map(([x, y]) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="url(#sPearl)" stroke="#6a4a22" stroke-width=".8"/>`).join('');
const flowers = (pts, r, cols) => pts.map(([x, y], i) => `<path d="${star(x, y, r, r * .74, 8, i * 17)}" fill="${cols[i % cols.length]}" stroke="#4a2410" stroke-width=".9"/><circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r * .34)}" fill="#fff0c0" opacity=".85"/>`).join('');
const GARL = { jasmine: ['#fff6e0', '#fff6e0', '#fbe6ea', '#5f8a44'], marigold: ['#f7a93c', '#f0862a', '#f7a93c', '#d8452e'], red: ['#c93a2a', '#e0692e', '#8e2630', '#f7a93c'] };

const _spTorso = torsoArt;
torsoArt = function (o) {
  let s = _spTorso(o); if (!o.rich || !o.jewel || o.costume !== 'dhoti') return s;
  const b = o.broad ? 1.1 : 1;
  s += pearls(quad([-32 * b, -150], [10, -78], [43 * b, -146], 19), 3.3) + `<g fill="none" stroke-linecap="round"><path d="M${-34 * b},-150 Q10,-38 ${45 * b},-146" stroke="#5a3a10" stroke-width="5.4"/><path d="M${-34 * b},-150 Q10,-38 ${45 * b},-146" stroke="#f3cd7a" stroke-width="3"/></g>`;
  s += piece('M10,-96 C22,-94 26,-84 22,-76 L10,-62 L-2,-76 C-6,-84 -2,-94 10,-96 Z', GOLD, { cw: 3, ew: 1.4, extra: gem(10, -81, 6) });
  if (o.rich.garland) s += flowers(quad([-37 * b, -156], [2, 62], [47 * b, -150], 30), 6.4, GARL[o.rich.garland]);
  return s;
};
const _spLower = lowerArt;
lowerArt = function (o) {
  if (!o.rich || o.costume !== 'dhoti' || !o.dhotiColor) return _spLower(o);
  const bd = (CLOTH[o.border || 'oxblood'] || CLOTH.oxblood)[0], L = o.short ? 108 : 152, hem = k => `M-62,${L - k} C-36,${L + 10 - k} -8,${L + 6 - k} 4,${L - 4 - k} C14,${L + 8 - k} 44,${L + 10 - k} 66,${L - k}`;
  return piece(`M-44,-6 C-53,40 -60,${L * .64} -63,${L} C-36,${L + 10} -8,${L + 6} 4,${L - 4} C14,${L + 8} 44,${L + 10} 67,${L} C62,${L * .64} 55,40 46,-6 Z`, fabric('buti', o.dhotiColor), { card: '#f6e8c4', extra:
    `<path d="${hem(13)}" fill="none" stroke="${bd}" stroke-width="17"/><path d="${hem(22)}" fill="none" stroke="${C.gold}" stroke-width="3"/><path d="${hem(4)}" fill="none" stroke="${C.gold}" stroke-width="3.4"/><path d="${hem(13)}" fill="none" stroke="#ffe9b0" stroke-width="4.6" stroke-dasharray="0.1 10" stroke-linecap="round"/>` +
    `<path d="M-30,0 C-38,40 -42,${L * .6} -40,${L - 26} M-16,0 C-22,40 -22,${L * .6} -20,${L - 24} M38,0 C44,40 48,${L * .6} 48,${L - 24}" fill="none" stroke="#00000038" stroke-width="2.2"/>` }) +
    piece(`M-4,-6 L28,-6 C31,40 32,${L * .6} 34,${L - 24} L16,${L - 4} L-4,${L - 24} C-6,${L * .6} -5,40 -4,-6 Z`, bd, { cw: 4, trim: 'url(#goldV)', tw: 8, extra: [.24, .5, .74].map((f, i) => `<path d="M14,${r1(L * f - 13)} l9,13 -9,13 -9,-13 Z" fill="url(#goldV)" stroke="#3b2608" stroke-width="1"/>` + gem(14, L * f, 3.8, i % 2 === 0)).join('') });
};
const _spBelt = beltArt;
beltArt = function (o) {
  if (!o.rich || o.costume !== 'dhoti') return _spBelt(o);
  let sw = ''; for (const [a, b] of [[-42, -18], [-18, 6], [22, 46]]) sw += pearls(quad([a, 4], [(a + b) / 2, 34], [b, 4], 8), 2.7);
  return sw + piece('M-46,-16 C-14,-7 18,-7 48,-16 L48,8 C18,16 -14,16 -46,8 Z', GOLD, { cw: 5, extra: '<path d="M-46,-10 C-14,-1 18,-1 48,-10 M-46,3 C-14,11 18,11 48,3" stroke="#8a2f24" stroke-width="2.6" fill="none"/>' + [-32, -14, 34].map((x, i) => gem(x, -1, 3.6, i % 2)).join('') }) +
    piece('M12,-16 C24,-16 30,-8 30,2 C30,12 22,20 12,22 C2,20 -6,12 -6,2 C-6,-8 0,-16 12,-16 Z', GOLD, { cw: 3.4, ew: 1.6, extra: gem(12, 3, 8) });
};
const _spArm = armTree;
armTree = function (p, side, o, skin) {
  const n = _spArm(p, side, o, skin); if (!o.rich || !o.jewel || o.costume !== 'dhoti') return n;
  const find = (q, nm) => { if (q.k === 'J' && q.name === nm) return q; for (const c of q.kids || []) { const r = find(c, nm); if (r) return r; } return null; };
  const ua = find(n, p + side + 'ua'), fa = find(n, p + side + 'fa');
  if (ua) ua.kids.splice(1, 0, A(piece('M-18,34 L0,20 L18,34 L17,54 L-17,54 Z', GOLD, { cw: 3.4, ew: 1.6, extra: gem(0, 41, 6) + '<path d="M-17,49 H17" stroke="#8a2f24" stroke-width="2"/>' })));
  if (fa && fa.kids[0] && fa.kids[0].k === 'T') fa.kids[0].kids.splice(1, 0, A(piece('M-14,58 L14,58 L12,84 L-12,84 Z', GOLD, { cw: 3.4, ew: 1.6, extra: '<path d="M-13,65 H13 M-12,77 H12" stroke="#8a2f24" stroke-width="2"/>' + gem(0, 71, 4) })));
  return n;
};
const _spLeg = legTree;
legTree = function (p, side, o, skin) {
  if (!o.rich || o.costume !== 'dhoti') return _spLeg(p, side, o, skin);
  const back = side === 'b', sk = back ? shade(skin, -.2) : skin, th = o.dhotiColor ? fabric('plain', o.dhotiColor) : (back ? '#cdbd97' : '#e8dcc0');
  const foot = 'M-12,98 C-15,112 -11,124 -1,126 L36,126 C45,126 45,117 38,113 C28,110 18,106 12,100 Z';
  const shin = piece(cap(104, 28, 20), sk) + piece(foot, sk, { cw: 5, extra: `<path d="M31,113 L33,125 M25,111 L26,125" stroke="${shade(skin, -.45)}" stroke-width="1.6"/>` }) + piece('M-15,82 L15,82 L14,97 L-14,97 Z', GOLD, { cw: 3.4, ew: 1.6, sh: false, extra: '<path d="M-14,89 H14" stroke="#8a2f24" stroke-width="2"/>' }) + [-11, -4, 4, 11].map(x => `<circle cx="${x}" cy="100" r="3.4" fill="url(#pinG)" stroke="#3b2608" stroke-width=".9"/>`).join('');
  return J(p + side + 'th', 0, 0, 0, [A(piece(cap(112, 36, 29), th)), J(p + side + 'sh', 0, 106, 0, [T(0, 106, [A(shin)]), A(pin(0, 106, 8))]), A(pin(0, 0, 9))]);
};
function haloArt() { // a disc of light cut from gold paper, petals round the edge
  const x = 14, y = -72; let pet = ''; for (let i = 0; i < 28; i++) pet += `<g transform="translate(${x},${y}) rotate(${r1(i * 360 / 28)})"><path d="M-10,-94 C-12,-108 -5,-116 0,-122 C5,-116 12,-108 10,-94 Z" fill="url(#goldV)" stroke="#5a3a10" stroke-width="1.4"/></g>`;
  return pet + piece(ell(x, y, 100, 100), 'url(#sHalo)', { card: '#fbe3ac', cw: 5, to: .6, extra: `<circle cx="${x}" cy="${y}" r="89" fill="none" stroke="#a8481f" stroke-width="3"/><circle cx="${x}" cy="${y}" r="81" fill="none" stroke="#fff0c4" stroke-width="5" stroke-dasharray="0.1 12.7" stroke-linecap="round"/>` });
}
function scarfArt(c, k = 1) { // one long end of the shawl, blown back
  const cl = CLOTH[c] || CLOTH.oxblood;
  return piece(`M-22,-158 C-66,-150 -84,-96 -88,-44 C-92,6 -112,44 -152,66 C-134,70 -118,72 -104,66 L-108,92 C-70,66 -52,22 -50,-32 C-48,-82 -36,-120 -14,-140 Z`, cl[0], { trim: 'url(#goldV)', tw: 7, dots: '#fff0c4', extra: `<path d="M-34,-146 C-66,-120 -68,-70 -70,-30 C-72,20 -90,54 -120,68" fill="none" stroke="#00000045" stroke-width="2.6"/>` });
}
const _spBuild = buildPerson;
buildPerson = function (p, o) {
  const b = _spBuild(p, o); if (!o.rich || o.costume !== 'dhoti' || o.pose === 'darshan') return b;
  if (o.rich.scarf) b.back.unshift(J(p + 'torso', 0, 0, 0, [J(p + 'scarf', -20, -150, 0, [A(scarfArt(o.rich.scarf))])]));
  if (o.rich.halo && o.halo !== false) b.back.unshift(J(p + 'torso', 0, 0, 0, [T(8, -168, [A(haloArt())], 1.16)]));
  return b;
};
PS_HOOKS.idle.push((a, P, tau) => { if (!a.po || !a.po.rich) return; P['r.scarf'] = 4 * Math.sin(2 * Math.PI * tau / 2.9 + a.x * .01) + 2 * Math.sin(2 * Math.PI * tau / 1.7); });

// ---------- Yama's buffalo in full trappings ----------
function bigHorn() { // a tall crescent with gold rings and a gold tip
  return piece('M26,-50 C-12,-54 -62,-84 -66,-140 C-68,-172 -52,-198 -30,-212 C-42,-176 -38,-142 -14,-116 C4,-96 30,-84 40,-60 Z', '#54483e', { cw: 5, extra: '<path d="M-58,-164 C-50,-158 -44,-156 -38,-156 M-64,-140 C-52,-132 -40,-130 -32,-134 M-52,-106 C-40,-104 -28,-108 -18,-118 M-28,-78 C-20,-82 -10,-90 -6,-104" fill="none" stroke="#251d18" stroke-width="3"/><path d="M-60,-150 C-54,-96 -14,-70 24,-56" fill="none" stroke="#8a7a68" stroke-width="3" opacity=".7"/>' }) +
    piece('M-62,-168 C-56,-190 -44,-204 -30,-212 C-38,-194 -42,-178 -42,-160 C-50,-160 -56,-162 -62,-168 Z', GOLD, { cw: 3, ew: 1.4, sh: false }) + piece('M0,-68 L18,-90 L30,-80 L14,-56 Z', GOLD, { cw: 3, ew: 1.4, sh: false });
}
function buildBuffaloRich(p, o = {}) {
  const c = '#39353a', cd = '#211e22', hl = '#6a636a';
  const body = 'M178,-46 C186,-102 150,-132 96,-132 C36,-138 -64,-132 -142,-120 C-196,-110 -218,-70 -210,-20 C-202,22 -170,40 -130,40 C-40,48 60,48 142,34 C166,26 174,0 178,-46 Z';
  const jh = 'M-150,-124 C-60,-140 40,-142 112,-136 C120,-80 120,-20 114,40 C40,54 -80,54 -152,40 C-162,-20 -160,-80 -150,-124 Z';
  let fr = ''; for (let x = -146; x <= 110; x += 16) fr += `<path d="M${x},${r1(44 + 9 * Math.sin(Math.PI * (x + 150) / 262))} l-4,20 h8 Z" fill="url(#goldV)" stroke="#3b2608" stroke-width="1"/>`;
  const cloth = fr + piece(jh, fabric('lozenge', 'yama_red'), { cw: 5, trim: '#1f2f5c', tw: 44, extra: `<path d="M-128,-104 C-50,-118 30,-120 90,-114 C97,-70 97,-20 92,18 C30,30 -70,30 -130,18 C-138,-20 -136,-70 -128,-104 Z" fill="none" stroke="url(#goldV)" stroke-width="6"/>` + pearls(quad([-140, 28], [-20, 46], [102, 28], 22), 3.6) }) + `<path d="${jh}" fill="none" stroke="url(#goldV)" stroke-width="5"/>` + lotusTile(-104, -44, 24, '#e0a848') + gem(-104, -44, 7) + lotusTile(74, -30, 20, '#e0a848') + gem(74, -30, 6, 1);
  const face = piece('M-12,-42 C8,-64 52,-64 74,-42 C90,-24 98,2 92,24 C86,40 68,44 52,38 C28,30 4,18 -8,-2 C-16,-16 -18,-30 -12,-42 Z', c, { extra:
    '<path d="M58,4 C74,0 90,8 92,24 C84,38 66,40 52,34 Z" fill="#5a5054"/><ellipse cx="80" cy="18" rx="4.4" ry="3" fill="#0c0a0a"/><path d="M58,32 C68,36 78,34 86,28" fill="none" stroke="#0c0a0a" stroke-width="2"/>' +
    '<path d="M18,-24 C24,-33 40,-33 46,-22 C38,-15 26,-15 18,-24 Z" fill="#fff0c0" stroke="#0c0a0a" stroke-width="2.4"/><circle cx="34" cy="-23" r="5" fill="#c8401f"/><circle cx="35" cy="-23" r="2.4" fill="#0c0a0a"/><path d="M12,-34 C22,-44 40,-44 50,-32" fill="none" stroke="#0c0a0a" stroke-width="3.6" stroke-linecap="round"/>' }) +
    piece('M44,-52 C58,-34 66,-10 64,22 L52,24 C54,-6 46,-28 30,-46 Z', '#8e2a24', { cw: 3, ew: 1.6, sh: false, trim: C.gold, tw: 4 }) + piece('M18,-66 L42,-62 L50,-40 L34,-32 L14,-44 Z', GOLD, { cw: 3, ew: 1.6, sh: false, extra: gem(33, -49, 6) }) + piece('M-6,-38 C-30,-56 -48,-46 -40,-28 C-28,-24 -14,-26 -6,-38 Z', cd, { cw: 4, extra: '<path d="M-14,-36 C-24,-42 -32,-40 -34,-32" fill="none" stroke="#6a5054" stroke-width="4"/>' });
  const head = J(p + 'head', 160, -74, 0, [T(160, -74, [A(`<g transform="translate(22,6) scale(.92)">${bigHorn()}</g>` + bigHorn() + face), K(p + 'face', 40, -10, 60)], 1.08), A(pin(160, -74, 9))]);
  const neck = flowers(quad([116, -118], [196, -30], [128, 34], 13), 10, GARL.marigold) + [[150, 8], [160, -14], [140, 28]].map(([x, y]) => `<circle cx="${x + 6}" cy="${y + 10}" r="8" fill="url(#pinG)" stroke="#3b2608" stroke-width="1.4"/><path d="M${x + 1},${y + 13} h10" stroke="#3b2608" stroke-width="1.8"/>`).join('');
  const tail = J(p + 'tail', -204, -60, 0, [T(-204, -60, [A(piece('M0,-4 C-18,20 -22,60 -16,100 L-8,100 C-12,62 -6,24 6,2 Z', c, { cw: 4 }) + piece('M-22,94 C-30,112 -20,126 -12,128 C-4,120 -2,106 -8,94 Z', '#8e2a24', { cw: 4 }) + piece('M-21,88 L-5,88 L-6,98 L-20,98 Z', GOLD, { cw: 2.6, ew: 1.2, sh: false }))])]);
  const main = [tail, A(piece(body, c, { extra: `<path d="M-186,-20 C-80,2 60,6 156,-10" stroke="${hl}" stroke-width="3" fill="none" opacity=".6"/>` })), T(110, 22, [horseLeg(p, 'fn', c, false)]), T(-150, 12, [horseLeg(p, 'hn', c, true)]), A(cloth + neck), head];
  const back = [T(84, 20, [horseLeg(p, 'ff', cd, false)]), T(-176, 10, [horseLeg(p, 'hf', cd, true)])];
  return { back, main, foot: 210, seat: [-20, -118, .84], pivot: [-150, 210], height: 420 };
}
if (ANIMALS.buffalo) ANIMALS.buffalo.build = buildBuffaloRich;
