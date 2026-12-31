// SHOW court: Ram's sabha (a gold sun behind the throne, arches, lamps, a night window), a closer view of any show set,
// dust under a planted mace, and the small acts the plan's action list has no word for. Loads after show_cast.js.
'use strict';
Object.assign(CLOTH, { sabha: ['#9c3a33', '#c9684a', '#74262a'], sabha_t: ['#1f6266', '#e8c274', '#123f44'] });
lg('sWallV', [[0, '#5e1f2c'], [.55, '#a5423a'], [1, '#c9694a']]);
lg('sNight', [[0, '#141f56'], [.6, '#3d3f86'], [1, '#b06a80']]);
lg('sPol', [[0, '#7a3a3c'], [.35, '#53262f'], [1, '#2a1420']]);
rg('sSun', [[0, '#fff6cc'], [.35, '#ffdf8a'], [.75, '#f0a63e'], [1, '#d9772c']], .5, .5, .5);

// a closer look at a set: everything behind the front edge is drawn Z times larger around (zx, zy) → the picture's middle
const zoomed = (r, Z, zx, zy, tx, ty) => { const w = n => [T(tx - zx * Z, ty - zy * Z, n, Z)]; r.nodes = w(r.nodes); for (const e of r.extra || []) if (e.layer !== 3) e.nodes = w(e.nodes); return r; };
const _dwar = PROPS.ram_dwar;
PROPS.ram_dwar = (o, S, P, rnd) => { const r = _dwar(o, S, P, rnd); return o.zoom ? zoomed(r, o.zoom, o.zx ?? 960, o.zy ?? 700, o.tx ?? 960, o.ty ?? 640) : r; };

