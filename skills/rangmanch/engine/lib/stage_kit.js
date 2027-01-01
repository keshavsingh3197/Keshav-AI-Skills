// STAGE KIT: shared pieces for the 9:16 premium stages (show_han_v.js, bhakti4.js): the carved stage lip, skies,
// gradients, the dressed elephant, river/sun/cloud/hill builders, a hanging name plate, and the stagger / charge / boat acts.
// Loads after show_court.js and before show_han_v.js.
'use strict';
Object.assign(SKIES, {
  toofan: { top: '#0b1c34', mid: '#24506c', hor: '#5b8f98', bot: '#050b14', glow: '#7fb0b8', ga: .3, gr: .6, gy: .5, stars: 0, haze: '#14283a' },
  shivir: { top: '#2a0f12', mid: '#6a2620', hor: '#c06a34', bot: '#1a0a0a', glow: '#ffcf7e', ga: .5, gr: .5, gy: .45, stars: 0, haze: '#3a1c14' } });
Object.assign(CLOTH, { royal_blue: ['#234a8c', '#f0c86a', '#14305f'], royal_red: ['#a3302a', '#f3cd7a', '#701c1c'], war_red: ['#a92f26', '#f3cd7a', '#701a18'], tent_red: ['#a63a30', '#d9774c', '#7a2422'] });
lg('wRiver', [[0, '#ffc06a'], [.22, '#d9745a'], [.5, '#4d6f86'], [1, '#1d3f5e']]); lg('wBankL', [[0, '#8a5a3a'], [1, '#3c2226']]); lg('wBankR', [[0, '#94623a'], [1, '#402426']]);
lg('wHillA', [[0, '#a8566a'], [1, '#7a3a58']]); lg('wHillB', [[0, '#7c3f5e'], [1, '#52294a']]); lg('wHillC', [[0, '#5a3048'], [1, '#38203a']]);
lg('wSea1', [[0, '#3f7f8c'], [1, '#17394e']]); lg('wSea2', [[0, '#2c6276'], [1, '#102c40']]); lg('wSea3', [[0, '#1f4a60'], [1, '#0a1e2e']]); lg('wCream', [[0, '#fbeccb'], [1, '#d9b98a']]);
lg('wWood', [[0, '#a8683a'], [.5, '#7a4526'], [1, '#48261a']]); rg('wSun', [[0, '#fffbe0'], [.45, '#ffe08a'], [1, '#ff9c44']], .5, .5, .5);

