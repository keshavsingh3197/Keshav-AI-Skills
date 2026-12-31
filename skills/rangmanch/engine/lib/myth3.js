// rangmanch MYTHOLOGY PACK 3: Ram's ring and Patal Lok (the lok katha of the ring that fell through a crack).
// Adds: held item `ring` (held up by the fingers, always level), set pieces `patal`, `ring`, `ring_heap`,
// `floor_crack`, the sky `patal`, and safer resting poses for a mace in flight. The `drop_ring` action itself lives in
// js/stage.js (the ring leaves the hand, falls and slips into the shot's floor_crack).
// Loads after myth2_sets.js and before js/stage.js.
'use strict';
Object.assign(SKIES, {
  patal: { top: '#061012', mid: '#0f2a2a', hor: '#2c6a5e', bot: '#081110', glow: '#7fd8b4', ga: .62, gr: .5, gy: .46, warm: .26, stars: 0, haze: '#16302c' },
});
Object.assign(SKY_ALIAS, { patal_lok: 'patal', patala: 'patal', underworld: 'patal', naga_lok: 'patal', nag_lok: 'patal', cave: 'patal' });

// ---------- the ring: a gold band seen from the front with a ruby in a lotus setting ----------
function ellR(cx, cy, rx, ry) { return `M${r1(cx - rx)},${r1(cy)} A${r1(rx)},${r1(ry)} 0 1 1 ${r1(cx + rx)},${r1(cy)} A${r1(rx)},${r1(ry)} 0 1 1 ${r1(cx - rx)},${r1(cy)} Z`; } // ell() the other way round: a hole
function ringBand(cx, cy, R, squash = 1) { return ell(cx, cy, R, R * squash) + ' ' + ellR(cx, cy, R * .68, R * .68 * squash); }
function ringArt(cx = 0, cy = 0, R = 34) { // centred on (cx, cy); the ruby sits on top
  const k = R / 34, gy = cy - R - 4 * k;
  return piece(ringBand(cx, cy, R), 'url(#goldV)', { card: '#fff0c4', cw: 4 * k, ew: 2 * k, to: .5, extra:
      `<path d="${ell(cx, cy, R * .84, R * .84)}" fill="none" stroke="#8a5f1f" stroke-width="${r1(1.8 * k)}" stroke-dasharray="0.1 ${r1(7 * k)}" stroke-linecap="round"/>` +
      `<path d="M${r1(cx - R * .78)},${r1(cy - R * .34)} A${r1(R * .86)},${r1(R * .86)} 0 0 1 ${r1(cx - R * .2)},${r1(cy - R * .84)}" fill="none" stroke="#fff6d6" stroke-width="${r1(4 * k)}" stroke-linecap="round" opacity=".9"/>` }) +
    [-1, 1].map(s => piece(`M${r1(cx + s * 4 * k)},${r1(gy + 9 * k)} C${r1(cx + s * 24 * k)},${r1(gy + 10 * k)} ${r1(cx + s * 26 * k)},${r1(gy - 6 * k)} ${r1(cx + s * 20 * k)},${r1(gy - 14 * k)} C${r1(cx + s * 16 * k)},${r1(gy - 4 * k)} ${r1(cx + s * 10 * k)},${r1(gy)} ${r1(cx + s * 4 * k)},${r1(gy + 9 * k)} Z`, 'url(#goldV)', { cw: 2.4 * k, ew: 1.4 * k, sh: false })).join('') +
    piece(`M${r1(cx)},${r1(gy - 17 * k)} L${r1(cx + 14 * k)},${r1(gy - 5 * k)} L${r1(cx + 8 * k)},${r1(gy + 9 * k)} L${r1(cx - 8 * k)},${r1(gy + 9 * k)} L${r1(cx - 14 * k)},${r1(gy - 5 * k)} Z`, '#c22a2a', { card: '#ffd98a', cw: 3 * k, ew: 1.6 * k, sh: false, to: .3, extra:
      `<path d="M${r1(cx)},${r1(gy - 17 * k)} L${r1(cx + 5 * k)},${r1(gy - 5 * k)} L${r1(cx)},${r1(gy + 9 * k)} L${r1(cx - 5 * k)},${r1(gy - 5 * k)} Z" fill="#ef6a5a" opacity=".85"/><circle cx="${r1(cx - 5 * k)}" cy="${r1(gy - 7 * k)}" r="${r1(2.4 * k)}" fill="#fff4e0"/>` });
}
const _m3heldArt = heldArt;
heldArt = function (kind, o, p = '') {
  if (kind === 'ring' || kind === 'anguthi') return T(0, 100, [A(ringArt(0, -40, 34))]); // stands on the fingertips, ruby up
  return _m3heldArt(kind, o, p);
};
const _m3personOpts = personOpts;
personOpts = function (type, opts = {}) {
  const o = _m3personOpts(type, opts);
  if (o.held === 'anguthi') o.held = 'ring';
  if (o.held === 'ring') { o.heldWorld = true; o.heldWorldAngle = 0; }
  return o;
};
const _m3personRest = personRest;
personRest = function (p, o, mode = 'stand') {
  const P = _m3personRest(p, o, mode), set = (k, v) => { P[p + k] = v; };
  if (o.held === 'ring') { set('fua', -46); set('ffa', -52); set('held', 98); } // held out in front, below the face
  if (o.held === 'gada' && o.pose === 'fly') { set('fua', 10); set('ffa', 6); set('held', 176); } // flying: the mace trails along the legs, never across the face
  return P;
};