PROPS.ram_sabha = (o, S, P, rnd) => {
  const F = 872, x0 = -190, x1 = 2110, sx = 820, sy = 392;
  const bays = [[272, 190], [sx, 252], [1412, 226]], pil = [50, 498, 1142, 1682, 1980];
  let wall = piece(RR(x0, 90, x1, F + 6), 'url(#sWallV)', { card: false, sh: false, extra: `<rect x="${x0}" y="90" width="${x1 - x0}" height="800" fill="${fabric('lozenge', 'sabha')}" opacity=".38"/>` });
  // side bay left: a lit inner room with a jali screen; right: the city under the moon
  const ar = (cx, hw) => foil(cx, hw, F, 468, 196, 11);
  let left = `<rect x="60" y="230" width="430" height="650" fill="url(#sBay)"/><rect x="60" y="600" width="430" height="280" fill="url(#sJali)" opacity=".75"/><path d="${foil(272, 104, F, 560, 130, 9)}" fill="#ffd98a" opacity=".55"/>`;
  let night = `<rect x="1170" y="230" width="490" height="650" fill="url(#sNight)"/>` + Array.from({ length: 34 }, () => `<circle cx="${r1(1190 + rnd() * 450)}" cy="${r1(270 + rnd() * 330)}" r="${r1(1 + rnd() * 2)}" fill="#fff0d0" opacity="${r1(.4 + rnd() * .6)}"/>`).join('') +
    `<circle cx="1530" cy="392" r="104" fill="#ffe9bf" opacity=".14"/>` + piece(ell(1530, 392, 58, 58), 'url(#moonG)', { card: '#fff6dc', cw: 4 }) + spire(1246, 850, 120, 420, 'url(#sTowerA)', '#8b93cc', { flag: 1 }) + spire(1390, 850, 104, 330, 'url(#sTowerA)', '#8b93cc', { flag: 1 }) + spire(1600, 850, 130, 380, 'url(#sTowerB)', '#b7a4d6', { flag: -1 }) + spire(1320, 850, 130, 250, 'url(#sTowerB)', '#b7a4d6') + spire(1490, 850, 120, 280, 'url(#sTowerB)', '#b7a4d6', { flag: 1 });
  let niche = `<rect x="540" y="220" width="560" height="660" fill="#3a1226"/><rect x="540" y="220" width="560" height="660" fill="${fabric('buti', 'royal_black')}" opacity=".35"/>`;
  // the sun of Ram's house: three rings of rays and a bead circle
  let sun = ''; const ray = (n, r0, r1_, w, c, off = 0) => { for (let i = 0; i < n; i++) sun += `<g transform="translate(${sx},${sy}) rotate(${r1((i + off) * 360 / n)})"><path d="M${-w},${-r0} C${-w * 1.1},${-(r0 + r1_) / 2} ${-w * .3},${-r1_ * .94} 0,${-r1_} C${w * .3},${-r1_ * .94} ${w * 1.1},${-(r0 + r1_) / 2} ${w},${-r0} Z" fill="${c}" stroke="#5a2410" stroke-width="2"/></g>`; };
  ray(24, 150, 214, 17, '#c9552a', .5); ray(24, 150, 206, 14, 'url(#goldV)'); ray(24, 140, 178, 15, '#e8812e', .5);
  sun = fx(sun) + piece(ell(sx, sy, 158, 158), 'url(#sSun)', { card: '#fff0c4', cw: 6, extra: `<circle cx="${sx}" cy="${sy}" r="144" fill="none" stroke="#b5442e" stroke-width="4"/><circle cx="${sx}" cy="${sy}" r="132" fill="none" stroke="#fff6da" stroke-width="7" stroke-dasharray="0.1 17.3" stroke-linecap="round"/><circle cx="${sx}" cy="${sy}" r="120" fill="none" stroke="#b5442e" stroke-width="2.4"/>` });
  let a = wall;
  for (const [cx, hw] of bays) a += piece(foil(cx, hw + 30, F, 464, 226, 11), 'url(#sMarb)', { cw: 5, sho: .55, shs: 1.6 }) + piece(foil(cx, hw + 14, F, 466, 210, 11), 'url(#sRed)', { cw: 3, sh: false, dots: '#ffe3a0' });
  a += clipIn(ar(272, 190), left) + clipIn(ar(1412, 226), night + '<rect x="1170" y="780" width="490" height="100" fill="#ffb878" opacity=".12"/>') + clipIn(ar(sx, 252), niche);
  for (const [cx, hw] of bays) a += `<path d="${ar(cx, hw)}" fill="none" stroke="#3a1018" stroke-width="5"/>`;
  // railing in the window
  a += piece(RR(1186, 772, 1638, 790), 'url(#sMarb)', { cw: 3 }) + rowOf(1204, 1622, 30, x => piece(`M${pt(x - 7, 790)} C${pt(x - 11, 820)} ${pt(x - 4, 830)} ${pt(x - 6, F)} L${pt(x + 6, F)} C${pt(x + 4, 830)} ${pt(x + 11, 820)} ${pt(x + 7, 790)} Z`, 'url(#sMarb)', { cw: 2.6, ew: 1.6, sh: false }));
  // curtains tied back at the window and the inner room
  const drape = (x, d, c) => piece(`M${pt(x, 330)} C${pt(x + d * 60, 420)} ${pt(x + d * 74, 540)} ${pt(x + d * 26, 640)} C${pt(x + d * 40, 720)} ${pt(x + d * 34, 800)} ${pt(x + d * 40, F)} L${pt(x - d * 14, F)} L${pt(x - d * 14, 330)} Z`, c, { cw: 4, trim: '#f3cd7a', tw: 6, extra: `<path d="M${pt(x + d * 14, 400)} C${pt(x + d * 40, 500)} ${pt(x + d * 40, 580)} ${pt(x + d * 10, 640)} C${pt(x + d * 22, 720)} ${pt(x + d * 16, 800)} ${pt(x + d * 20, F)}" fill="none" stroke="#00000045" stroke-width="3"/>` }) + piece(RR(x - 16, 628, x + d * 34 + 10 * d, 646), GOLD, { cw: 3 });
  a += drape(1192, 1, 'url(#sRed)') + drape(1632, -1, 'url(#sRed)') + drape(88, 1, '#1f6266') + drape(456, -1, '#1f6266');
  for (const px of pil) a += shaft(px, 236, F, 60, { bands: 4 });
  a += moulding(x0, x1, 186, 44) + petals(x0, x1, 230, 26, 18, '#f0d29a') + piece(RR(x0, 96, x1, 188), 'url(#sStoneL)', { cw: 4, extra: rowOf(x0 + 60, x1, 96, x => `<path d="${foil(x, 30, 184, 140, 26, 7)}" fill="#6a2030" stroke="#fbe3ac" stroke-width="3"/>` + lotusTile(x, 152, 13, '#e0a848')) });
  // marigold strings between the pillars
  const strings = [[50, 498, 74], [498, 1142, 60], [1142, 1682, 80], [1682, 1980, 60]].map(([l, r, d]) => marigold(swagPts(l + 66, 258, r - 66, 258, d * .62, 19), 10)).join('');
  // the throne: three steps, lion arms, a cushioned back with a pointed top (Ram stands before it)
  let th = [[330, 0], [276, 26], [222, 52]].map(([w, h]) => piece(RR(sx - w, F - h - 26, sx + w, F - h + 4), h === 52 ? 'url(#goldV)' : 'url(#sMarb)', { cw: 4, extra: rowOf(sx - w + 24, sx + w - 10, 36, x => lotusTile(x, F - h - 11, 7)) })).join('');
  const ty = F - 78; th += piece(`M${pt(sx - 122, ty)} L${pt(sx - 122, ty - 220)} C${pt(sx - 126, ty - 290)} ${pt(sx - 60, ty - 312)} ${pt(sx, ty - 356)} C${pt(sx + 60, ty - 312)} ${pt(sx + 126, ty - 290)} ${pt(sx + 122, ty - 220)} L${pt(sx + 122, ty)} Z`, GOLD, { cw: 6, card: '#fff0c4', shs: 2, extra: `<path d="M${pt(sx - 96, ty)} L${pt(sx - 96, ty - 214)} C${pt(sx - 98, ty - 264)} ${pt(sx - 46, ty - 286)} ${pt(sx, ty - 318)} C${pt(sx + 46, ty - 286)} ${pt(sx + 98, ty - 264)} ${pt(sx + 96, ty - 214)} L${pt(sx + 96, ty)} Z" fill="${fabric('buti', 'sabha_t')}" stroke="#5a2410" stroke-width="3"/>` }) + kalash(sx, ty - 352, 1.3);
  th += piece(RR(sx - 170, ty - 92, sx + 170, ty - 58), 'url(#sRed)', { cw: 4, trim: '#f3cd7a', tw: 6, dots: '#fff0c4' }) + piece(RR(sx - 176, ty - 60, sx + 176, ty + 2), GOLD, { cw: 5, extra: rowOf(sx - 150, sx + 151, 50, x => gem(x, ty - 29, 8, Math.round((x - sx) / 50) % 2)) });
  for (const s of [-1, 1]) th += piece(RR(sx + s * 172 - 15, ty - 150, sx + s * 172 + 15, ty - 58), 'url(#sGoldH)', { cw: 4 }) + lionHeadArt(sx + s * 178, ty - 166, 1.05, s);
  // floor: polished stone with gold lines, a wide red carpet across the front
  let inl = ''; for (let k = -12; k <= 12; k++) inl += `<path d="M${pt(sx + 140 + k * 104, F)} L${pt(sx + 140 + k * 200, 1090)}" stroke="#e8b45c" stroke-width="2" opacity=".32"/>`; for (const y of [894, 926, 966]) inl += `<path d="M${x0},${y} H${x1}" stroke="#e8b45c" stroke-width="2" opacity=".28"/>`;
  const floor = piece(RR(x0, F, x1, 1100), 'url(#sPol)', { card: false, sh: false, extra: inl }) + `<path d="M${x0},${F} H${x1}" stroke="#f3cd7a" stroke-width="5"/><ellipse cx="${sx}" cy="930" rx="420" ry="46" fill="#ffcf7a" opacity=".16" filter="url(#soft20)"/>`;
  // hanging lamps
  const hl = [[272, 402], [1412, 330]], lampN = [], fl = [];
  hl.forEach(([x, y], i) => { const k = P + 'hl' + i; lampN.push(J(k, x, 236, 0, [A(`<path d="M${pt(x, 236)} V${y - 40}" stroke="#f3cd7a" stroke-width="3"/>` + fx(piece(`M${pt(x - 44, y)} C${pt(x - 36, y + 28)} ${pt(x + 36, y + 28)} ${pt(x + 44, y)} Z`, GOLD, { cw: 4 }) + piece(`M${pt(x - 8, y - 40)} L${pt(x + 8, y - 40)} L${pt(x + 34, y - 2)} L${pt(x + 28, y - 2)} L${pt(x, y - 34)} L${pt(x - 28, y - 2)} L${pt(x - 34, y - 2)} Z`, GOLD, { cw: 3 }) + piece(ell(x, y + 34, 10, 12), GOLD, { cw: 3 }))), ...[-26, 0, 26].map((dx, j) => { fl.push([P + `hf${i}${j}`, i * 3 + j]); return flame(x + dx, y - 4, .3, P, `hf${i}${j}`); })])); });
  const ly = 1000, lip = piece(RR(x0, ly, x1, 1110), 'url(#sLip)', { card: '#e8b45c', cw: 5, extra: petals(x0, x1, ly + 3, 30, 15, '#8e3a34') });
  const L1 = stambh(-6, ly + 6, 600, 1.2), L2 = stambh(1912, ly + 6, 600, 1.2), F2 = flameRow(P, [...L1.fl, ...L2.fl], 's'), ph = rnd() * 6;
  return { layer: 0, static: true, ground: true, nodes: [A(fx(a)), A(fx(strings)), A(floor), A(fx(th)), A(sun)], extra: [
    { layer: 1, ground: true, fore: true, nodes: [liveGlow(sx, sy, 330, '#ffc46a', .26, P, P + 'G'), ...hl.map(([x, y]) => liveGlow(x, y - 16, 170, '#ffb75a', .34, P, P + 'g')), ...lampN], anim: (t, p) => { p[P + 'G'] = 1 + .04 * Math.sin(t * 1.6 + ph); p[P + 'g'] = 1 + .07 * Math.sin(t * 2.7); hl.forEach((_, i) => { p[P + 'hl' + i] = 1.5 * Math.sin(2 * Math.PI * t / 3.7 + i * 2); }); fl.forEach(([k, i]) => { p[k] = flick('', '', t + i * .3, i); }); } },
    { layer: 3, nodes: [petalFall(18, 41, [-60, 60, 1980, 1000], ['#f0912a', '#e0653a', '#f7b9b0', '#f7a93c']), A(fx(L1.a + L2.a)), ...F2.nodes, liveGlow(-6, 640, 330, '#ffb75a', .3, P, P + 'h'), liveGlow(1912, 640, 330, '#ffb75a', .3, P, P + 'h'), A(fx(lip))], anim: (t, p) => { F2.run(t, p); p[P + 'h'] = 1 + .06 * Math.sin(t * 2.4 + ph); } }] };
};