// ---------- the elephant in full dress ----------
const _elB = ANIMALS.elephant.build;
ANIMALS.elephant.build = (p, o = {}) => {
  if (o.rich === false) return _elB(p, o);
  const b = _elB(p, { tone: 'dark', color: 'royal_red', pattern: 'buti', ...o }), W0 = 'M-206,-150 C-110,-182 60,-186 166,-154 C178,-90 178,-10 168,66 C60,86 -110,86 -212,66 C-218,-10 -214,-90 -206,-150 Z';
  let fr = ''; for (let x = -202; x <= 156; x += 22) { const y = 66 + 16 * Math.sin(Math.PI * (x + 212) / 380); fr += `<path d="M${x},${r1(y)} v14" stroke="#5f3e12" stroke-width="3"/><path d="M${x - 7},${r1(y + 12)} h14 l-3,18 h-8 Z" fill="url(#goldV)" stroke="#3b2608" stroke-width="1.2"/>`; }
  const cloth = fr + piece(W0, fabric('buti', o.color || 'royal_red'), { cw: 7, trim: '#1c3a74', tw: 60, extra: `<path d="M-176,-126 C-90,-152 50,-154 134,-130 C143,-80 143,-20 136,34 C40,50 -90,50 -180,34 C-186,-20 -184,-80 -176,-126 Z" fill="none" stroke="url(#goldV)" stroke-width="8"/>` + pearls(quad([-194, 50], [-20, 76], [152, 50], 26), 4.6) + pearls(quad([-190, -138], [-20, -172], [150, -140], 26), 4) }) + `<path d="${W0}" fill="none" stroke="url(#goldV)" stroke-width="7"/>` + sunMark(-24, -46, 58) + lotusTile(-134, -40, 24, '#e0a848') + gem(-134, -40, 7) + lotusTile(92, -40, 24, '#e0a848') + gem(92, -40, 7, 1);
  b.main.splice(2, 0, A(cloth));
  const find = (q, nm) => { if (!q) return null; if (q.k === 'J' && q.name === nm) return q; for (const c of q.kids || []) { const r = find(c, nm); if (r) return r; } return null; };
  let hd = null; for (const q of b.main) hd = hd || find(q, p + 'head');
  if (hd && hd.kids[0] && hd.kids[0].k === 'T') { const k = hd.kids[0].kids, ear = k.findIndex(q => q && q.k === 'J' && q.name === p + 'ear');
    const plate = piece('M54,-120 C90,-122 122,-100 132,-62 C138,-28 134,10 124,50 L96,54 C100,20 98,-10 90,-38 C82,-68 70,-96 54,-120 Z', GOLD, { cw: 4, extra: '<path d="M66,-112 C96,-104 116,-82 122,-52 C126,-20 124,12 116,46" fill="none" stroke="#8a2f24" stroke-width="3"/>' + [[88, -92, 7, 0], [108, -62, 9, 1], [114, -26, 7, 0], [112, 10, 6, 1]].map(q => gem(...q)).join('') }) + flowers(quad([30, -118], [0, -40], [30, 86], 15), 9, GARL.marigold);
    k.splice(ear < 0 ? k.length : ear, 0, A(plate));
    const e = ear >= 0 ? k[ear + 1] : null; if (e && e.kids[0] && e.kids[0].k === 'T') e.kids[0].kids.push(A(`<g fill="none" stroke="#f0b8a0" stroke-width="3.4" opacity=".85"><path d="M-14,-66 C-48,-48 -60,6 -42,62"/></g>` + [[-40, -34], [-50, 4], [-42, 40]].map(([x, y]) => lotusTile(x, y, 9, '#e88a72')).join(''))); }
  return b;
};

// ---------- small builders ----------
const hills = (y, amp, f, ph, fill, card, x0 = -190, x1 = 2110) => { let d = `M${x0},1000 L${x0},${y}`; for (let x = x0; x <= x1; x += 46) d += ` L${x},${r1(y - amp * (.5 + .5 * Math.sin(x * f + ph)) - amp * .35 * Math.sin(x * f * 2.7 + ph * 2))}`; return piece(d + ` L${x1},1000 Z`, fill, { card, cw: 5 }); };
const tuft = (x, y, s, c) => `<path d="M${pt(x - 16 * s, y)} C${pt(x - 18 * s, y - 20 * s)} ${pt(x - 24 * s, y - 34 * s)} ${pt(x - 30 * s, y - 44 * s)} C${pt(x - 12 * s, y - 36 * s)} ${pt(x - 8 * s, y - 22 * s)} ${pt(x - 5 * s, y - 14 * s)} C${pt(x - 5 * s, y - 40 * s)} ${pt(x, y - 56 * s)} ${pt(x + 6 * s, y - 68 * s)} C${pt(x + 8 * s, y - 44 * s)} ${pt(x + 7 * s, y - 26 * s)} ${pt(x + 7 * s, y - 14 * s)} C${pt(x + 12 * s, y - 28 * s)} ${pt(x + 20 * s, y - 36 * s)} ${pt(x + 32 * s, y - 40 * s)} C${pt(x + 24 * s, y - 24 * s)} ${pt(x + 18 * s, y - 10 * s)} ${pt(x + 16 * s, y)} Z" fill="${c}" stroke="#e8c98a" stroke-width="2"/>`;
// little curled waves, drawn once and tiled
const curl = (x, y, s, c, r) => `<path d="M${pt(x, y)} C${pt(x + 10 * s, y - 26 * s)} ${pt(x + 44 * s, y - 32 * s)} ${pt(x + 52 * s, y - 10 * s)} C${pt(x + 54 * s, y + 4 * s)} ${pt(x + 38 * s, y + 8 * s)} ${pt(x + 34 * s, y - 4 * s)}" fill="none" stroke="${c}" stroke-width="${r}" stroke-linecap="round"/>`;
lg('wDawn', [[0, '#5a3a7a'], [.45, '#e8806a'], [.75, '#ffc46a'], [1, '#ffd98a']]);