// ---------- set pieces ----------
// one ring standing on a small lotus of stone (a shot about the ring itself); {x, y (its foot), scale}
PROPS.ring = (o, S, P, rnd) => {
  const x = X(o, .5), y = Y(o, STAGE.floorY / H), s = SC(o) * 1.6, R = 62 * s, cy = y - R - 34 * s;
  let pet = ''; for (const dx of [-58, 58, -34, 34, 0]) pet += piece(`M${r1(x + dx * s * .4)},${r1(y)} C${r1(x + dx * s - 22 * s)},${r1(y - 14 * s)} ${r1(x + dx * s - 14 * s)},${r1(y - 38 * s)} ${r1(x + dx * s)},${r1(y - 48 * s)} C${r1(x + dx * s + 14 * s)},${r1(y - 38 * s)} ${r1(x + dx * s + 22 * s)},${r1(y - 14 * s)} ${r1(x + dx * s * .4)},${r1(y)} Z`, dx ? '#6f8f80' : '#86a896', { cw: 4 });
  return { layer: o.layer ?? 2, avoid: [x - R * 1.2, cy - R * 1.7, x + R * 1.2, y], nodes: [liveGlow(x, cy, R * 3.4, '#ffd27a', .42, P, P + 'g'), A(fx(pet)), J(P + 'r', x, y - 30 * s, 0, [A(fx(ringArt(x, cy, R)))]), twinkles(P, [[x - R * .7, cy - R * .8, 26 * s], [x + R * .9, cy - R * .2, 18 * s], [x, cy - R * 1.5, 22 * s]])],
    anim: (t, p) => { p[P + 'g'] = 1 + .06 * Math.sin(t * 2.6); p[P + 'r'] = 2.4 * Math.sin(2 * Math.PI * t / 3.1); } };
};
function twinkles(P, pts) { // four-point sparkles that open and close one after another
  return Lv((ctx, pose) => { const t = pose._t || 0; ctx.save(); const ga = ctx.globalAlpha; ctx.fillStyle = '#fff6da';
    pts.forEach(([x, y, r], i) => { const u = (t * .62 + i * .37) % 1, k = u < .36 ? Math.sin(Math.PI * u / .36) : 0; if (k <= .02) return; const q = r * k;
      ctx.globalAlpha = ga * k; ctx.beginPath(); for (let j = 0; j < 8; j++) { const a = j * Math.PI / 4, rr = j % 2 ? q * .16 : q; ctx.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } ctx.closePath(); ctx.fill(); });
    ctx.restore(); });
}
// a brass thali heaped with rings that all look the same (the moment in Patal); {x, y (the foot), scale, count}
PROPS.ring_heap = (o, S, P, rnd) => {
  const x = X(o, .62), y = Y(o, STAGE.floorY / H + .012), s = SC(o) * 1.15, n = clamp(+o.count || 120, 12, 180), rim = y - 74 * s;
  const list = []; for (let i = 0, g = 0; i < n && g < 4000; g++) { const u = rnd() * 2 - 1, v = rnd(), top = 1 - Math.abs(u) ** 1.7; if (v > top) continue; list.push([x + u * 156 * s, rim - 2 * s - v * 134 * s, v]); i++; } // evenly over the dome
  list.sort((a, b) => a[1] - b[1]); // the far, higher rings first
  let rings = `<path d="M${r1(x - 158 * s)},${r1(rim)} C${r1(x - 126 * s)},${r1(rim - 70 * s)} ${r1(x - 62 * s)},${r1(rim - 134 * s)} ${r1(x)},${r1(rim - 134 * s)} C${r1(x + 62 * s)},${r1(rim - 134 * s)} ${r1(x + 126 * s)},${r1(rim - 70 * s)} ${r1(x + 158 * s)},${r1(rim)} Z" fill="#6a430f"/>`;
  for (const [rx, ry] of list) { const R = (17 + rnd() * 4) * s, a = Math.round(rnd() * 140 - 70), sq = .55 + rnd() * .45; rings += `<g transform="translate(${r1(rx)},${r1(ry)}) rotate(${a})"><path d="${ringBand(0, 0, R, sq)}" fill="url(#goldV)" stroke="#3b2608" stroke-width="1.6"/><path d="M${r1(-R * .8)},${r1(-R * .3 * sq)} A${r1(R * .84)},${r1(R * .84 * sq)} 0 0 1 0,${r1(-R * .84 * sq)}" stroke="#fff3cc" stroke-width="2.2" fill="none"/><circle cx="0" cy="${r1(-R * sq - 2 * s)}" r="${r1(5.4 * s)}" fill="#c22a2a" stroke="#3b1208" stroke-width="1.2"/></g>`; }
  const thali = piece(`M${r1(x - 196 * s)},${r1(rim - 6 * s)} C${r1(x - 180 * s)},${r1(rim + 34 * s)} ${r1(x - 90 * s)},${r1(rim + 46 * s)} ${r1(x)},${r1(rim + 46 * s)} C${r1(x + 90 * s)},${r1(rim + 46 * s)} ${r1(x + 180 * s)},${r1(rim + 34 * s)} ${r1(x + 196 * s)},${r1(rim - 6 * s)} Z`, 'url(#bronze)', { cw: 5, trim: '#f3cd7a', tw: 5, extra: `<path d="M${r1(x - 150 * s)},${r1(rim + 18 * s)} C${r1(x - 60 * s)},${r1(rim + 34 * s)} ${r1(x + 60 * s)},${r1(rim + 34 * s)} ${r1(x + 150 * s)},${r1(rim + 18 * s)}" fill="none" stroke="#7a2a22" stroke-width="${r1(5 * s)}" stroke-dasharray="0.1 ${r1(16 * s)}" stroke-linecap="round"/>` }) +
    piece(`M${r1(x - 44 * s)},${r1(rim + 44 * s)} L${r1(x + 44 * s)},${r1(rim + 44 * s)} L${r1(x + 70 * s)},${r1(y)} L${r1(x - 70 * s)},${r1(y)} Z`, 'url(#bronze)', { cw: 5 });
  const tw = []; for (let i = 0; i < 9; i++) { const q = list[Math.floor(rnd() * list.length)]; tw.push([q[0], q[1], (14 + rnd() * 14) * s]); }
  return { layer: o.layer ?? 2, avoid: [x - 196 * s, rim - 170 * s, x + 196 * s, y], nodes: [liveGlow(x, rim - 60 * s, 330 * s, '#ffcf6e', .4, P, P + 'g'), A(fx(rings + thali)), twinkles(P, tw)], anim: (t, p) => { p[P + 'g'] = 1 + .05 * Math.sin(t * 2.3); } };
};
// the crack in the floor: a jagged opening with the light of Patal in it; {x, y, scale}. drop_ring aims at it.
const CRACK_Y = () => STAGE.floorY / H + (STAGE.fmt === '16x9' ? .045 : .026);
PROPS.floor_crack = (o, S, P, rnd) => {
  const x = X(o, .5), y = Y(o, CRACK_Y()), s = SC(o), w = 200 * s, h = 22 * s, up = [], dn = [], n = 13;
  for (let i = 0; i <= n; i++) { const f = i / n, e = Math.sin(Math.PI * f) ** .8, xx = x - w + 2 * w * f, z = i && i < n ? (i % 2 ? 1 : -1) * (7 + rnd() * 9) * s : 0; up.push([xx + (rnd() - .5) * 14 * s, y + z - h * e * (.55 + rnd() * .6)]); dn.push([xx + (rnd() - .5) * 14 * s, y + z * .8 + h * e * (.55 + rnd() * .75)]); } // the edges zigzag together: a break, not a lens
  const poly = pts => 'M' + pts.map(([a, b]) => `${r1(a)},${r1(b)}`).join(' L') + ' Z', open = poly([...up, ...dn.reverse()]);
  const wide = poly([...up.map(([a, b]) => [x + (a - x) * 1.03, b - 4 * s]), ...dn.map(([a, b]) => [x + (a - x) * 1.03, b + 9 * s])]); // a thin broken edge, thicker on the near side
  let hair = ''; for (const [dx, dir, len] of [[-1, -1, 120], [1, 1, 130], [-.45, -1, 80], [.4, 1, 90], [.1, -1, 60]]) { let px = x + dx * w * .98, py = y + (Math.abs(dx) > .9 ? 0 : (dir * h * .9)), d = `M${r1(px)},${r1(py)}`; for (let k = 0; k < 4; k++) { px += (Math.abs(dx) > .9 ? dx * len / 4 : (rnd() - .4) * len * .5) * s; py += (Math.abs(dx) > .9 ? (rnd() - .5) * 18 : dir * len / 9) * s; d += ` L${r1(px)},${r1(py)}`; } hair += `<path d="${d}" fill="none" stroke="#0a0504" stroke-width="${r1(4 * s)}" stroke-linejoin="round" stroke-linecap="round"/><path d="${d}" transform="translate(0,${r1(2.4 * s)})" fill="none" stroke="#c9a878" stroke-width="${r1(1.4 * s)}" opacity=".5"/>`; }
  const art = hair + `<path d="${wide}" fill="#8a7a62" stroke="#1a100a" stroke-width="2"/><path d="${wide}" fill="url(#tex)"/><path d="${open}" fill="#050807" stroke="#150c07" stroke-width="3"/>`;
  const light = Lv((ctx, pose) => { const k = pose[P + 'g'] ?? 1, op = ctx.globalCompositeOperation; ctx.save(); ctx.clip(new Path2D(open)); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(x, y + 8 * s, 0, x, y + 8 * s, w); g.addColorStop(0, `rgba(120,230,190,${.85 * k})`); g.addColorStop(.5, `rgba(70,170,140,${.5 * k})`); g.addColorStop(1, 'rgba(40,110,90,0)'); ctx.fillStyle = g; ctx.fillRect(x - w, y - h * 2, 2 * w, h * 5); ctx.restore(); ctx.globalCompositeOperation = op; });
  return { layer: o.layer ?? 1, avoid: [x - w, y - h * 1.4, x + w, y + h * 1.4], nodes: [A(art), light, liveGlow(x, y - 6 * s, 210 * s, '#7fe0b8', .2, P, P + 'g')], anim: (t, p) => { p[P + 'g'] = .9 + .1 * Math.sin(t * 2.1); } };
};