// small paper clouds of dust where something heavy lands: {x, y (fractions), at (shot seconds), scale}
PROPS.dust = (o, S, P) => { const x = X(o, .5), y = Y(o, .9), at = o.at ?? 1, s = o.scale ?? 1, R = mulberry(9), L = Array.from({ length: 10 }, (_, i) => ({ d: i % 2 ? 1 : -1, v: 50 + R() * 120, u: 4 + R() * 30, w: 46 + R() * 46, k: .8 + R() * .5, p: null })); L.forEach(q => { q.p = new Path2D(cloudPath(q.w, q.w * .42)); });
  return { layer: 2, nodes: [Lv((ctx, pose) => { const t = (pose._t || 0) - at; if (t < 0 || t > 1.5) return; const ga = ctx.globalAlpha; for (const q of L) { const u = clamp(t / (1.1 * q.k), 0, 1), e = 1 - Math.pow(1 - u, 3); if (u >= 1) continue; ctx.save(); ctx.translate(x + q.d * q.v * e * s, y - q.u * e * s); const z = (.45 + .75 * e) * s; ctx.scale(z * q.d, z); ctx.globalAlpha = ga * Math.min(1, u * 10) * Math.pow(1 - u, .8) * .9; ctx.lineWidth = 7; ctx.strokeStyle = '#f6e3bd'; ctx.stroke(q.p); ctx.fillStyle = '#d9b487'; ctx.fill(q.p); ctx.lineWidth = 2.2; ctx.strokeStyle = '#6a4630'; ctx.stroke(q.p); ctx.restore(); } ctx.globalAlpha = ga; })] }; };