// ---------- the 9:16 stage front ----------
const lipV = (P, tint = '#8e3a34', card = '#e8b45c') => {
  const lamps = [110, 325, 540, 755, 970];
  const art = piece(RR(-60, 1420, 1140, 1990), 'url(#sLip)', { card, cw: 6, extra: petals(-60, 1140, 1423, 36, 18, tint) }) + moulding(-60, 1140, 1606, 34)
    + lamps.map(x => piece(foil(x, 74, 1836, 1716, 66, 5), 'url(#goldV)', { cw: 4 }) + `<path d="${foil(x, 60, 1830, 1720, 56, 5)}" fill="#1c0a10" stroke="#5a2a14" stroke-width="3"/>` + piece(`M${x - 34},1786 C${x - 28},1812 ${x + 28},1812 ${x + 34},1786 Z`, GOLD, { cw: 3 })).join('')
    + [2, 3, 4, 5].map(i => lotusTile(217.5 + (i - 2) * 215, 1760, 22, '#e0a848')).join('') + moulding(-60, 1140, 1846, 30);
  return { nodes: [A(fx(art)), liveGlow(540, 1770, 620, '#ff9a3c', .3, P, P + 'lipg'), ...lamps.map((x, i) => flame(x, 1788, .6, P, 'lf' + i))], anim: (t, p) => { p[P + 'lipg'] = 1 + .07 * Math.sin(t * 3.1); lamps.forEach((_, i) => { p[P + 'lf' + i] = flick('', '', t + i * .7, i); }); } };
};
lg('wRiverV', [[0, '#ffb866'], [.3, '#d9745a'], [.6, '#4d6f86'], [1, '#1d3f5e']]);

// ---------- a boat that rocks on the water (act "boat") ----------
const BOATV = { s: .8, dx: -212, dy: 445 };
const boatAt = t => ({ x: -46 + 92 * smoother(t / 4.2), y: 9 * Math.sin(t * 1.9) + 4 * Math.sin(t * 3.1 + 1), a: 2.1 * Math.sin(t * 1.55 + .4) });
PS_HOOKS.idle.push((a, P, tau, add, sn, ch) => { const c = a.opts && a.opts.act; if (!c || c.do !== 'boat') return; const b = boatAt(tau), r = b.a * Math.PI / 180, v = W < 1200, k = v ? BOATV.s : 1, dx = a.x - (v ? 900 * BOATV.s + BOATV.dx : 900); ch.x += b.x * k; ch.dy += (b.y * k + dx * Math.sin(r)) / a.scale; ch.rot += b.a; });

Object.assign(SKIES, {
  subah: { top: '#1c4a5c', mid: '#6fa396', hor: '#ffd890', bot: '#2a1c18', glow: '#fff0b8', ga: .5, gr: .5, gy: .34, stars: 0, haze: '#7a8a70' },
  maidan: { top: '#6a1424', mid: '#dc5a30', hor: '#ffd07a', bot: '#2a0e10', glow: '#ffcf7e', ga: .5, gr: .6, gy: .4, stars: 0, haze: '#b0502e' },
  sanjh: { top: '#171433', mid: '#4b2a58', hor: '#d9623f', bot: '#140a14', glow: '#ff9d5a', ga: .55, gr: .5, gy: .45, stars: 40, haze: '#4a2a44' },
  naya_din: { top: '#15586a', mid: '#58b0a8', hor: '#ffe3a0', bot: '#22201c', glow: '#fff3c4', ga: .55, gr: .55, gy: .3, stars: 0, haze: '#8ab0a0' } });