// ---------- Patal Lok: a cut-paper cavern of three nested rock arches, a far naga city, serpent pillars and gems ----------
function crystals(x, y, s, cols, rnd, n = 5) { // a fan of faceted gems growing out of rock at (x, y)
  let a = ''; const order = [...Array(n).keys()].sort((p, q) => Math.abs(q - (n - 1) / 2) - Math.abs(p - (n - 1) / 2));
  for (const i of order) { const f = n > 1 ? i / (n - 1) - .5 : 0, ang = f * 74, L = (118 - Math.abs(f) * 96 + rnd() * 20) * s, w = (17 + rnd() * 6) * s, c = cols[i % cols.length], bx = x + f * 54 * s;
    a += `<g transform="translate(${r1(bx)},${r1(y)}) rotate(${r1(ang)})">` + piece(`M${r1(-w)},0 L${r1(-w)},${r1(-L * .74)} L0,${r1(-L)} L${r1(w)},${r1(-L * .74)} L${r1(w)},0 Z`, c, { card: shade(c, .55), cw: 3, ew: 2, sh: false, to: .5, extra: `<path d="M${r1(-w)},0 L${r1(-w)},${r1(-L * .74)} L0,${r1(-L)} L${r1(-w * .2)},${r1(-L * .7)} L${r1(-w * .2)},0 Z" fill="#fff" opacity=".24"/><path d="M${r1(w)},0 L${r1(w)},${r1(-L * .74)} L0,${r1(-L)} L${r1(w * .35)},${r1(-L * .7)} L${r1(w * .35)},0 Z" fill="#000" opacity=".2"/>` }) + '</g>'; }
  return a;
}
PROPS.patal = (o, S, P, rnd) => {
  const x = X(o, .5), fy = STAGE.floorY, x0 = STAGE.xl - 120, x1 = STAGE.xr + 120, y0 = -H * .24, y1 = H * 1.2, wide = STAGE.fmt === '16x9';
  const GEM = [['#2f9c86', '#48b89a', '#1f7a6c'], ['#a82a34', '#c9434a', '#7e1e2a'], ['#c98a2a', '#e0a840', '#9a6418']];
  // one sheet of rock with an arch-shaped hole; stalactites hang from the hole's top edge
  const sheet = (hw, top, teeth, len) => {
    const L = [], Tt = [], R = [], side = 7;
    for (let i = 0; i <= side; i++) { const f = i / side, yy = y1 - f * (y1 - top - 210 * U), b = hw * (1.06 - .12 * Math.sin(f * 2.4)); L.push([x - b + (rnd() - .5) * 46 * U, yy]); R.push([x + b + (rnd() - .5) * 46 * U, yy]); }
    for (let i = 1; i < teeth * 2; i++) { const f = i / (teeth * 2), xx = x - hw * .94 + 2 * hw * .94 * f, arc = top + 190 * U * (2 * Math.abs(f - .5)) ** 2.4; Tt.push([xx + (rnd() - .5) * 14 * U, i % 2 ? arc + len * (.45 + rnd() * .75) * (.55 + Math.abs(f - .5)) : arc]); }
    const hole = [...L, ...Tt, ...R.reverse()].reverse();
    return `M${r1(x0)},${r1(y0)} L${r1(x1)},${r1(y0)} L${r1(x1)},${r1(y1)} L${r1(x0)},${r1(y1)} Z M` + hole.map(([a, b]) => `${r1(a)},${r1(b)}`).join(' L') + ' Z';
  };
  const strata = (col, n, op) => { let s = ''; for (let i = 0; i < n; i++) { const yy = y0 + (i + .5) * (y1 - y0) / n + (rnd() - .5) * 40 * U; s += `<path d="M${r1(x0)},${r1(yy)} C${r1(W * .1)},${r1(yy + 44 * U)} ${r1(W * .3)},${r1(yy - 36 * U)} ${r1(W * .5)},${r1(yy + 10 * U)} C${r1(W * .7)},${r1(yy + 50 * U)} ${r1(W * .9)},${r1(yy - 30 * U)} ${r1(x1)},${r1(yy + 16 * U)}" fill="none" stroke="${col}" stroke-width="${r1(3 * U)}" opacity="${op}"/>`; } return s; };
  const clipTo = (d, inner) => { const id = uid('cv'); return `<clipPath id="${id}"><path d="${d}"/></clipPath><g clip-path="url(#${id})">${inner}</g>`; };
  // the far city of the nagas: stepped spires with lit windows
  let city = ''; const by = fy - 26 * U;
  for (const [dx, w, h] of [[-250, 92, 210], [250, 92, 200], [-140, 104, 300], [140, 104, 310], [0, 132, 430]]) { const cx = x + dx * U * (wide ? 1.5 : 1), ww = w * U, hh = h * U * (wide ? .86 : 1); let d = `M${r1(cx - ww / 2)},${r1(by)}`; for (let k = 0; k < 4; k++) { const wk = ww * (1 - k * .2) / 2, yk = by - hh * (.3 + k * .16); d += ` L${r1(cx - wk)},${r1(yk)} L${r1(cx - wk * .8)},${r1(yk)}`; } d += ` L${r1(cx)},${r1(by - hh)}`; for (let k = 3; k >= 0; k--) { const wk = ww * (1 - k * .2) / 2, yk = by - hh * (.3 + k * .16); d += ` L${r1(cx + wk * .8)},${r1(yk)} L${r1(cx + wk)},${r1(yk)}`; } d += ` L${r1(cx + ww / 2)},${r1(by)} Z`;
    let win = ''; for (let k = 0; k < 3; k++) for (const sx of k ? [0] : [-1, 1]) win += `<path d="M${r1(cx + sx * ww * .2 - 6 * U)},${r1(by - hh * (.1 + k * .17))} v${r1(-16 * U)} q${r1(6 * U)},${r1(-10 * U)} ${r1(12 * U)},0 v${r1(16 * U)} Z" fill="#ffd98a"/>`;
    city += piece(d, '#2f6a5e', { card: '#9fd4bc', cw: 4, ew: 2, extra: win }) + `<circle cx="${r1(cx)}" cy="${r1(by - hh - 8 * U)}" r="${r1(7 * U)}" fill="url(#goldV)" stroke="#3b2608" stroke-width="1.2"/>`; }
  const s1 = sheet((wide ? 560 : 390) * U, H * .2, 7, 120 * U), s2 = sheet((wide ? 760 : 455) * U, H * .15, 6, 150 * U), s3 = sheet((wide ? 980 : 520) * U, H * .1, 6, 150 * U);
  const rock = (d, c, card, lines) => piece(d, c, { card, cw: 6, sho: .6, shs: 2.4, extra: clipTo(d, lines) });
  const back = [A(fx(city)), A(rock(s1, '#1f4d47', '#8fc4ae', strata('#143632', 13, .8))), A(rock(s2, '#173a38', '#6fa792', strata('#0e2826', 11, .8))), A(fx(rock(s3, '#102a28', '#4f8473', strata('#0a1c1a', 10, .8))))]; // all three arches behind the hung title plate
  // serpent pillars: a stone shaft with a naga wound round it, hood spread at the top
  const pillar = (px, dir, s) => { const w = 34 * s, top = fy - 560 * s; let a = piece(RR(px - w, top, px + w, fy), '#3a5a52', { cw: 5, card: '#b9d8c4', trim: '#c98f3a', tw: 4, extra: Array.from({ length: 9 }, (_, i) => `<path d="M${r1(px - w)},${r1(top + i * 62 * s)} H${r1(px + w)}" stroke="#1c322d" stroke-width="2"/>`).join('') }) + piece(RR(px - w * 1.5, fy - 34 * s, px + w * 1.5, fy), 'url(#goldV)', { cw: 4 }) + piece(RR(px - w * 1.5, top - 22 * s, px + w * 1.5, top + 8 * s), 'url(#goldV)', { cw: 4 });
    for (let i = 0; i < 4; i++) { const yy = fy - 76 * s - i * 112 * s; a += piece(`M${r1(px - w * 1.35)},${r1(yy + 26 * s)} C${r1(px - w * .4)},${r1(yy + 22 * s)} ${r1(px + w * .4)},${r1(yy - 20 * s)} ${r1(px + w * 1.35)},${r1(yy - 30 * s)} L${r1(px + w * 1.35)},${r1(yy + 4 * s)} C${r1(px + w * .4)},${r1(yy + 14 * s)} ${r1(px - w * .4)},${r1(yy + 56 * s)} ${r1(px - w * 1.35)},${r1(yy + 60 * s)} Z`, i % 2 ? '#2f7a74' : '#2a6e69', { cw: 4, card: '#d8c98a', extra: `<path d="M${r1(px - w * 1.2)},${r1(yy + 46 * s)} C${r1(px - w * .3)},${r1(yy + 40 * s)} ${r1(px + w * .4)},${r1(yy)} ${r1(px + w * 1.2)},${r1(yy - 12 * s)}" fill="none" stroke="#e0b25c" stroke-width="${r1(5 * s)}" stroke-dasharray="0.1 ${r1(13 * s)}" stroke-linecap="round"/>` }); }
    const hx = px + dir * 6 * s, hy = top - 6 * s; // the hood
    a += piece(`M${r1(hx - 16 * s)},${r1(hy + 40 * s)} C${r1(hx - 66 * s)},${r1(hy - 20 * s)} ${r1(hx - 54 * s)},${r1(hy - 104 * s)} ${r1(hx)},${r1(hy - 122 * s)} C${r1(hx + 54 * s)},${r1(hy - 104 * s)} ${r1(hx + 66 * s)},${r1(hy - 20 * s)} ${r1(hx + 16 * s)},${r1(hy + 40 * s)} Z`, '#2f7a74', { cw: 5, card: '#d8c98a', trim: '#1f5450', tw: 8, extra: `<path d="M${r1(hx)},${r1(hy + 30 * s)} V${r1(hy - 60 * s)}" stroke="#d9cfa4" stroke-width="${r1(18 * s)}" stroke-linecap="round" opacity=".75"/><path d="M${r1(hx - 9 * s)},${r1(hy + 14 * s)} h${r1(18 * s)} M${r1(hx - 9 * s)},${r1(hy - 6 * s)} h${r1(18 * s)} M${r1(hx - 9 * s)},${r1(hy - 26 * s)} h${r1(18 * s)}" stroke="#7a6a3a" stroke-width="2"/><circle cx="${r1(hx - 13 * s)}" cy="${r1(hy - 84 * s)}" r="${r1(5 * s)}" fill="#1a0f08"/><circle cx="${r1(hx + 13 * s)}" cy="${r1(hy - 84 * s)}" r="${r1(5 * s)}" fill="#1a0f08"/><path d="M${r1(hx)},${r1(hy - 118 * s)} l${r1(9 * s)},${r1(12 * s)} l${r1(-9 * s)},${r1(12 * s)} l${r1(-9 * s)},${r1(-12 * s)} Z" fill="#e0453e" stroke="#3b1208" stroke-width="1.4"/>` });
    return a; };
  const pdx = (wide ? 600 : 398) * U, pil = o.pillars === false ? [] : [A(fx(pillar(x - pdx, 1, U * (wide ? 1 : .92)) + pillar(x + pdx, -1, U * (wide ? 1 : .92))))];
  // floor: dark wet stone with gold-lit ripples and gems growing at its edges
  let rip = ''; for (let i = 0; i < 7; i++) { const yy = fy + (26 + i * 40) * U, w = (150 + i * 74) * U; rip += `<path d="${ell(x, yy, w, 12 * U + i * 3 * U)}" fill="none" stroke="#8fd8bc" stroke-width="2" opacity="${r1((.34 - i * .035) * 100) / 100}"/>`; }
  const floor = piece(`M${r1(x0)},${r1(fy + 6 * U)} C${r1(W * .2)},${r1(fy - 10 * U)} ${r1(W * .8)},${r1(fy - 10 * U)} ${r1(x1)},${r1(fy + 6 * U)} L${r1(x1)},${r1(y1)} L${r1(x0)},${r1(y1)} Z`, '#17302d', { card: '#86b8a4', cw: 5, extra: rip });
  const gemsAt = [[x - pdx - 100 * U, fy + 16 * U, .9, 0], [x + pdx + 100 * U, fy + 16 * U, .9, 1], [x - pdx + 84 * U, fy + 20 * U, .5, 2], [x + pdx - 84 * U, fy + 20 * U, .5, 0]];
  const gems = gemsAt.map(([gx, gy, k, c]) => crystals(gx, gy, k * U, GEM[c], rnd, 5)).join('');
  // the front lip: near rocks with two big gem clusters in the corners (replaces the stage planks)
  const ly = H * .84; let d = `M${r1(x0)},${r1(y1)} L${r1(x0)},${r1(ly - 60 * U)}`, xx = x0; while (xx < x1) { const nx = xx + (110 + rnd() * 120) * U, m = Math.min(1, Math.abs((xx + nx) / 2 - x) / (W * .5)); d += ` L${r1((xx + nx) / 2)},${r1(ly + (34 - 96 * m - rnd() * 26) * U)} L${r1(nx)},${r1(ly + (46 - 74 * m + rnd() * 20) * U)}`; xx = nx; } d += ` L${r1(xx)},${r1(y1)} Z`;
  const fgx = W * (wide ? .4 : .37), front = crystals(x - fgx, ly + 10 * U, 1.5 * U, GEM[0], rnd, 6) + crystals(x + fgx, ly + 6 * U, 1.5 * U, GEM[1], rnd, 6) + crystals(x + fgx * .56, ly + 44 * U, .7 * U, GEM[2], rnd, 4) + crystals(x - fgx * .5, ly + 46 * U, .7 * U, GEM[2], rnd, 4) +
    piece(d, '#0d1f1d', { card: '#5f9482', cw: 6, extra: clipTo(d, strata('#07110f', 16, .8)) });
  const G = [['a', gemsAt[0], '#58d8b4'], ['b', gemsAt[1], '#ff6a5e'], ['c', gemsAt[2], '#ffc25a'], ['d', gemsAt[3], '#58d8b4']], ph = rnd() * 6;
  const glows = G.map(([k, [gx, gy, gs], c]) => liveGlow(gx, gy - 50 * gs * U, 230 * gs * U, c, .4, P, P + k));
  const fgl = [liveGlow(x - fgx, ly - 70 * U, 330 * U, '#58d8b4', .3, P, P + 'e'), liveGlow(x + fgx, ly - 70 * U, 330 * U, '#ff6a5e', .26, P, P + 'f')];
  const pts = []; for (const [gx, gy, gs] of gemsAt) for (let i = 0; i < 2; i++) pts.push([gx + (rnd() - .5) * 90 * gs * U, gy - (40 + rnd() * 80) * gs * U, (14 + rnd() * 10) * U]);
  const run = (t, p) => { for (const [i, k] of ['a', 'b', 'c', 'd', 'e', 'f'].entries()) p[P + k] = 1 + .08 * Math.sin(2 * Math.PI * t / (2.6 + i * .3) + ph + i); };
  return { layer: 0, static: true, ground: true, nodes: back, extra: [
    { layer: 1, ground: true, fore: true, nodes: [...pil, A(fx(floor)), ...glows, A(fx(gems)), twinkles(P, pts)], anim: run },
    { layer: 3, nodes: [...fgl, A(fx(front))], anim: run }] };
};
Object.assign(PROP_ALIAS, { patal_lok: 'patal', patala: 'patal', underworld: 'patal', naga_lok: 'patal', nag_lok: 'patal', crack: 'floor_crack', darar: 'floor_crack', anguthi: 'ring', ram_ring: 'ring', rings: 'ring_heap', ring_pile: 'ring_heap', heap_of_rings: 'ring_heap' });