// light that wakes in the crack when the ring falls in: {x, y (fractions), at, w}; it rises, then stays and breathes
PROPS.crack_light = (o, S, P) => { const x = X(o, .6), y = Y(o, .89), at = o.at ?? 1, w = o.w ?? 190, R = mulberry(23), sp = Array.from({ length: 16 }, () => ({ x: (R() - .5) * 1.5 * w, v: 60 + R() * 110, o: R(), k: 1.5 + R() * 1.3, r: 1.8 + R() * 2.6 }));
  return { layer: 2, nodes: [Lv((ctx, pose) => { const t = (pose._t || 0) - at; if (t < 0) return; const k = Math.min(1, t / .45), e = k * k * (3 - 2 * k) * (.82 + .18 * Math.exp(-Math.max(0, t - .45) * 3) + .05 * Math.sin(t * 4)); ctx.save(); ctx.globalCompositeOperation = 'lighter';
    const h = 330 * (.35 + .65 * e), g = ctx.createLinearGradient(0, y, 0, y - h); g.addColorStop(0, `rgba(120,235,190,${.34 * e})`); g.addColorStop(.45, `rgba(120,220,170,${.12 * e})`); g.addColorStop(1, 'rgba(120,220,170,0)'); ctx.fillStyle = g; ctx.filter = 'blur(12px)'; ctx.beginPath(); ctx.moveTo(x - w * .72, y); ctx.lineTo(x - w * .98, y - h); ctx.lineTo(x + w * .98, y - h); ctx.lineTo(x + w * .72, y); ctx.closePath(); ctx.fill(); ctx.filter = 'none';
    ctx.translate(x, y); ctx.scale(1, .3); const q = ctx.createRadialGradient(0, 0, 0, 0, 0, w * 1.5); q.addColorStop(0, `rgba(170,255,214,${.55 * e})`); q.addColorStop(.5, `rgba(90,210,160,${.2 * e})`); q.addColorStop(1, 'rgba(90,210,160,0)'); ctx.fillStyle = q; ctx.fillRect(-w * 1.5, -w * 1.5, w * 3, w * 3); ctx.setTransform(ctx.getTransform().a, 0, 0, ctx.getTransform().a, ctx.getTransform().e, ctx.getTransform().f);
    for (const s of sp) { const u = ((t / s.k) + s.o) % 1; if (t < s.o * .5) continue; ctx.globalAlpha = e * Math.sin(Math.PI * u) * .9; ctx.fillStyle = '#ffe9a6'; ctx.beginPath(); ctx.arc(s.x + Math.sin(u * 5 + s.o * 9) * 10, -u * s.v * 1.9, s.r, 0, 7); ctx.fill(); } ctx.restore(); })] }; };