lg('wRiverM', [[0, '#ffe2a0'], [.25, '#7fb8a8'], [.6, '#3a8290'], [1, '#1c4f66']]); lg('wSand', [[0, '#d9a86a'], [1, '#7a4a34']]); lg('wRed', [[0, '#a8502e'], [1, '#4a1c1a']]); lg('wDusk', [[0, '#5a2f3c'], [1, '#22121c']]);
lg('wSnow', [[0, '#fdf6e4'], [1, '#b9cfd0']]); lg('wPeak', [[0, '#5f8f94'], [1, '#3d6a76']]); lg('wPeak2', [[0, '#7fae9c'], [1, '#5a8c84']]); def('wDustV', '<linearGradient id="wDustV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc890" stop-opacity="0"/><stop offset=".7" stop-color="#ffc890" stop-opacity=".42"/><stop offset="1" stop-color="#ffc890" stop-opacity=".55"/></linearGradient>');
lg('wDay', [[0, '#3a4f8c'], [.4, '#e8806a'], [.72, '#ffc46a'], [1, '#ffe08f']]);
const bigSun = (x, y, r, n = 40, long = 1.62, c = ['#ffd27a', '#ff9a4c']) => { let s = ''; for (let i = 0; i < n; i++) s += `<path transform="translate(${x},${y}) rotate(${i * 360 / n})" d="M${r1(-r * .046)},${r1(-r * 1.08)} L0,${r1(-r * (i % 2 ? long : 1 + (long - 1) * .66))} L${r1(r * .046)},${r1(-r * 1.08)} Z" fill="${c[i % 2]}" opacity=".85"/>`;
  return s + piece(ell(x, y, r, r), 'url(#wSun)', { card: '#fff4cf', cw: 7, extra: `<circle cx="${x}" cy="${y}" r="${r1(r * .91)}" fill="none" stroke="#e8813a" stroke-width="5"/><circle cx="${x}" cy="${y}" r="${r1(r * .84)}" fill="none" stroke="#fff8e0" stroke-width="${r1(r * .03)}" stroke-dasharray="0.1 ${r1(r * .088)}" stroke-linecap="round"/>` }); };
const WCURL = new Path2D('M0,0 C10,-26 44,-32 52,-10 C54,4 38,8 34,-4');
const riverV = (clipD, rows, x0, x1, c = ['#143048', '#ffe2b0'], sx = null) => { const clip = new Path2D(clipD); return Lv((ctx, pose) => { const t = pose._t || 0; ctx.save(); ctx.clip(clip); ctx.lineCap = 'round'; const ga = ctx.globalAlpha;
  for (const w of rows) { const st = 74 * w.s, off = ((t * w.v) % st + st) % st; for (let x = x0 - st + off; x < x1; x += st) { ctx.save(); ctx.translate(x, w.y + 3 * Math.sin(t * 1.5 + x * .02)); ctx.scale(w.s, w.s); ctx.globalAlpha = ga * w.a; ctx.strokeStyle = c[0]; ctx.lineWidth = 8; ctx.stroke(WCURL); ctx.strokeStyle = c[1]; ctx.lineWidth = 4; ctx.stroke(WCURL); ctx.restore(); } }
  if (sx) { ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 24; i++) { const y = sx[1] + i * 15, w = (50 + i * 7) * (.65 + .35 * Math.sin(t * 2.2 + i * 1.7)); ctx.globalAlpha = ga * .2; ctx.fillStyle = '#ffdf9a'; ctx.beginPath(); ctx.ellipse(sx[0] + 8 * Math.sin(t * 1.3 + i), y, w, 3.6, 0, 0, 7); ctx.fill(); } } ctx.restore(); }); };
