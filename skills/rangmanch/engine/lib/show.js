// SHOW sets: richer 16:9 stages built from the same cut-paper pieces (all numbers are pixels of a 1920 x 1080 frame).
// ram_dwar = Ayodhya, the palace front at night. Loads after bhakti3.js and before js/stage.js.
'use strict';
Object.assign(SKIES, {
  ayodhya: { top: '#0b1236', mid: '#222c66', hor: '#8a5a80', bot: '#140e16', glow: '#ffb878', ga: .5, gr: .55, gy: .5, stars: 190, haze: '#262a52' },
  court: { top: '#2a0f12', mid: '#5a2018', hor: '#a8562c', bot: '#1a0a0a', glow: '#ffcf7e', ga: .6, gr: .5, gy: .42, stars: 0, haze: '#3a1c14' },
});
const lg = (id, stops, h) => def(id, `<linearGradient id="${id}" x1="0" y1="0" x2="${h ? 1 : 0}" y2="${h ? 0 : 1}">${stops.map(([o, c]) => `<stop offset="${o}" stop-color="${c}"/>`).join('')}</linearGradient>`);
const rg = (id, stops, cx = .5, cy = .5, r = .7) => def(id, `<radialGradient id="${id}" cx="${cx}" cy="${cy}" r="${r}">${stops.map(([o, c, a]) => `<stop offset="${o}" stop-color="${c}"${a != null ? ` stop-opacity="${a}"` : ''}/>`).join('')}</radialGradient>`);
lg('sStone', [[0, '#d98a62'], [.5, '#b35a45'], [1, '#7c3532']]);
lg('sStoneL', [[0, '#eaa274'], [.6, '#c46a4c'], [1, '#97463a']]);
lg('sStoneD', [[0, '#8a4442'], [1, '#4c2430']]);
lg('sMarb', [[0, '#fbeccb'], [.5, '#e3c492'], [1, '#b3895c']]);
lg('sMarbH', [[0, '#b98f62'], [.3, '#fbeccb'], [.62, '#e6c795'], [1, '#9a7048']], true);
lg('sGoldH', [[0, '#8d5d1f'], [.3, '#f6da92'], [.6, '#d49a3c'], [1, '#7a4e18']], true);
lg('sRed', [[0, '#a5322a'], [1, '#6a1a1c']]);
lg('sFloor', [[0, '#9a5a48'], [.4, '#6d3b38'], [1, '#38202a']]);
lg('sTowerA', [[0, '#46508e'], [1, '#2c3468']]);
lg('sTowerB', [[0, '#6a5a94'], [1, '#43407a']]);
lg('sLip', [[0, '#3a1c22'], [1, '#170b10']]);
rg('sHall', [[0, '#ffeab0'], [.25, '#fbc466'], [.6, '#dd8436'], [1, '#7e2c1c']], .5, .62, .72);
rg('sBay', [[0, '#ffc46a'], [.35, '#d9783a'], [.8, '#6a2420'], [1, '#34141c']], .5, .42, .75);
def('sJali', '<pattern id="sJali" patternUnits="userSpaceOnUse" width="16" height="16"><rect width="16" height="16" fill="#ffcf7a"/><path d="M0,8 L8,0 L16,8 L8,16 Z" fill="none" stroke="#7a3a22" stroke-width="3"/><circle cx="8" cy="8" r="1.8" fill="#7a3a22"/></pattern>');
def('sBrickP', '<pattern id="sBrickP" patternUnits="userSpaceOnUse" width="96" height="48"><path d="M0,0 H96 M0,24 H96 M30,0 V24 M78,24 V48" stroke="#6a2a2a" stroke-width="2" opacity=".35"/></pattern>');