// ---------- acts: opts.act = {do, at, dur}; they take over the arm that holds something ----------
const smoother = u => { u = clamp(u, 0, 1); return u * u * u * (u * (u * 6 - 15) + 10); };
const mix = (keys, t) => { // keys: [[t, {joint: value}] …]; every move eases in and out
  let i = 0; while (i < keys.length - 1 && t >= keys[i + 1][0]) i++; const a = keys[i], b = keys[Math.min(i + 1, keys.length - 1)], u = a === b ? 0 : smoother((t - a[0]) / (b[0] - a[0])), o = {}; for (const k in a[1]) o[k] = lerp(a[1][k], b[1][k] ?? a[1][k], u); return o; };
PS_HOOKS.idle.push((a, P, tau, add, sn, ch) => {
  const c = a.opts && a.opts.act || a.po && a.po.act; if (!c) return; const at = c.at ?? 1;
  if (c.do === 'plant') { // the mace comes off the shoulder, over and down in front; the hand rests on its end
    const q = mix([[0, { u: -19, f: -129, h: -77, to: 0 }], [at, { u: -19, f: -129, h: -77, to: 0 }], [at + .55, { u: -44, f: -62, h: -128, to: 3 }], [at + 1.05, { u: 12, f: -106, h: -183, to: 3 }], [at + 1.5, { u: 14, f: -108, h: -180, to: 0 }]], tau);
    P['r.fua'] = q.u; P['r.ffa'] = q.f; P['r.held'] = q.h - q.u - q.f; P['r.torso'] = (P['r.torso'] || 0) * .4 + q.to;
    const d = tau - at - 1.0; if (d > 0 && d < .5) ch.dy += 7 * Math.exp(-d * 9) * Math.sin(d * 26);
  }
  if (c.do === 'pound') { const d = (tau - at) / .8, k = d > 0 && d < 1 ? Math.sin(Math.PI * Math.pow(d, .7)) : 0; P['r.fua'] = (P['r.fua'] || 0) - 26 * k; P['r.ffa'] = (P['r.ffa'] || 0) - 14 * k; P['r.held'] = (P['r.held'] || 0) + 40 * k; }
  if (c.do === 'startle') { const d = tau - at; if (d > 0) { const e = smoother(d / .7), s = Math.exp(-Math.max(0, d - .1) * 2.2); add('m.head', -20 * smoother(d / .3) * s); ch.x -= (c.back ?? 26) * e; add('r.torso', -7 * smoother(d / .35) * Math.exp(-Math.max(0, d - .5) * 2)); add('m.fnu', -22 * Math.sin(Math.PI * clamp(d / .7, 0, 1))); add('m.fnl', 26 * Math.sin(Math.PI * clamp(d / .7, 0, 1))); } }
  if (c.do === 'pranam') { P['r.head'] = (P['r.head'] || 0) + 8; P['r.fua'] = -40; P['r.ffa'] = -104; P['r.bua'] = -34; P['r.bfa'] = -106; }
});