const hillsB = (y, amp, f, ph, fill, card, x0 = -60, x1 = 1140, base = 1300) => { let d = `M${x0},${base} L${x0},${y}`; for (let x = x0; x <= x1 + 40; x += 40) d += ` L${x},${r1(y - amp * (.5 + .5 * Math.sin(x * f + ph)) - amp * .35 * Math.sin(x * f * 2.7 + ph * 2))}`; return piece(d + ` L${x1 + 40},${base} Z`, fill, { card, cw: 5 }); };
const cloudV = (x, y, s, c, card = '#fff0cc') => piece(`M${pt(x - 150 * s, y)} C${pt(x - 160 * s, y - 34 * s)} ${pt(x - 100 * s, y - 50 * s)} ${pt(x - 80 * s, y - 30 * s)} C${pt(x - 60 * s, y - 72 * s)} ${pt(x + 10 * s, y - 72 * s)} ${pt(x + 20 * s, y - 36 * s)} C${pt(x + 50 * s, y - 60 * s)} ${pt(x + 100 * s, y - 40 * s)} ${pt(x + 96 * s, y - 16 * s)} C${pt(x + 130 * s, y - 26 * s)} ${pt(x + 160 * s, y - 8 * s)} ${pt(x + 150 * s, y)} Z`, c, { card, cw: 4 });
const peak = (x, y, w, h, c) => piece(`M${pt(x - w / 2, y)} L${pt(x - w * .2, y - h * .62)} L${pt(x - w * .12, y - h * .56)} L${pt(x, y - h)} L${pt(x + w * .14, y - h * .66)} L${pt(x + w * .2, y - h * .7)} L${pt(x + w / 2, y)} Z`, c, { card: '#fff0cc', cw: 5, extra: `<path d="M${pt(x, y - h)} L${pt(x - w * .1, y - h * .62)} L${pt(x - w * .055, y - h * .67)} L${pt(x - w * .01, y - h * .55)} L${pt(x + w * .04, y - h * .68)} L${pt(x + w * .1, y - h * .6)} L${pt(x + w * .125, y - h * .69)} Z" fill="url(#wSnow)" stroke="#4a6a72" stroke-width="2"/>` });
// a small plate on strings, for a place and a year
PROPS.nameplate = (o, S, P) => { const x = X(o, .24), y = Y(o, .1), w = o.w ?? 400, h = 122, at = o.at ?? .2;
  const art = `<path d="M${x - w * .34},-300 V${y - h / 2} M${x + w * .34},-300 V${y - h / 2}" stroke="#e8d4a6" stroke-width="2.4"/>` + fx(piece(RR(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 16), '#161a24', { card: '#e8d6aa', cw: 8, extra: `<rect x="${x - w / 2 + 13}" y="${y - h / 2 + 13}" width="${w - 26}" height="${h - 26}" rx="9" fill="none" stroke="url(#goldV)" stroke-width="3"/>` }));
  return { layer: 'plate', nodes: [J(P + 'np', x, -300, 0, [A(art), Lv(ctx => { ctx.save(); const g = ctx.createLinearGradient(0, y - 40, 0, y + 40); g.addColorStop(0, '#ffe2a0'); g.addColorStop(1, '#d09a40'); ctx.fillStyle = g; drawSmallCaps(ctx, o.text || '', x, y + 2, 50, { align: 'center', spacing: 4 }); ctx.fillStyle = '#eadbb7'; drawSmallCaps(ctx, o.sub || '', x, y + 40, 29, { align: 'center', spacing: 4 }); ctx.restore(); })])],
    anim: (t, p) => { const u = clamp((t - at) / .9, 0, 1); p[P + 'np'] = { a: 1.3 * Math.sin(t * 1.8) + (1 - u) * 3, x: 0, y: -(1 - easeBack(u)) * 420 }; } }; };
PS_HOOKS.idle.push((a, P, tau) => { const c = a.opts && a.opts.act || a.po && a.po.act; if (!c || c.do !== 'stagger') return; const q = 1 - smoother((tau - (c.at ?? 2)) / 1.0), s = Math.sin(tau * 2.1) * 2.4 * q, k = (n, v) => { P['r.' + n] = (P['r.' + n] || 0) + v; };
  k('torso', 17 * q + s - 2 * (1 - q)); k('head', 15 * q - 5 * (1 - q)); k('fua', -46 * q); k('ffa', -8 * q); k('held', 54 * q); k('bua', 26 * q); k('bfa', -52 * q); });
// the sword arm goes out in front, clear of the face, and cuts once at `cut`
PS_HOOKS.idle.push((a, P, tau) => { const c = a.opts && a.opts.act; if (!c || c.do !== 'charge') return; const u = smoother((tau - (c.at ?? .1)) / .9), d = (tau - (c.cut ?? 2.2)) / 1.35, h = d > 0 && d < 1 ? (d < .42 ? smoother(d / .42) : smoother((1 - d) / .58)) : 0, m = (n, v) => { P['r.' + n] = lerp(P['r.' + n] || 0, v, u); };
  m('fua', -96 + 20 * h); m('ffa', -10 + 4 * h); m('held', -24 + 52 * h); });