// ---------- small builders ----------
const pt = (x, y) => `${r1(x)},${r1(y)}`;
// a many-lobed (cusped) arch opening: floor yb, the arch starts at ys and rises by `rise`
function foil(cx, hw, yb, ys, rise, n = 9) {
  let d = `M${pt(cx - hw, yb)} L${pt(cx - hw, ys)}`, px = cx - hw, py = ys;
  for (let i = 1; i <= n; i++) { const a = Math.PI * (1 - i / n), x = cx + hw * Math.cos(a), y = ys - rise * Math.pow(Math.sin(a), .8) * (1 + .16 * Math.pow(1 - Math.abs(Math.cos(a)), 2)), r = Math.hypot(x - px, y - py) * .54; d += ` A${r1(r)},${r1(r)} 0 0 1 ${pt(x, y)}`; px = x; py = y; }
  return d + ` L${pt(cx + hw, yb)} Z`;
}
const clipIn = (d, inner) => { const id = uid('sc'); return `<clipPath id="${id}"><path d="${d}"/></clipPath><g clip-path="url(#${id})">${inner}</g>`; };
// a round column: lotus base, shaft with bands, bracket capital
function shaft(cx, yt, yb, w, o = {}) {
  const bh = w * .5, ct = w * .62; let bands = '';
  const n = o.bands ?? 3; for (let k = 1; k <= n; k++) { const y = yt + ct + (yb - yt - ct - bh) * k / (n + 1); bands += `<path d="M${pt(cx - w / 2, y)} H${r1(cx + w / 2)}" stroke="#a03a2c" stroke-width="${r1(w * .16)}"/><path d="M${pt(cx - w / 2, y - w * .13)} H${r1(cx + w / 2)} M${pt(cx - w / 2, y + w * .13)} H${r1(cx + w / 2)}" stroke="#f3cd7a" stroke-width="${r1(w * .05)}"/>`; }
  let fl = ''; for (const f of [-.25, 0, .25]) fl += `<path d="M${pt(cx + f * w, yt + ct)} V${r1(yb - bh)}" stroke="#7a4a2c" stroke-width="1.6" opacity=".45"/>`;
  return piece(RR(cx - w / 2, yt + ct * .8, cx + w / 2, yb - bh * .7), o.fill || 'url(#sMarbH)', { cw: 4, extra: fl + bands }) +
    piece(`M${pt(cx - w * .95, yb)} C${pt(cx - w * .98, yb - bh * .5)} ${pt(cx - w * .5, yb - bh * .6)} ${pt(cx - w * .56, yb - bh)} L${pt(cx + w * .56, yb - bh)} C${pt(cx + w * .5, yb - bh * .6)} ${pt(cx + w * .98, yb - bh * .5)} ${pt(cx + w * .95, yb)} Z`, 'url(#sGoldH)', { cw: 4 }) +
    piece(`M${pt(cx - w * 1.15, yt)} L${pt(cx + w * 1.15, yt)} L${pt(cx + w * 1.05, yt + ct * .3)} C${pt(cx + w * .9, yt + ct * .75)} ${pt(cx + w * .6, yt + ct * .6)} ${pt(cx + w * .55, yt + ct)} L${pt(cx - w * .55, yt + ct)} C${pt(cx - w * .6, yt + ct * .6)} ${pt(cx - w * .9, yt + ct * .75)} ${pt(cx - w * 1.05, yt + ct * .3)} Z`, 'url(#sGoldH)', { cw: 4, extra: `<circle cx="${r1(cx)}" cy="${r1(yt + ct * .42)}" r="${r1(w * .14)}" fill="#a03a2c" stroke="#fff0c4" stroke-width="1.6"/>` });
}
function rowOf(x0, x1, step, fn) { let s = ''; for (let x = x0; x <= x1 + .1; x += step) s += fn(x); return s; }
const lotusTile = (x, y, r, c = '#a03a2c') => `<path d="${star(x, y, r, r * .5, 8)}" fill="${c}" stroke="#5a2a14" stroke-width="1"/><circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r * .3)}" fill="#ffe3a0"/>`;
// a gold moulding with rosettes
function moulding(x0, x1, y, h, o = {}) {
  return piece(RR(x0, y, x1, y + h), o.fill || 'url(#goldV)', { cw: 4, extra: `<path d="M${pt(x0, y + h * .16)} H${r1(x1)} M${pt(x0, y + h * .84)} H${r1(x1)}" stroke="#8a2f24" stroke-width="${r1(h * .1)}"/>` + rowOf(x0 + h, x1 - h * .5, h * 1.5, x => lotusTile(x, y + h / 2, h * .27)) });
}
// petals hanging from a ledge
const petals = (x0, x1, y, w, h, c) => rowOf(x0, x1 - w, w, x => `<path d="M${pt(x, y)} C${pt(x, y + h * .7)} ${pt(x + w * .35, y + h * .85)} ${pt(x + w / 2, y + h)} C${pt(x + w * .65, y + h * .85)} ${pt(x + w, y + h * .7)} ${pt(x + w, y)} Z" fill="${c}" stroke="#4a1c18" stroke-width="1.6"/>`);
const sunMark = (x, y, r) => `<path d="${star(x, y, r, r * .62, 16)}" fill="url(#goldV)" stroke="#5a2a14" stroke-width="1.6"/><circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r * .46)}" fill="#b5442e" stroke="#ffe3a0" stroke-width="2"/>`;
function spire(cx, yb, w, h, fill, card, o = {}) { // a temple tower with ribs, a ribbed stone on top, a gold pot and a flag
  const L = (f, k) => pt(cx - w * k, yb - h * f), R = (f, k) => pt(cx + w * k, yb - h * f);
  const d = `M${L(0, .5)} L${L(.34, .5)} C${L(.6, .49)} ${L(.8, .26)} ${L(.9, .13)} L${R(.9, .13)} C${R(.8, .26)} ${R(.6, .49)} ${R(.34, .5)} L${R(0, .5)} Z`;
  let ribs = ''; for (let i = 0; i < 11; i++) { const y = yb - h * (.3 + i * .055); ribs += `<path d="M${pt(cx - w * .5, y)} H${r1(cx + w * .5)}" stroke="${card}" stroke-width="2" opacity=".34"/>`; }
  for (const f of [-.2, .2]) ribs += `<path d="M${pt(cx + f * w, yb)} L${pt(cx + f * w, yb - h * .34)} Q${pt(cx + f * w * .9, yb - h * .66)} ${pt(cx + f * w * .3, yb - h * .9)}" fill="none" stroke="${card}" stroke-width="2.4" opacity=".4"/>`;
  let win = ''; for (const [f, k] of o.win || [[.1, 0], [.4, 0]]) win += `<path d="${foil(cx + k * w, w * .1, yb - h * f, yb - h * f - w * .16, w * .1, 5)}" fill="#ffcf7a" stroke="#3a2440" stroke-width="2"/>`;
  return piece(d, fill, { card, cw: 5, extra: clipIn(d, ribs) + win }) + piece(ell(cx, yb - h * .915, w * .19, h * .026), fill, { card, cw: 3, sh: false }) + kalash(cx, yb - h * .93, w / 150) + (o.flag ? `<path d="M${pt(cx, yb - h * .93 - 40 * w / 150)} v${r1(-w * .34)}" stroke="#d8b27a" stroke-width="2.4"/><path d="M${pt(cx, yb - h * .93 - 40 * w / 150 - w * .34)} l${r1(w * .32 * o.flag)},${r1(w * .08)} l${r1(-w * .32 * o.flag)},${r1(w * .09)} Z" fill="#e0692e" stroke="#4a1c18" stroke-width="1.4"/>` : '');
}
function chhatri(cx, yb, s) { // a small domed roof pavilion
  let a = ''; for (const dx of [-30, 30]) a += piece(RR(cx + (dx - 5) * s, yb - 58 * s, cx + (dx + 5) * s, yb), 'url(#sMarbH)', { cw: 3, sh: false });
  a = `<path d="${foil(cx, 24 * s, yb, yb - 34 * s, 16 * s, 5)}" fill="#ffc46a" opacity=".85"/>` + a;
  return piece(RR(cx - 46 * s, yb - 6 * s, cx + 46 * s, yb + 6 * s), 'url(#sStoneL)', { cw: 3 }) + a + piece(RR(cx - 50 * s, yb - 70 * s, cx + 50 * s, yb - 56 * s), 'url(#goldV)', { cw: 3 }) +
    piece(`M${pt(cx - 40 * s, yb - 70 * s)} C${pt(cx - 52 * s, yb - 104 * s)} ${pt(cx - 22 * s, yb - 122 * s)} ${pt(cx, yb - 134 * s)} C${pt(cx + 22 * s, yb - 122 * s)} ${pt(cx + 52 * s, yb - 104 * s)} ${pt(cx + 40 * s, yb - 70 * s)} Z`, 'url(#sStoneL)', { cw: 4, extra: `<path d="M${pt(cx - 14 * s, yb - 70 * s)} Q${pt(cx - 18 * s, yb - 108 * s)} ${pt(cx, yb - 134 * s)} M${pt(cx + 14 * s, yb - 70 * s)} Q${pt(cx + 18 * s, yb - 108 * s)} ${pt(cx, yb - 134 * s)}" fill="none" stroke="#7c3532" stroke-width="2" opacity=".6"/>` }) + kalash(cx, yb - 132 * s, s * .8);
}
function marigold(pts, r) { // a garland: a chain of small orange flowers along points
  return pts.map(([x, y], i) => `<circle cx="${r1(x + 1.5)}" cy="${r1(y + 3)}" r="${r1(r)}" fill="#2a0c08" opacity=".45"/><path d="${star(x, y, r, r * .78, 9, i * 13)}" fill="${i % 4 === 3 ? '#c93a2a' : i % 2 ? '#f0912a' : '#f7a93c'}" stroke="#8a3a12" stroke-width="1"/><circle cx="${r1(x - r * .15)}" cy="${r1(y - r * .2)}" r="${r1(r * .36)}" fill="#ffd27a" opacity=".8"/>`).join('');
}
function swagPts(x0, y0, x1, y1, dip, step) { const n = Math.max(4, Math.round(Math.hypot(x1 - x0, dip * 1.4) / step)), a = []; for (let i = 0; i <= n; i++) { const t = i / n; a.push([lerp(x0, x1, t), lerp(y0, y1, t) + dip * 4 * t * (1 - t)]); } return a; }
function diyaArt(x, y, s) { return piece(`M${pt(x - 26 * s, y - 12 * s)} C${pt(x - 22 * s, y + 6 * s)} ${pt(x + 16 * s, y + 8 * s)} ${pt(x + 24 * s, y - 10 * s)} L${pt(x + 32 * s, y - 16 * s)} L${pt(x + 18 * s, y - 13 * s)} Z`, '#c4683a', { cw: 3, ew: 1.6, trim: '#f3cd7a', tw: 3 }); }
// a tall brass lamp with rings of flames; returns the art and where its flames stand
function stambh(x, yb, h, s) {
  let a = piece(RR(x - 9 * s, yb - h, x + 9 * s, yb), 'url(#sGoldH)', { cw: 4 }); const fl = [];
  a += piece(`M${pt(x - 74 * s, yb)} C${pt(x - 66 * s, yb - 34 * s)} ${pt(x - 20 * s, yb - 30 * s)} ${pt(x - 16 * s, yb - 74 * s)} L${pt(x + 16 * s, yb - 74 * s)} C${pt(x + 20 * s, yb - 30 * s)} ${pt(x + 66 * s, yb - 34 * s)} ${pt(x + 74 * s, yb)} Z`, 'url(#sGoldH)', { cw: 5 });
  const n = 4; for (let i = 0; i < n; i++) { const y = yb - h * (.3 + .23 * i), w = (86 - i * 17) * s; for (const k of [-1, -.42, .42, 1]) fl.push([x + k * w * .86, y - 6 * s, s * (.36 - i * .02)]); a += piece(`M${pt(x - w, y - 8 * s)} C${pt(x - w * .8, y + 22 * s)} ${pt(x + w * .8, y + 22 * s)} ${pt(x + w, y - 8 * s)} Z`, 'url(#goldV)', { cw: 4 }) + piece(ell(x, y + 26 * s, 17 * s, 11 * s), 'url(#sGoldH)', { cw: 3, sh: false }); }
  a += piece(`M${pt(x - 18 * s, yb - h)} C${pt(x - 24 * s, yb - h - 34 * s)} ${pt(x - 6 * s, yb - h - 44 * s)} ${pt(x, yb - h - 66 * s)} C${pt(x + 6 * s, yb - h - 44 * s)} ${pt(x + 24 * s, yb - h - 34 * s)} ${pt(x + 18 * s, yb - h)} Z`, 'url(#goldV)', { cw: 4 });
  return { a, fl };
}
function flameRow(P, list, tag) { // many small live flames; each keeps its own rhythm
  const nodes = [], ids = []; list.forEach(([x, y, s], i) => { const id = `${tag}${i}`; nodes.push(flame(x, y, s, P, id)); ids.push([P + id, i]); });
  return { nodes, run: (t, p) => ids.forEach(([k, i]) => { p[k] = flick('', '', t + i * .37, i * 1.3); }) };
}
function petalFall(n, seed, box, cols) { // slow flower petals drifting down the whole picture
  const R = mulberry(seed), L = Array.from({ length: n }, () => ({ x: lerp(box[0], box[2], R()), y: R(), v: .045 + R() * .035, a: 18 + R() * 40, f: .5 + R() * .7, ph: R() * 6.28, r: 5 + R() * 6, c: cols[Math.floor(R() * cols.length)] }));
  return Lv((ctx, pose) => { const t = pose._t || 0, ga = ctx.globalAlpha; for (const q of L) { const u = (q.y + t * q.v) % 1, x = q.x + q.a * Math.sin(q.f * t + q.ph), y = lerp(box[1], box[3], u), ro = q.ph + t * q.f, sq = .35 + .65 * Math.abs(Math.cos(t * q.f * 1.3 + q.ph)); ctx.save(); ctx.translate(x, y); ctx.rotate(ro); ctx.scale(1, sq); ctx.globalAlpha = ga * Math.min(1, u * 8, (1 - u) * 8) * .92; ctx.fillStyle = q.c; ctx.beginPath(); ctx.moveTo(-q.r, 0); ctx.quadraticCurveTo(0, -q.r * 1.1, q.r, 0); ctx.quadraticCurveTo(0, q.r * .9, -q.r, 0); ctx.fill(); ctx.restore(); } });
}
// a readable name board carved into the building: bright letters, dark blue field
function board(cx, y, w, h, text, size) {
  const st = 16, d = `M${pt(cx - w / 2 + st, y)} L${pt(cx + w / 2 - st, y)} Q${pt(cx + w / 2 - st, y + st)} ${pt(cx + w / 2, y + st)} L${pt(cx + w / 2, y + h - st)} Q${pt(cx + w / 2 - st, y + h - st)} ${pt(cx + w / 2 - st, y + h)} L${pt(cx - w / 2 + st, y + h)} Q${pt(cx - w / 2 + st, y + h - st)} ${pt(cx - w / 2, y + h - st)} L${pt(cx - w / 2, y + st)} Q${pt(cx - w / 2 + st, y + st)} ${pt(cx - w / 2 + st, y)} Z`;
  return [A(fx(piece(d, '#141d44', { card: '#fbe3ac', cw: 10, trim: 'url(#goldV)', tw: 14, dots: '#fff0c4', to: .5 }) + [-1, 1].map(k => lotusTile(cx + k * (w / 2 - 36), y + h / 2, 13, '#e0692e')).join(''))),
    Lv(ctx => { ctx.save(); ctx.font = `${size}px Yatra`; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic'; const ty = y + h / 2 + size * .3; ctx.shadowColor = 'rgba(0,0,0,.65)'; ctx.shadowBlur = 6; ctx.shadowOffsetY = 4; ctx.fillStyle = '#fff1cd'; ctx.fillText(text, cx, ty); ctx.restore(); })];
}

// ---------- Ram's door: the palace front of Ayodhya at night ----------
PROPS.ram_dwar = (o, S, P, rnd) => {
  const F = 880, cx = (o.x ?? .5) * 1920, x0 = -190, x1 = 2110, name = o.name === undefined ? 'राम का द्वार' : o.name;
  // far: moon, towers in two depths
  let far = `<circle cx="292" cy="258" r="210" fill="#ffe9bf" opacity=".10"/><circle cx="292" cy="258" r="140" fill="#ffe9bf" opacity=".12"/>` + piece(ell(292, 258, 84, 84), '#fff1c8', { card: '#fffaea', cw: 5, extra: '<circle cx="264" cy="236" r="17" fill="#d9bd86" opacity=".5"/><circle cx="318" cy="284" r="24" fill="#d9bd86" opacity=".4"/><circle cx="312" cy="222" r="9" fill="#d9bd86" opacity=".4"/>' });
  for (const [x, w, h] of [[60, 120, 420], [470, 130, 470], [620, 110, 390], [1330, 120, 430], [1500, 140, 520], [1840, 130, 460], [176, 90, 250], [1690, 96, 380]]) far += spire(x, 640, w, h, 'url(#sTowerA)', '#8b93cc', { flag: 1 });
  for (const [x, w, h] of [[-40, 170, 400], [400, 150, 330], [1420, 150, 380], [1950, 170, 430]]) far += spire(x, 640, w, h, 'url(#sTowerB)', '#b7a4d6', x === 400 ? {} : { flag: -1 });
  // wings: two floors either side of the gate
  const bayW = 196, first = 330, bays = [0, 1, 2, 3, 4].flatMap(i => [-1, 1].map(s => cx + s * (first + bayW * (i + .5))));
  const wing = s => { const a = cx + s * (first - 30), b = s < 0 ? x0 : x1, l = Math.min(a, b), r = Math.max(a, b);
    return piece(RR(l, 424, r, F), 'url(#sStone)', { cw: 6, extra: `<rect x="${l}" y="424" width="${r - l}" height="${F - 424}" fill="url(#sBrickP)"/>` }); };
  let mid = '';
  for (const s of [-1, 1]) for (const k of [.9, 2.6]) mid += chhatri(cx + s * (first + bayW * k), 402, 1.02);
  mid += wing(-1) + wing(1);
  // battlements
  for (const s of [-1, 1]) mid += rowOf(0, 860, 44, d => piece(`M${pt(cx + s * (first + d) - 17, 426)} v-16 q17,-26 34,0 v16 Z`, 'url(#sStoneL)', { cw: 3, ew: 1.8, sh: false }));
  const lamps = [], lampArt = [];
  bays.forEach((bx, i) => {
    const deep = foil(bx, 76, F, F - 158, 84, 9);
    mid += piece(foil(bx, 88, F, F - 160, 98, 9), 'url(#sMarb)', { cw: 4, sho: .5 });
    mid += `<path d="${deep}" fill="url(#sBay)" stroke="#3a1414" stroke-width="4"/>` + clipIn(deep, `<path d="${foil(bx, 46, F, F - 150, 60, 7)}" fill="#ffcf80" opacity=".5"/><path d="${foil(bx, 30, F, F - 138, 44, 7)}" fill="#fff0c0" opacity=".55"/><path d="M${pt(bx - 80, F - 262)} C${pt(bx - 46, F - 170)} ${pt(bx - 60, F - 90)} ${pt(bx - 78, F - 40)} Z M${pt(bx + 80, F - 262)} C${pt(bx + 46, F - 170)} ${pt(bx + 60, F - 90)} ${pt(bx + 78, F - 40)} Z" fill="${i % 4 < 2 ? '#1f6f70' : '#8e2630'}" stroke="#2a0f14" stroke-width="2"/>`);
    lamps.push([bx, F - 178]); lampArt.push(`<path d="M${pt(bx, F - 262)} V${r1(F - 196)}" stroke="#f3cd7a" stroke-width="2"/>` + piece(`M${pt(bx - 13, F - 196)} L${pt(bx + 13, F - 196)} L${pt(bx + 8, F - 172)} L${pt(bx - 8, F - 172)} Z`, 'url(#goldV)', { cw: 2.6, ew: 1.4, sh: false }));
    // upper floor: a hanging balcony window
    const wy = 588; mid += piece(RR(bx - 62, wy - 118, bx + 62, wy + 4), 'url(#sStoneL)', { cw: 4 }) + piece(foil(bx, 42, wy, wy - 52, 40, 7), 'url(#sJali)', { cw: 5, card: '#fbe3ac', to: .3 }) +
      piece(RR(bx - 74, wy, bx + 74, wy + 20), 'url(#sMarb)', { cw: 4 }) + piece(`M${pt(bx - 60, wy + 20)} C${pt(bx - 50, wy + 44)} ${pt(bx + 50, wy + 44)} ${pt(bx + 60, wy + 20)} Z`, 'url(#goldV)', { cw: 3, sh: false }) +
      piece(`M${pt(bx - 84, wy - 116)} C${pt(bx - 50, wy - 132)} ${pt(bx - 30, wy - 146)} ${pt(bx, wy - 156)} C${pt(bx + 30, wy - 146)} ${pt(bx + 50, wy - 132)} ${pt(bx + 84, wy - 116)} L${pt(bx + 72, wy - 106)} L${pt(bx - 72, wy - 106)} Z`, 'url(#sStoneL)', { cw: 4 });
  });
  for (const s of [-1, 1]) { const a = cx + s * (first - 28), b = s < 0 ? x0 : x1, l = Math.min(a, b), r = Math.max(a, b);
    mid += moulding(l, r, 424, 24) + moulding(l, r, 616, 26) + petals(l, r, 642, 20, 15, '#e9c98e'); // floors
    for (let i = 0; i <= 5; i++) { const px = cx + s * (first + bayW * i); if (i) mid += shaft(px, 652, F, 30, { bands: 2 }); } }
  // quiet the wings so the door stays the brightest thing in the picture
  const quiet = `<rect x="${x0}" y="110" width="${cx - first + 8 - x0}" height="${F - 110}" fill="#1a1440" opacity=".3"/><rect x="${cx + first - 8}" y="110" width="${x1 - cx - first + 8}" height="${F - 110}" fill="#1a1440" opacity=".3"/>`;
  // the gate
  let gate = piece(RR(cx - 350, 122, cx + 350, F), 'url(#sStoneL)', { cw: 8, shs: 2.4, sho: .6, extra: `<rect x="${cx - 350}" y="122" width="700" height="${F - 122}" fill="url(#sBrickP)"/>` });
  gate += moulding(cx - 372, cx + 372, 118, 32) + petals(cx - 360, cx + 360, 150, 24, 17, '#f0d29a');
  for (const s of [-1, 1]) { const px = cx + s * 292; gate += piece(RR(px - 44, 150, px + 44, F), 'url(#sStone)', { cw: 4 }); for (let k = 0; k < 4; k++) { const ny = 330 + k * 140; gate += piece(foil(px, 28, ny + 96, ny + 40, 30, 7), '#5a2030', { cw: 4, card: '#fbe3ac', extra: sunMark(px, ny + 60, 17) }); } gate += moulding(px - 52, px + 52, 292, 20) + shaft(cx + s * 226, 296, F, 46, { bands: 4 }); }
  gate += moulding(cx - 250, cx + 250, 284, 28);
  // the arch and the shining hall behind it, arch after arch
  const op = foil(cx, 158, F, 560, 176, 11);
  gate += piece(foil(cx, 196, F, 556, 212, 11), 'url(#goldV)', { cw: 5 }) + piece(foil(cx, 180, F, 558, 196, 11), 'url(#sRed)', { cw: 3, sh: false, dots: '#ffe3a0' });
  let hall = `<rect x="${cx - 170}" y="330" width="340" height="${F - 330}" fill="url(#sHall)"/>`;
  [[82, 604, 98, '#eda24c'], [108, 588, 124, '#d37a3a'], [134, 572, 150, '#a94a2c']].forEach(([hw, ys, ri, c]) => { hall += `<path d="M${pt(cx - 170, 320)} H${cx + 170} V${F} H${cx - 170} Z ${foil(cx, hw, F, ys, ri, 9)}" fill-rule="evenodd" fill="${c}"/><path d="${foil(cx, hw, F, ys, ri, 9)}" fill="none" stroke="#fff0c0" stroke-width="3" opacity=".75"/>`; });
  hall += `<path d="M${pt(cx - 34, 760)} L${pt(cx + 34, 760)} L${pt(cx + 124, F)} L${pt(cx - 124, F)} Z" fill="#a5322a"/><path d="M${pt(cx - 28, 760)} L${pt(cx - 104, F)} M${pt(cx + 28, 760)} L${pt(cx + 104, F)}" stroke="#ffe3a0" stroke-width="4"/>` +
    `<g transform="translate(${cx},760)"><path d="M-34,0 V-22 H-26 V-74 Q-26,-104 0,-116 Q26,-104 26,-74 V-22 H34 V0 Z" fill="#b0561f" stroke="#fff0c0" stroke-width="2.4"/><path d="M-16,-24 V-68 Q-16,-90 0,-98 Q16,-90 16,-68 V-24 Z" fill="#8e2630"/><path d="M-22,-24 H22 V-14 H-22 Z" fill="#ffe3a0"/></g>` +
    `<path d="M${pt(cx - 48, 616)} q48,-46 96,0 q-12,8 -24,0 q-12,8 -24,0 q-12,8 -24,0 q-12,8 -24,0 Z" fill="#e0692e" stroke="#fff0c0" stroke-width="2.4"/><path d="M${pt(cx, 592)} v-16" stroke="#fff0c0" stroke-width="4"/>`;
  gate += clipIn(op, hall) + `<path d="${op}" fill="none" stroke="#4a1c18" stroke-width="5"/>`;
  // the two leaves stand open
  for (const s of [-1, 1]) { const X0 = cx + s * 158, X1 = cx + s * 214, d = `M${pt(X0, 548)} L${pt(X1, 528)} L${pt(X1, F + 16)} L${pt(X0, F)} Z`; let st = ''; for (let r = 0; r < 7; r++) for (const f of [.3, .7]) st += `<circle cx="${r1(lerp(X0, X1, f))}" cy="${r1(574 + r * 48 - f * 10)}" r="5.4" fill="url(#goldV)" stroke="#3b1c08" stroke-width="1"/>`; gate += piece(d, '#7a3a20', { cw: 5, card: '#fbe3ac', trim: '#e0a848', tw: 7, extra: st }); }
  // marigolds follow the arch and hang beside it
  const arc = []; for (let i = 0; i <= 40; i++) { const a = Math.PI * (1 - i / 40); arc.push([cx + 206 * Math.cos(a), 556 - 218 * Math.pow(Math.sin(a), .8) * (1 + .14 * Math.pow(1 - Math.abs(Math.cos(a)), 2))]); }
  const garl = marigold(arc, 10.5) + [-1, 1].map(s => marigold(Array.from({ length: 11 }, (_, i) => [cx + s * 206, 572 + i * 18]), 10)).join('');
  const lightG = `<radialGradient id="x"/>`;
  const steps = [0, 1, 2].map(k => piece(RR(cx - 300 - k * 46, F + k * 17, cx + 300 + k * 46, F + (k + 1) * 17 + 3), ['#e8c492', '#d2a676', '#b98a62'][k], { cw: 3, card: '#fbe3ac', to: .7 })).join('');
  let til = ''; for (let k = -12; k <= 12; k++) til += `<path d="M${pt(cx + k * 96, F)} L${pt(cx + k * 190, 1090)}" stroke="#2a141c" stroke-width="2.4" opacity=".5"/>`; for (const y of [902, 930, 968, 1018]) til += `<path d="M${x0},${y} H${x1}" stroke="#2a141c" stroke-width="2.4" opacity=".5"/>`;
  const spill = `<path d="M${pt(cx - 150, F)} L${pt(cx + 150, F)} L${pt(cx + 400, 1090)} L${pt(cx - 400, 1090)} Z" fill="#ffcf7a" opacity=".22" filter="url(#soft20)"/>`;
  const floor = piece(RR(x0, F, x1, 1100), 'url(#sFloor)', { card: false, sh: false, extra: til }) + steps + spill;
  // banners with the sun of Ram's house
  const ban = [], bj = [];
  [[-1, 1], [1, 1], [-1, 3], [1, 3]].forEach(([s, i], k) => { const bx = cx + s * (first + bayW * i), y = 646, w = 58, h = 176; bj.push(P + 'b' + k); ban.push(J(P + 'b' + k, bx, y, 0, [A(fx(piece(`M${pt(bx - w / 2, y)} H${r1(bx + w / 2)} V${r1(y + h)} L${pt(bx, y + h - 26)} L${pt(bx - w / 2, y + h)} Z`, 'url(#sRed)', { cw: 4, trim: '#f3cd7a', tw: 6, extra: sunMark(bx, y + 62, 22) + `<path d="M${pt(bx - 16, y + 106)} H${r1(bx + 16)} M${pt(bx - 10, y + 118)} H${r1(bx + 10)}" stroke="#f3cd7a" stroke-width="3"/>` }) + piece(RR(bx - w / 2 - 8, y - 9, bx + w / 2 + 8, y + 3), 'url(#goldV)', { cw: 3 })))])); });
  // front edge of the stage: carved lip, clay lamps, two tall brass lamps in the corners
  const ly = 1000; let lip = piece(RR(x0, ly, x1, 1110), 'url(#sLip)', { card: '#e8b45c', cw: 5, extra: petals(x0, x1, ly + 3, 30, 15, '#8e3a34') });
  const dl = []; let di = ''; for (const k of [-6, -5, -4, -3, -2, 2, 3, 4, 5, 6]) { const dx = cx + k * 128 + (k % 2 ? 12 : -8); di += diyaArt(dx, ly + 2, 1.05); dl.push([dx + 26, ly - 14, .42]); }
  const L1 = stambh(44, ly + 6, 560, 1.18), L2 = stambh(1876, ly + 6, 560, 1.18), sf = [...L1.fl, ...L2.fl];
  const F1 = flameRow(P, dl, 'd'), F2 = flameRow(P, sf, 's'), F3 = flameRow(P, lamps.map(([x, y]) => [x, y - 16, .24]), 'l');
  const ph = rnd() * 6;
  return { layer: 0, static: true, ground: true, nodes: [A(fx(far)), A(fx(mid)), A(quiet), A(fx(gate)), A(garl), ...(name ? board(cx, 172, 440, 104, name, 74) : [])], extra: [
    { layer: 1, ground: true, fore: true, nodes: [A(floor), A(lampArt.join('')), ...lamps.map(([x, y], i) => liveGlow(x, y - 20, 120, '#ffb75a', .3, P, P + 'g' + (i % 3))), ...F3.nodes, liveGlow(cx, 700, 430, '#ff9a3c', .17, P, P + 'G'), liveGlow(292, 258, 230, '#ffe6ae', .42, P, P + 'mo'), ...ban], anim: (t, p) => { F3.run(t, p); p[P + 'G'] = 1 + .035 * Math.sin(t * 1.7 + ph); for (let i = 0; i < 3; i++) p[P + 'g' + i] = 1 + .07 * Math.sin(t * (2.1 + i * .4) + i * 2); bj.forEach((k, i) => { p[k] = 1.6 * Math.sin(2 * Math.PI * t / 3.8 + i * 1.7); }); } },
    { layer: 3, nodes: [petalFall(26, 77, [-60, 60, 1980, 1010], ['#f0912a', '#e0653a', '#f7b9b0', '#f7a93c']), ...(o.lamps === false ? [] : [A(fx(L1.a + L2.a)), ...F2.nodes, liveGlow(44, 660, 330, '#ffb75a', .3, P, P + 'h'), liveGlow(1876, 660, 330, '#ffb75a', .3, P, P + 'h')]), A(fx(lip)), A(di), ...F1.nodes], anim: (t, p) => { F1.run(t, p); F2.run(t, p); p[P + 'h'] = 1 + .06 * Math.sin(t * 2.6 + ph); } }] };
};
