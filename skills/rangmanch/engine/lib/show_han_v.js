// The Hanuman film in 9:16 (pixels of a 1080 x 1920 frame; picture 80..1420, captions on the lip). Loads after show_war_v2.js.
// dwar_v = Ram's door (time: 'raat' | 'moon' | 'sun') · kaavad_v = the folk-tale box · ayodhya_v = the city (time) · sabha_v = Ram's hall
// patal_v = the way down · vasuki_v = Vasuki shows the thali · rings_v = the heap up close · yug_v = the wheel of the four ages
'use strict';
{
  Object.assign(SKIES, {
    bhor: { top: '#27508a', mid: '#e08a6c', hor: '#ffdf98', bot: '#2a1816', glow: '#fff3c4', ga: .55, gr: .6, gy: .36, stars: 0, haze: '#a8705c' },
    chandni: { top: '#0a1338', mid: '#26397a', hor: '#7f78a8', bot: '#120e18', glow: '#dfe8ff', ga: .5, gr: .55, gy: .32, stars: 210, haze: '#262f5c' },
    naglok: { top: '#04191c', mid: '#0e4a4a', hor: '#3f9f86', bot: '#04100f', glow: '#c8ffe0', ga: .5, gr: .6, gy: .4, stars: 0, haze: '#1a5650' } });
  Object.assign(CLOTH, { nag: ['#1f6f78', '#8fe0cc', '#0f3a46'], nagk: ['#173f5c', '#7fb8d8', '#0c2438'], kaav: ['#8e2630', '#e8b45c', '#541420'], kaav2: ['#1f5a62', '#f0c878', '#123a42'], night_c: ['#161d48', '#5a63a8', '#0c1130'] });
  lg('hTowA', [[0, '#3f9a86'], [1, '#14464a']]); lg('hTowB', [[0, '#2a7270'], [1, '#0e3338']]);
  lg('hRockA', [[0, '#1d5a56'], [1, '#0c2c2e']]); lg('hRockB', [[0, '#143f40'], [1, '#081f22']]); lg('hRockC', [[0, '#0f2e30'], [1, '#051416']]);
  lg('hEarth', [[0, '#6a2f2a'], [.3, '#4a2230'], [.6, '#1c3f44'], [1, '#0c2c2e']]); lg('hEarthB', [[0, '#8a4632'], [.3, '#5e2c34'], [.6, '#235454'], [1, '#10393a']]);
  lg('hWet', [[0, '#1c5a54'], [1, '#07191b']]); lg('hTowS', [[0, '#a8607a'], [1, '#6a3a66']]); lg('hTowS2', [[0, '#c97a70'], [1, '#8a4a5e']]);
  lg('hWallS', [[0, '#eaa274'], [1, '#9a4c42']]); lg('hWallN', [[0, '#7a5078'], [1, '#3c2a50']]); lg('hSarN', [[0, '#8f8ac0'], [.4, '#3a4a86'], [1, '#141d48']]); lg('hSarS', [[0, '#ffd592'], [.22, '#d99a84'], [.55, '#4f8296'], [1, '#1f4f6e']]);
  rg('hEm', [[0, '#f4ffe2'], [.35, '#b8f5c8'], [.75, '#4fbf98'], [1, '#2a8a78']], .5, .5, .5); rg('hMoon', [[0, '#fffdf0'], [.6, '#f6edd0'], [1, '#d8caa8']], .42, .4, .62);
  const TEAL = '#8fd8bc', GC = '#e8c47a';

  // a big moon with a quiet ring of beads (night twin of bigSun)
  const bigMoon = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r * 1.62}" fill="#cfd8ff" opacity=".07"/><circle cx="${x}" cy="${y}" r="${r * 1.32}" fill="#dfe6ff" opacity=".1"/>` + Array.from({ length: 48 }, (_, i) => `<circle cx="${r1(x + r * 1.2 * Math.cos(i * Math.PI / 24))}" cy="${r1(y + r * 1.2 * Math.sin(i * Math.PI / 24))}" r="${i % 2 ? 3 : 5}" fill="#f3ecd0" opacity=".75"/>`).join('') +
    piece(ell(x, y, r, r), 'url(#hMoon)', { card: '#fffdf2', cw: 7, extra: [[-.34, -.3, .2], [.28, .22, .26], [.2, -.4, .1], [-.2, .42, .13], [-.55, .2, .08]].map(([a, b, c]) => `<circle cx="${r1(x + a * r)}" cy="${r1(y + b * r)}" r="${r1(c * r)}" fill="#cbb98e" opacity=".38"/>`).join('') });
  const disc = (time, x, y, r) => time === 'sun' ? bigSun(x, y, r, 44, 1.62) : time === 'moon' ? bigMoon(x, y, r) : '';
  // naga light: an emerald disc, the sign of the world below
  const emerald = (x, y, r, n = 36) => { let s = ''; for (let i = 0; i < n; i++) s += `<path transform="translate(${x},${y}) rotate(${i * 360 / n})" d="M${r1(-r * .05)},${r1(-r * 1.08)} L0,${r1(-r * (i % 2 ? 1.5 : 1.3))} L${r1(r * .05)},${r1(-r * 1.08)} Z" fill="${i % 2 ? '#9fe8c4' : '#4fae94'}" opacity=".6"/>`;
    return s + piece(ell(x, y, r, r), 'url(#hEm)', { card: '#eafff0', cw: 7, extra: `<circle cx="${x}" cy="${y}" r="${r1(r * .9)}" fill="none" stroke="#1f7a6c" stroke-width="5"/><circle cx="${x}" cy="${y}" r="${r1(r * .82)}" fill="none" stroke="#f4ffe8" stroke-width="${r1(r * .03)}" stroke-dasharray="0.1 ${r1(r * .088)}" stroke-linecap="round"/>` }); };
  // a sheet of rock with an opening: stone teeth above, straight sides below
  const rockSheet = (rnd, cx, hw, top, teeth, len, fill, card, yb = 1470, line = '#00000040') => { const L = [], R = [], Q = []; const n = 7;
    for (let i = 0; i <= n; i++) { const f = i / n, y = yb - f * (yb - top - 230), b = hw * (1.04 - .1 * Math.sin(f * 2.6)); L.push([cx - b + (rnd() - .5) * 44, y]); R.push([cx + b + (rnd() - .5) * 44, y]); }
    for (let i = 1; i < teeth * 2; i++) { const f = i / (teeth * 2), arc = top + 200 * Math.pow(2 * Math.abs(f - .5), 2.4); Q.push([cx - hw * .94 + 1.88 * hw * f + (rnd() - .5) * 12, i % 2 ? arc + len * (.5 + rnd() * .7) * (.55 + Math.abs(f - .5)) : arc]); }
    const hole = [...L, ...Q, ...R.reverse()].reverse(), d = `M-80,-60 L1160,-60 L1160,${yb + 40} L-80,${yb + 40} Z M` + hole.map(q => pt(q[0], q[1])).join(' L') + ' Z';
    let st = ''; for (let i = 0; i < 13; i++) { const y = -20 + i * 118 + rnd() * 40; st += `<path d="M-80,${r1(y)} C180,${r1(y + 40)} 360,${r1(y - 34)} 540,${r1(y + 8)} C720,${r1(y + 46)} 900,${r1(y - 30)} 1160,${r1(y + 14)}" fill="none" stroke="${line}" stroke-width="3.4"/>`; }
    return piece(d, fill, { card, cw: 6, shs: 2.2, sho: .6, extra: clipIn(d, st) }); };
  const GEMC = [['#2f9c86', '#58c8a8', '#1f7a6c'], ['#b0303a', '#d8545a', '#84202c'], ['#c98a2a', '#eab04a', '#9a6418'], ['#3a5fae', '#6a92dc', '#28427e']];
  // the far city of the nagas: ribbed towers with lit windows
  const nagCity = (yb, k = 1, list = [[120, 130, 330], [960, 130, 340], [250, 150, 440], [830, 150, 430], [400, 160, 560], [680, 160, 550], [540, 190, 700]]) => list.map(([x, w, h], i) => spire(x, yb, w, h * k, i % 2 ? 'url(#hTowB)' : 'url(#hTowA)', '#bfeed4', { flag: i > 3 ? (i % 2 ? 1 : -1) : 0, win: [[.08, -.2], [.08, .2], [.26, 0], [.44, 0]] })).join('');
  const wetFloor = (y, x = 540) => piece(`M-80,${y + 8} C240,${y - 10} 840,${y - 10} 1160,${y + 8} L1160,1480 L-80,1480 Z`, 'url(#hWet)', { card: TEAL, cw: 6, extra: Array.from({ length: 7 }, (_, i) => `<path d="${ell(x, y + 26 + i * 34, 150 + i * 84, 11 + i * 3)}" fill="none" stroke="#a8f0d4" stroke-width="2.4" opacity="${r1((.4 - i * .045) * 100) / 100}"/>`).join('') });
  const gemsAt = (rnd, L) => L.map(([x, y, k, c, n]) => crystals(x, y, k, GEMC[c], rnd, n || 5)).join('');
  const glowPts = (P, L, tag = 'gm') => ({ n: L.map(([x, y, r, c], i) => liveGlow(x, y, r, c, .34, P, P + tag + (i % 3))), run: (t, p) => { for (let i = 0; i < 3; i++) p[P + tag + i] = 1 + .09 * Math.sin(t * (1.6 + i * .37) + i * 2); } });
  // slow gold dust
  const motes = (n, seed, box, col = '#d8ffe8', up = 1) => { const R = mulberry(seed), L = Array.from({ length: n }, () => ({ x: lerp(box[0], box[2], R()), y: R(), v: .03 + R() * .04, a: 10 + R() * 26, f: .4 + R() * .6, ph: R() * 6.28, r: 1.6 + R() * 2.8 })); return Lv((ctx, pose) => { const t = pose._t || 0, ga = ctx.globalAlpha; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = col; for (const q of L) { let u = (q.y + t * q.v) % 1; if (up > 0) u = 1 - u; ctx.globalAlpha = ga * .75 * Math.sin(Math.PI * u) * (.6 + .4 * Math.sin(t * 2 + q.ph)); ctx.beginPath(); ctx.arc(q.x + q.a * Math.sin(q.f * t + q.ph), lerp(box[1], box[3], u), q.r, 0, 7); ctx.fill(); } ctx.restore(); }); };

  PS_HOOKS.idle.push((a, P, tau) => { const c = a.opts && a.opts.act; if (!c || (c.do !== 'show' && c.do !== 'bless')) return; const k = smoother((tau - (c.at || 0)) / (c.dur || 1)), to = c.do === 'show' ? [-50, -10] : [-54, -88], f0 = P['r.fua'] || 0, f1 = P['r.ffa'] || 0; P['r.fua'] = lerp(f0, to[0] + 1.6 * Math.sin(tau * 1.5), k); P['r.ffa'] = lerp(f1, to[1] + 1.2 * Math.sin(tau * 1.5 + .6), k); P['r.head'] = (P['r.head'] || 0) + (c.do === 'show' ? 9 : 6) * k; });

  // ---------- 1, 4, 11: Ram's door ----------
  // Z = how near; gy = where the door stands; time = raat (no moon) | moon | sun
  const dwar0 = _dwar;
  PROPS.dwar_v = (o, S, P, rnd) => {
    const r = dwar0({ ...o, x: .5, lamps: false, name: o.name }, S, P, rnd), Z = o.Z ?? 1.17, gy = o.gy ?? 1236, tx = o.tx ?? 540, lip = lipV(P), sun = o.time === 'sun', f = n => T(tx - 960 * Z, gy - 880 * Z, n, Z), e1 = r.extra[0];
    const nodes = r.nodes.slice(1); if (sun) nodes.splice(1, 1); // in daylight the wings are not dimmed
    const dx = tx, dy = o.dy ?? 372, dr = o.dr ?? 214;
    const tow = sun ? [['url(#hTowS)', '#ffd9a8'], ['url(#hTowS2)', '#ffe6b8']] : [['url(#sTowerA)', '#8b93cc'], ['url(#sTowerB)', '#b7a4d6']];
    const far = disc(o.time, dx, dy, dr) + (sun ? cloudV(170, 250, 1.15, '#f3b48e', '#fff0cc') + cloudV(930, 210, 1.05, '#f7c49a', '#fff0cc') : '') + [[60, 150, 620, 0], [1022, 150, 640, 0], [190, 120, 520, 1], [900, 120, 500, 1]].map(([x, w, h, k]) => spire(x, gy - 230, w, h, tow[k][0], tow[k][1], { flag: x < 540 ? 1 : -1 })).join('');
    e1.nodes = [f(e1.nodes)];
    return { layer: 0, static: true, ground: true, nodes: [A(fx(far)), f(nodes)], extra: [
      { layer: 1, ground: true, fore: true, nodes: [...e1.nodes, ...(o.time ? [liveGlow(dx, dy, dr * 2.1, sun ? '#ffd98a' : '#cfdcff', sun ? .34 : .22, P, P + 'sg')] : [])], anim: (t, p) => { e1.anim(t, p); p[P + 'sg'] = 1 + .04 * Math.sin(t * 1.4); } },
      { layer: 3, nodes: [petalFall(o.petals ?? 16, 57, [-20, 60, 1100, 1400], ['#f0912a', '#e0653a', '#f7b9b0', '#f7a93c'])] }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
  };

  // ---------- 2: a kaavad, the painted box a village storyteller opens ----------
  PROPS.kaavad_v = (o, S, P, rnd) => {
    const lip = lipV(P), F = 1290, cx = 540, W2 = 262, top = 470, at = o.at ?? .5;
    const wall = piece(RR(-80, 60, 1160, 1440), '#171b40', { card: false, sh: false, extra: `<rect x="-80" y="60" width="1240" height="1380" fill="${fabric('buti', 'night_c')}" opacity=".75"/><ellipse cx="540" cy="800" rx="620" ry="700" fill="#ffb75a" opacity=".16" filter="url(#soft20)"/>` });
    const drape = (x, d) => piece(`M${x},80 C${x + d * 150},330 ${x + d * 170},640 ${x + d * 40},900 C${x + d * 90},1060 ${x + d * 80},1240 ${x + d * 96},${F + 60} L${x - d * 80},${F + 60} L${x - d * 80},80 Z`, 'url(#sRed)', { cw: 7, card: '#f3cd7a', trim: '#f3cd7a', tw: 12, extra: `<path d="M${x + d * 30},80 C${x + d * 100},360 ${x + d * 90},660 ${x + d * 4},900 C${x + d * 44},1060 ${x + d * 26},1240 ${x + d * 40},${F + 60} M${x + d * 80},80 C${x + d * 140},360 ${x + d * 130},640 ${x + d * 22},890" fill="none" stroke="#3a0c10" stroke-width="6" opacity=".55"/>` }) + piece(RR(Math.min(x - d * 80, x + d * 62), 882, Math.max(x - d * 80, x + d * 62), 916, 8), GOLD, { cw: 4 });
    const floor = piece(RR(-80, F, 1160, 1480), 'url(#sPol)', { card: false, sh: false }) + piece(`M40,${F + 26} L1040,${F + 26} L1140,1420 L-60,1420 Z`, fabric('lozenge', 'mac_red'), { cw: 6, trim: '#1f5a62', tw: 30, extra: `<path d="M84,${F + 44} L996,${F + 44} L1070,1404 L10,1404 Z" fill="none" stroke="#f3cd7a" stroke-width="5"/>` }) + `<path d="M-80,${F} H1160" stroke="#f3cd7a" stroke-width="5"/>`;
    // the middle: a lit niche with its own small sun
    const op = foil(cx, W2 - 44, F - 60, top + 322, 206, 11);
    let niche = `<rect x="${cx - W2}" y="${top}" width="${2 * W2}" height="${F - top}" fill="#7a2420"/><rect x="${cx - W2}" y="${top}" width="${2 * W2}" height="${F - top}" fill="${fabric('buti', 'kaav')}" opacity=".7"/>` + bigSun(cx, 812, 168, 32, 1.36);
    const box = piece(RR(cx - W2, top, cx + W2, F - 26), 'url(#sGoldH)', { cw: 7, shs: 2.6, sho: .6, dots: '#fff0c4', trim: '#8e2630', tw: 26 }) + clipIn(op, niche) + `<path d="${op}" fill="none" stroke="#fff0c4" stroke-width="9"/><path d="${op}" fill="none" stroke="#6a1a1c" stroke-width="4"/>`;
    const base = piece(RR(cx - W2 - 46, F - 40, cx + W2 + 46, F + 12), 'url(#goldV)', { cw: 6, extra: rowOf(cx - W2 - 14, cx + W2 + 20, 44, x => lotusTile(x, F - 14, 13)) });
    const roof = piece(`M${cx - W2 - 40},${top + 8} C${cx - W2 + 10},${top - 60} ${cx - 130},${top - 80} ${cx - 104},${top - 160} C${cx - 70},${top - 236} ${cx - 26},${top - 250} ${cx},${top - 290} C${cx + 26},${top - 250} ${cx + 70},${top - 236} ${cx + 104},${top - 160} C${cx + 130},${top - 80} ${cx + W2 - 10},${top - 60} ${cx + W2 + 40},${top + 8} Z`, fabric('buti', 'kaav2'), { cw: 7, card: '#fbe3ac', trim: 'url(#goldV)', tw: 16, dots: '#fff0c4' }) + kalash(cx, top - 284, 1.5);
    // the two painted leaves: each has three small pictures of this very story
    const leaf = s => { const w = 214, x0 = cx + s * (W2 + 6), x1 = x0 + s * w, l = Math.min(x0, x1), rr = Math.max(x0, x1), m = (l + rr) / 2; let a = piece(`M${l},${top + 40} Q${m},${top - 26} ${rr},${top + 40} V${F - 26} H${l} Z`, fabric('buti', 'kaav2'), { cw: 6, trim: 'url(#goldV)', tw: 14, shs: 2 });
      const cell = (i, bg, art) => { const y0 = top + 66 + i * 236, d = foil(m, 80, y0 + 212, y0 + 92, 84, 7); a += piece(d, bg, { cw: 5, card: '#fbe3ac', extra: clipIn(d, art(m, y0 + 212)) }); };
      if (s < 0) { cell(0, '#a93a2e', (x, y) => sunMark(x, y - 96, 52)); cell(1, '#e8b45c', (x, y) => piece(foil(x, 40, y, y - 78, 46, 7), '#6a1a1c', { cw: 3 }) + piece(RR(x - 60, y - 10, x + 60, y), '#a93a2e', { cw: 3 })); cell(2, '#1d2f66', (x, y) => `<path d="M${x + 18},${y - 158} C${x - 66},${y - 130} ${x - 66},${y - 46} ${x + 18},${y - 18}" fill="none" stroke="#f3cd7a" stroke-width="9" stroke-linecap="round"/><path d="M${x + 18},${y - 158} V${y - 18}" stroke="#fff0c4" stroke-width="2.4"/><path d="M${x - 58},${y - 88} H${x + 54}" stroke="#fff0c4" stroke-width="5"/><path d="M${x + 66},${y - 88} l-22,-11 v22 Z" fill="#fff0c4"/>`); }
      else { cell(0, '#1d2f66', (x, y) => ringArt(x, y - 84, 40)); cell(1, '#1f6f64', (x, y) => `<path d="M${x - 50},${y - 24} C${x + 40},${y - 10} ${x + 46},${y - 62} ${x - 6},${y - 66} C${x - 50},${y - 70} ${x - 40},${y - 112} ${x},${y - 114}" fill="none" stroke="#f3cd7a" stroke-width="17" stroke-linecap="round"/><path d="M${x - 24},${y - 112} C${x - 34},${y - 150} ${x + 34},${y - 150} ${x + 24},${y - 112} Z" fill="#f3cd7a"/><circle cx="${x}" cy="${y - 128}" r="6" fill="#a93a2e"/>`); cell(2, '#a93a2e', (x, y) => [-38, 0, 38].map(d => `<path d="M${x},${y - 30} C${x + d * 1.5 - 24},${y - 76} ${x + d * 1.3},${y - 120} ${x + d * 1.5},${y - 132} C${x + d * 1.7 + 6},${y - 112} ${x + d * 1.5 + 24},${y - 76} ${x},${y - 30} Z" fill="${d ? '#f7b9b0' : '#fff0c4'}" stroke="#5a1c18" stroke-width="2.4"/>`).join('')); }
      return a; };
    return { layer: 0, static: true, ground: true, nodes: [A(wall), A(fx(drape(6, 1) + drape(1074, -1)))], extra: [
      { layer: 1, ground: true, fore: true, nodes: [A(floor), J(P + 'lf', cx - W2 - 2, 800, 0, [A(fx(leaf(-1)))]), J(P + 'rl', cx + W2 + 2, 800, 0, [A(fx(leaf(1)))]), A(fx(box + roof + base)), ...board(cx, top + 22, 400, 88, o.name || 'लोककथा', 62), liveGlow(cx, 830, 360, '#ffc46a', .34, P, P + 'G')],
        anim: (t, p) => { const u = smoother((t - at) / 1.25), k = .06 + .94 * u; p[P + 'lf'] = { a: 0, x: 0, y: 0, sx: k, sy: 1 }; p[P + 'rl'] = { a: 0, x: 0, y: 0, sx: k, sy: 1 }; p[P + 'G'] = .75 + .25 * u + .05 * Math.sin(t * 2.1); } },
      { layer: 3, nodes: [motes(26, 15, [120, 420, 960, 1300], '#ffe2a0')] }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
  };

  // ---------- 3: Ayodhya, the whole city above the Sarayu ----------
  PROPS.ayodhya_v = (o, S, P, rnd) => {
    const lip = lipV(P), sun = o.time === 'sun', F = 1010, sx = 560, sy = 470, r = 226, c1 = sun ? ['url(#hTowS)', '#ffd9a8'] : ['url(#sTowerA)', '#8b93cc'], c2 = sun ? ['url(#hTowS2)', '#ffe6b8'] : ['url(#sTowerB)', '#b7a4d6'];
    const back = disc(o.time, sx, sy, r) + (sun ? cloudV(150, 300, 1.2, '#f3b48e', '#fff0cc') + cloudV(960, 250, 1.1, '#f7c49a', '#fff0cc') : cloudV(150, 320, 1.2, '#3a4488', '#8b93cc') + cloudV(960, 268, 1.1, '#343d7c', '#8b93cc')) +
      [[90, 150, 520], [990, 150, 540], [230, 130, 420], [870, 130, 430]].map(([x, w, h], i) => spire(x, F - 100, w, h, c1[0], c1[1], { flag: i % 2 ? -1 : 1 })).join('') + [[340, 150, 500], [780, 150, 500], [20, 150, 340], [1060, 150, 340]].map(([x, w, h], i) => spire(x, F - 60, w, h, c2[0], c2[1], { flag: i % 2 ? -1 : 1 })).join('') + spire(sx, F - 60, 210, 640, c2[0], c2[1], { flag: 1, win: [[.1, -.22], [.1, .22], [.3, 0], [.48, 0]] });
    // the city wall with lit windows, turrets, and the gate in the middle
    const wf = sun ? 'url(#hWallS)' : 'url(#hWallN)', wc = sun ? '#ffe9bd' : '#c9a8c8'; let wall = piece(RR(-80, F - 150, 1160, F + 10), wf, { card: wc, cw: 6, extra: `<rect x="-80" y="${F - 150}" width="1240" height="160" fill="url(#sBrickP)"/>` + rowOf(-40, 1140, 66, x => `<path d="${foil(x, 13, F - 40, F - 74, 20, 5)}" fill="#ffcf7a" stroke="#3a1a20" stroke-width="2"/>`) }) + rowOf(-70, 1150, 42, x => piece(`M${x - 16},${F - 148} v-18 q16,-26 32,0 v18 Z`, wf, { cw: 3, ew: 1.8, sh: false, card: wc })) + moulding(-80, 1160, F - 128, 20);
    for (const x of [120, 960]) wall += piece(RR(x - 74, F - 250, x + 74, F + 12), wf, { card: wc, cw: 6, extra: `<rect x="${x - 74}" y="${F - 250}" width="148" height="262" fill="url(#sBrickP)"/><path d="${foil(x, 24, F - 90, F - 150, 34, 7)}" fill="#ffcf7a" stroke="#3a1a20" stroke-width="3"/>` }) + moulding(x - 84, x + 84, F - 262, 22) + chhatri(x, F - 262, 1.5);
    wall += piece(RR(sx - 170, F - 330, sx + 170, F + 14), 'url(#sStoneL)', { cw: 7, shs: 2, extra: `<rect x="${sx - 170}" y="${F - 330}" width="340" height="344" fill="url(#sBrickP)"/>` }) + moulding(sx - 184, sx + 184, F - 344, 26) + chhatri(sx - 116, F - 344, 1.25) + chhatri(sx + 116, F - 344, 1.25) + chhatri(sx, F - 344, 1.9) + piece(foil(sx, 104, F + 6, F - 130, 116, 9), 'url(#goldV)', { cw: 5 }) + `<path d="${foil(sx, 86, F + 6, F - 126, 100, 9)}" fill="url(#sHall)" stroke="#5a2a14" stroke-width="4"/>` + marigold(swagPts(sx - 150, F - 300, sx + 150, F - 300, 34, 15), 8);
    // the river, then the near bank with the road
    const wy = F + 8, water = piece(RR(-80, wy, 1160, 1260), sun ? 'url(#hSarS)' : 'url(#hSarN)', { card: wc, cw: 5, sh: false });
    const bridge = piece(`M${sx - 88},${wy - 4} L${sx + 88},${wy - 4} L${sx + 190},1200 L${sx - 190},1200 Z`, 'url(#sStoneL)', { cw: 6, extra: [.2, .42, .66, .9].map(k => `<path d="M${sx - 88 - 102 * k},${wy + (1200 - wy) * k} H${sx + 88 + 102 * k}" stroke="#6a2a2a" stroke-width="3" opacity=".5"/>`).join('') }) + piece(`M${sx - 34},${wy - 4} L${sx + 34},${wy - 4} L${sx + 84},1200 L${sx - 84},1200 Z`, 'url(#sRed)', { cw: 3, trim: '#f3cd7a', tw: 7 });
    const rows = [0, 1, 2, 3, 4].map(i => ({ y: wy + 34 + 38 * i, s: .5 + .14 * i, v: (i % 2 ? 1 : -1) * (11 + 4 * i), a: .5 + .05 * i })), clip = `M-80,${wy + 6} H${sx - 92} L${sx - 194},1204 H-80 Z M1160,${wy + 6} H${sx + 92} L${sx + 194},1204 H1160 Z`;
    let tx = ''; for (let i = 0; i < 80; i++) tx += `<path d="M${r1(-60 + rnd() * 1200)},${r1(1216 + rnd() * 200)} h${r1(12 + rnd() * 34)}" stroke="#ffe0a8" stroke-width="2.2" opacity="${r1(.1 + rnd() * .22)}"/>`;
    const near = piece('M-80,1190 C160,1168 420,1186 560,1190 C760,1196 960,1174 1160,1186 L1160,1480 L-80,1480 Z', sun ? 'url(#wSand)' : 'url(#sFloor)', { card: '#ffd9a0', cw: 7, extra: tx });
    const posts = [40, 1040].map(x => piece(RR(x - 24, 1010, x + 24, 1240), 'url(#sMarbH)', { cw: 4 }) + piece(RR(x - 34, 996, x + 34, 1016), GOLD, { cw: 4 }) + piece(RR(x - 34, 1226, x + 34, 1246), GOLD, { cw: 4 }) + diyaArt(x - 2, 996, 1.2)).join('');
    const F1 = flameRow(P, [[70, 976, .5], [1070, 976, .5]], 'q');
    return { layer: 0, static: true, ground: true, nodes: [A(fx(back)), A(fx(wall)), A(water)], extra: [
      { layer: 1, ground: true, fore: true, nodes: [liveGlow(sx, sy, r * 2.1, sun ? '#ffd98a' : '#cfdcff', sun ? .34 : .22, P, P + 'sg'), liveGlow(sx, F - 80, 210, '#ffb75a', .4, P, P + 'gg'), riverV(clip, rows, -100, 1180, sun ? ['#1d3f5c', '#ffeec4'] : ['#0c1440', '#c9d2ff'], [sx, wy + 14]), A(fx(bridge)), A(fx(near + posts)), ...F1.nodes, liveGlow(70, 960, 150, '#ffb75a', .4, P, P + 'gg'), liveGlow(1070, 960, 150, '#ffb75a', .4, P, P + 'gg')], anim: (t, p) => { F1.run(t, p); p[P + 'sg'] = 1 + .04 * Math.sin(t * 1.4); p[P + 'gg'] = 1 + .07 * Math.sin(t * 2.6); } },
      { layer: 3, nodes: [petalFall(9, 33, [-20, 60, 1100, 1380], ['#f0912a', '#f7b9b0', '#f7a93c'])] }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
  };

  // ---------- 5, 6: Ram's hall ----------
  const sabha0 = PROPS.ram_sabha;
  PROPS.sabha_v = (o, S, P, rnd) => {
    const r = sabha0(o, S, P, rnd), Z = o.Z ?? 1.45, tx = o.tx ?? 400, gy = o.gy ?? 1236, f = n => T(tx - 820 * Z, gy - 872 * Z, n, Z), e1 = r.extra[0], lip = lipV(P);
    const cap = piece(RR(-80, 40, 1160, gy + (96 - 872) * Z + 6), 'url(#sWallV)', { card: false, sh: false, extra: `<rect x="-80" y="40" width="1240" height="300" fill="${fabric('lozenge', 'sabha')}" opacity=".38"/>` });
    return { layer: 0, static: true, ground: true, nodes: [A(cap), f(r.nodes), ...(o.name ? board(o.nx ?? 760, o.ny ?? 150, o.nw ?? 470, 112, o.name, 76) : [])], extra: [
      { layer: 1, ground: true, fore: true, nodes: [f(e1.nodes)], anim: e1.anim },
      { layer: 3, nodes: [petalFall(9, 41, [-20, 60, 1100, 1400], ['#f0912a', '#e0653a', '#f7a93c'])] }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
  };

  // ---------- 7: down through the earth into Patal ----------
  PROPS.patal_v = (o, S, P, rnd) => {
    const lip = lipV(P, '#1f5a52', '#8fd8bc'), cx = 540, cy = 1010, at = o.at ?? .2, D = o.dur ?? 3;
    const back = emerald(cx, cy, 214) + nagCity(1290, .92) + [[60, 470, 210, '#2f7f74'], [1010, 520, 220, '#2f7f74']].map(([x, y, w, c]) => `<ellipse cx="${x}" cy="${y}" rx="${w}" ry="60" fill="${c}" opacity=".18" filter="url(#soft20)"/>`).join('');
    const ground = wetFloor(1286);
    // the earth is cut open: two banks of layers with a widening shaft between them
    const side = (s, k, fill, card, gap) => { const X = q => cx + s * q, n = 12, pts = []; for (let i = 0; i <= n; i++) { const f = i / n, y = 60 + f * 1400, w = gap * (.34 + .9 * Math.pow(f, 1.25)) + (i % 2 ? 26 : -20) * k + (rnd() - .5) * 30; pts.push([X(w), y]); }
      const d = `M${pt(X(700), 20)} L` + pts.map(q => pt(q[0], q[1])).join(' L') + ` L${pt(X(700), 1480)} Z`; let st = ''; const cols = ['#e8a05a', '#c96a4a', '#a84a4a', '#5f8a7a', '#3f8a7c', '#2f6f6a', '#58b8a0'];
      for (let i = 0; i < 11; i++) { const y = 150 + i * 122; st += `<path d="M${pt(X(700), y - 30)} C${pt(X(520), y + 26)} ${pt(X(380), y - 44)} ${pt(X(60), y + 34)}" fill="none" stroke="${cols[Math.min(6, Math.floor(i * .66))]}" stroke-width="${5 + (i % 3) * 5}" opacity=".5"/>`; }
      for (let i = 0; i < 26; i++) { const y = 120 + rnd() * 1240, x = X(200 + rnd() * 380); st += `<path d="${ell(x, y, 7 + rnd() * 16, 5 + rnd() * 10)}" fill="${y < 560 ? '#b8705a' : '#4f9a88'}" stroke="#1a0f12" stroke-width="2" opacity=".75"/>`; }
      return piece(d, fill, { card, cw: 7, shs: 2.4, sho: .6, extra: clipIn(d, st) }); };
    const b1 = side(-1, 1, 'url(#hEarthB)', '#f0c890', 560) + side(1, 1, 'url(#hEarthB)', '#f0c890', 560), b2 = side(-1, 1.5, 'url(#hEarth)', '#e8b478', 690) + side(1, 1.5, 'url(#hEarth)', '#e8b478', 690);
    // roots of the palace garden reach into the shaft
    let roots = ''; for (const [x, y, l, d] of [[300, 90, 330, 1], [790, 90, 300, -1], [230, 90, 240, 1], [860, 90, 220, -1], [370, 90, 190, 1], [712, 90, 180, -1]]) roots += `<path d="M${x},${y} C${x + d * 30},${y + l * .3} ${x - d * 34},${y + l * .6} ${x + d * 26},${y + l}" fill="none" stroke="#1a0c0a" stroke-width="17" stroke-linecap="round"/><path d="M${x},${y} C${x + d * 30},${y + l * .3} ${x - d * 34},${y + l * .6} ${x + d * 26},${y + l}" fill="none" stroke="#a8683c" stroke-width="10" stroke-linecap="round"/><path d="M${x + d * 2},${y + l * .42} q${d * 40},${l * .1} ${d * 52},${l * .26}" fill="none" stroke="#a8683c" stroke-width="6" stroke-linecap="round"/>`;
    // the palace floor above, broken where the ring went through
    const slab = piece(`M-80,40 H1160 V170 H-80 Z`, 'url(#sMarb)', { card: '#fff0c4', cw: 6, extra: rowOf(-20, 1140, 120, x => `<path d="M${x},40 V170" stroke="#8a5a3a" stroke-width="3" opacity=".6"/>`) }) + moulding(-80, 1160, 150, 26);
    const hole = `<path d="M430,30 L470,96 L450,140 L486,184 L596,184 L632,138 L612,92 L650,30 Z" fill="#fff0b8" stroke="#5a2a14" stroke-width="5"/>`;
    const gems = gemsAt(rnd, [[128, 760, .8, 1, 5], [948, 700, .8, 3, 5], [86, 1120, 1.1, 2, 6], [1004, 1080, 1.1, 1, 6]]);
    const gl = glowPts(P, [[128, 720, 170, '#ff8a7a'], [948, 660, 170, '#7aa8ff'], [86, 1070, 210, '#ffd27a'], [1004, 1030, 210, '#ff8a7a']]);
    const front = gemsAt(rnd, [[30, 1430, 1.35, 0, 6], [1050, 1430, 1.35, 0, 6], [190, 1436, .7, 2, 4], [890, 1436, .7, 3, 4]]);
    const beam = Lv((ctx, pose) => { const t = pose._t || 0; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createLinearGradient(0, 150, 0, 1330); g.addColorStop(0, 'rgba(255,226,150,.62)'); g.addColorStop(.5, 'rgba(255,214,130,.2)'); g.addColorStop(1, 'rgba(255,214,130,0)'); ctx.fillStyle = g; ctx.filter = 'blur(14px)'; const w = 1 + .05 * Math.sin(t * 1.9); ctx.beginPath(); ctx.moveTo(486, 160); ctx.lineTo(596, 160); ctx.lineTo(cx + 260 * w, 1330); ctx.lineTo(cx - 260 * w, 1330); ctx.closePath(); ctx.fill(); ctx.restore(); });
    return { layer: 0, static: true, ground: true, nodes: [A(fx(back)), A(fx(ground)), A(fx(b1))], extra: [
      { layer: 1, ground: true, fore: true, nodes: [liveGlow(cx, cy, 470, '#a8ffd0', .26, P, P + 'G'), A(fx(b2)), A(fx(roots)), A(gems), ...gl.n, A(fx(slab) + hole), beam, ...(o.name ? board(cx, 1190, 500, 110, o.name, 74) : [])], anim: (t, p) => { gl.run(t, p); p[P + 'G'] = 1 + .05 * Math.sin(t * 1.5); } },
      { layer: 3, nodes: [motes(46, 21, [200, 200, 880, 1360], '#ffeab0', -1), A(front)] }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
  };
  // the ring itself, falling ahead of him and turning: {x0,y0,x1,y1 (pixels), at, dur, R}
  PROPS.fall_ring = (o, S, P) => { const R = o.R ?? 34, at = o.at ?? 0, D = o.dur ?? 3; return { layer: 2, nodes: [liveGlow(0, 0, 10, '#ffd27a', 0, P, P + 'z'), J(P + 'fr', 0, 0, 0, [A(`<circle r="${R * 2.6}" fill="#ffe2a0" opacity=".22" filter="url(#soft20)"/>` + ringArt(0, 0, R))])], anim: (t, p) => { const u = clamp((t - at) / D, 0, 1), e = u < .5 ? 2 * u * u : 1 - Math.pow(1 - u, 2) * 2; p[P + 'fr'] = { a: 200 * e + 8 * Math.sin(t * 2), x: lerp(o.x0, o.x1, e) + 16 * Math.sin(t * 1.7), y: lerp(o.y0, o.y1, e), sx: 1, sy: 1 }; } }; };

  // ---------- Vasuki: a great crowned hood, a long neck, three coils that carry the thali ----------
  const hoodArt = () => { const d = 'M-52,96 C-84,16 -214,-34 -214,-190 C-214,-322 -104,-402 0,-416 C104,-402 214,-322 214,-190 C214,-34 84,16 52,96 Z', belly = 'M-44,96 C-60,10 -106,-80 -104,-176 C-100,-250 -52,-284 0,-288 C52,-284 100,-250 104,-176 C106,-80 60,10 44,96 Z';
    let bars = ''; for (let i = 0; i < 12; i++) { const y = -236 + i * 28; bars += `<path d="M-108,${y} Q0,${y + 20} 108,${y}" fill="none" stroke="#a8803a" stroke-width="3.4" opacity=".75"/>`; }
    const spec = s => `<circle cx="${s * 158}" cy="-208" r="34" fill="#0f3a46" stroke="#f3cd7a" stroke-width="6"/><circle cx="${s * 158}" cy="-208" r="17" fill="#e8b45c" stroke="#5a2a14" stroke-width="2.4"/><circle cx="${s * 158}" cy="-208" r="7" fill="#a8242c"/><path d="M${s * 172},-262 q${s * 26},54 ${s * 2},110" fill="none" stroke="#8fe0cc" stroke-width="5" stroke-linecap="round" opacity=".8"/>`;
    let s = piece(d, fabric('scale', 'nag'), { cw: 8, card: '#dff6e4', trim: 'url(#goldV)', tw: 18, dots: '#fff0c4', shs: 2.4, sho: .55 }) + piece(belly, '#f2e2ae', { cw: 4, card: '#a8803a', sh: false, extra: clipIn(belly, bars) }) + spec(-1) + spec(1);
    // the head, seen from the front
    const hd = 'M-76,-262 C-82,-330 -44,-378 0,-380 C44,-378 82,-330 76,-262 C72,-214 36,-170 0,-164 C-36,-170 -72,-214 -76,-262 Z';
    s += piece(hd, fabric('scale', 'nagk'), { cw: 6, card: '#dff6e4', shs: 1.6, extra: '<path d="M-40,-206 Q0,-182 40,-206 C28,-178 14,-168 0,-164 C-14,-168 -28,-178 -40,-206 Z" fill="#f2e2ae" stroke="#1a0f0b" stroke-width="2"/>' });
    for (const k of [-1, 1]) s += `<path d="M${k * 14},-262 C${k * 26},-290 ${k * 54},-296 ${k * 66},-276 C${k * 56},-250 ${k * 30},-244 ${k * 14},-262 Z" fill="#fff6da" stroke="#1a0f0b" stroke-width="3.4"/><circle cx="${k * 41}" cy="-268" r="11.5" fill="#c8791e"/><path d="M${k * 41},-279 v22" stroke="#120806" stroke-width="6" stroke-linecap="round"/><circle cx="${k * 41 - 3}" cy="-273" r="3" fill="#fff"/><path d="M${k * 10},-284 C${k * 26},-306 ${k * 56},-312 ${k * 72},-292" fill="none" stroke="#1a0f0b" stroke-width="5" stroke-linecap="round"/><path d="M${k * 9},-216 l${k * 7},8" stroke="#120806" stroke-width="5" stroke-linecap="round"/>`;
    s += '<path d="M0,-322 C10,-306 10,-292 0,-280 C-10,-292 -10,-306 0,-322 Z" fill="#c8242c" stroke="#fff0c4" stroke-width="2.4"/>';
    // the crown
    s += piece(ell(0, -546, 11, 11), GOLD, { cw: 3 }) + piece('M-48,-398 L-28,-466 L0,-540 L28,-466 L48,-398 C20,-416 -20,-416 -48,-398 Z', GOLD, { cw: 5, card: '#fff0c4', extra: gem(0, -462, 9, 1) + '<path d="M-36,-440 C-16,-452 16,-452 36,-440" fill="none" stroke="#a8242c" stroke-width="5"/>' }) + piece('M-82,-344 C-86,-384 -70,-402 -58,-420 L-34,-396 L0,-452 L34,-396 L58,-420 C70,-402 86,-384 82,-344 C50,-364 -50,-364 -82,-344 Z', GOLD, { cw: 6, card: '#fff0c4', extra: '<path d="M-78,-356 C-46,-376 46,-376 78,-356" fill="none" stroke="#a8242c" stroke-width="7"/>' + gem(0, -404, 13) + gem(-46, -388, 8, 1) + gem(46, -388, 8, 1) });
    // necklaces
    s += pearls(quad([-92, -96], [0, 26], [92, -96], 23), 6.4) + flowers(quad([-74, -30], [0, 104], [74, -30], 19), 10, GARL.marigold) + gem(0, -26, 14);
    return fx(s); };
  const tube = (d, w, cl = 'nag', belly = null) => `<path d="${d}" transform="translate(9,14)" fill="none" stroke="#04100f" stroke-opacity=".5" stroke-width="${w + 8}" stroke-linecap="round" filter="url(#psh)"/><path d="${d}" fill="none" stroke="#dff6e4" stroke-width="${w + 11}" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#0c2226" stroke-width="${w + 3}" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${fabric('scale', cl)}" stroke-width="${w - 3}" stroke-linecap="round"/>` + (belly ? `<path d="${belly}" fill="none" stroke="#f2e2ae" stroke-width="${w * .22}" stroke-dasharray="${w * .1} 4" opacity=".95"/>` : '') + `<path d="${d}" fill="none" stroke="#fff" stroke-opacity=".1" stroke-width="${w * .3}" transform="translate(0,${-w * .22})"/>`;
  const thaliArt = (x, y, w) => piece(`M${pt(x - w, y - w * .04)} C${pt(x - w * .9, y + w * .17)} ${pt(x - w * .45, y + w * .23)} ${pt(x, y + w * .23)} C${pt(x + w * .45, y + w * .23)} ${pt(x + w * .9, y + w * .17)} ${pt(x + w, y - w * .04)} Z`, 'url(#goldV)', { cw: 7, card: '#fff0c4', shs: 2, extra: `<path d="M${pt(x - w * .95, y + w * .01)} C${pt(x - w * .5, y + w * .1)} ${pt(x + w * .5, y + w * .1)} ${pt(x + w * .95, y + w * .01)}" fill="none" stroke="#a8242c" stroke-width="${r1(w * .03)}"/>` + rowOf(x - w * .62, x + w * .64, w * .155, q => lotusTile(q, y + w * .135 - Math.pow((q - x) / w, 2) * w * .08, w * .034)) });
  // a heap of rings that all look the same
  const heap = (rnd, x, y, hw, hh, n, R) => { const L = []; let g = 0; while (L.length < n && g++ < 20000) { const u = rnd() * 2 - 1, v = rnd(); if (v > Math.pow(1 - Math.pow(Math.abs(u), 1.8), .9)) continue; L.push([x + u * hw, y - v * hh]); } L.sort((a, b) => a[1] - b[1]);
    let s = `<path d="M${pt(x - hw, y + 6)} L${Array.from({ length: 41 }, (_, i) => { const u = i / 20 - 1; return pt(x + u * hw * .98, y - hh * .95 * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(u), 1.8)), .9)); }).join(' L')} L${pt(x + hw, y + 6)} Z" fill="#6a3f0c"/>`;
    for (const [a, b] of L) { const q = R * (.86 + rnd() * .3), ro = Math.round(rnd() * 150 - 75), sq = .5 + rnd() * .5, w = q / 20; s += `<g transform="translate(${r1(a)},${r1(b)}) rotate(${ro})"><path d="${ringBand(0, 0, q, sq)}" transform="translate(2,4)" fill="#2a1404" opacity=".5"/><path d="${ringBand(0, 0, q, sq)}" fill="url(#goldV)" stroke="#3b2608" stroke-width="${r1(1.7 * w)}"/><path d="M${r1(-q * .8)},${r1(-q * .3 * sq)} A${r1(q * .84)},${r1(q * .84 * sq)} 0 0 1 0,${r1(-q * .84 * sq)}" stroke="#fff6d6" stroke-width="${r1(2.4 * w)}" fill="none"/><circle cx="0" cy="${r1(-q * sq - 2 * w)}" r="${r1(6 * w)}" fill="url(#sGem)" stroke="#fff0c4" stroke-width="${r1(1.3 * w)}"/></g>`; }
    return { s, L }; };

  // ---------- 8: Vasuki shows the thali ----------
  PROPS.vasuki_v = (o, S, P, rnd) => {
    const lip = lipV(P, '#1f5a52', '#8fd8bc'), vx = 660, at = o.at ?? 1.4, F = 1296;
    const back = emerald(vx - 10, 560, 268) + nagCity(1180, .8, [[60, 120, 420], [190, 140, 560], [330, 130, 460], [1010, 130, 520], [900, 120, 400]]);
    const r1s = rockSheet(rnd, 540, 508, 96, 7, 110, 'url(#hRockA)', TEAL), r2s = rockSheet(rnd, 540, 580, 30, 6, 120, 'url(#hRockB)', '#6fb8a0');
    const coil = (y, rx, ry, w) => tube(ell(vx, y, rx, ry), w, 'nag');
    const neckD = `M${vx + 150},1130 C${vx + 250},1010 ${vx + 90},940 ${vx},872 C${vx - 30},846 ${vx},800 ${vx},742`, neck = tube(neckD, 96, 'nag');
    const cl = coil(1316, 318, 62, 92) + coil(1236, 262, 50, 88) + coil(1160, 208, 40, 82);
    const hp = heap(rnd, vx, 1080, 226, 214, 170, 21), th = hp.s + thaliArt(vx, 1086, 276);
    const gems = gemsAt(rnd, [[70, 1310, 1.0, 2, 5], [1022, 1306, 1.1, 1, 5], [300, 1300, .5, 0, 4]]), gl = glowPts(P, [[70, 1260, 200, '#ffd27a'], [1022, 1250, 210, '#ff8a7a']]);
    const front = gemsAt(rnd, [[24, 1436, 1.2, 0, 6], [1060, 1436, 1.2, 3, 6]]), tw = []; for (let i = 0; i < 9; i++) { const q = hp.L[Math.floor(rnd() * hp.L.length)]; tw.push([q[0], q[1], 22 + rnd() * 22]); }
    return { layer: 0, static: true, ground: true, nodes: [A(fx(back)), A(fx(r1s)), A(fx(r2s)), A(fx(wetFloor(F - 20, vx)))], extra: [
      { layer: 1, ground: true, fore: true, nodes: [liveGlow(vx - 10, 560, 560, '#a8ffd0', .26, P, P + 'G'), A(gems), ...gl.n, J(P + 'nk', vx + 150, 1130, 0, [A(fx(neck)), J(P + 'hd', vx, 742, 0, [T(vx, 742, [A(hoodArt())])])]), A(fx(cl)), J(P + 'th', vx, 1100, 0, [A(fx(th)), twinkles(P, tw)]), liveGlow(vx, 1010, 330, '#ffd27a', .5, P, P + 'tg')],
        anim: (t, p) => { gl.run(t, p); const u = smoother((t - at) / 1.3), dn = Math.sin(Math.PI * clamp((t - at + .3) / 2.4, 0, 1)); p[P + 'G'] = 1 + .05 * Math.sin(t * 1.5); p[P + 'nk'] = { a: 1.1 * Math.sin(t * 1.25) - 2 * dn, x: 0, y: 0, sx: 1, sy: 1 }; p[P + 'hd'] = { a: 1.8 * Math.sin(t * 1.25 + .9) - 5 * dn, x: 0, y: 10 * dn, sx: 1 + .012 * Math.sin(t * 2.2), sy: 1 }; p[P + 'th'] = { a: 0, x: 0, y: 46 * (1 - u) - 8 * Math.sin(Math.PI * u), sx: 1, sy: 1 }; p[P + 'tg'] = .35 + .65 * u + .06 * Math.sin(t * 2.4); } },
      { layer: 3, nodes: [motes(26, 8, [60, 300, 1020, 1300]), A(front)] }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
  };

  // ---------- 9: the thali up close; to a tiny Hanuman it is a mountain of rings ----------
  PROPS.rings_v = (o, S, P, rnd) => {
    const lip = lipV(P, '#1f5a52', '#8fd8bc'), y = 1166, cx = 664, hw = 452, hp = heap(rnd, cx, y, hw, 660, 470, 33);
    const back = emerald(600, 470, 250) + nagCity(1060, .75, [[70, 130, 420], [1030, 130, 440], [210, 140, 560], [900, 140, 560]]);
    const r1s = rockSheet(rnd, 540, 530, 92, 7, 110, 'url(#hRockA)', TEAL), th = thaliArt(560, y + 6, 640);
    const coil = tube('M-120,1392 C200,1450 860,1450 1200,1380', 120, 'nag');
    const tw = []; for (let i = 0; i < 16; i++) { const q = hp.L[Math.floor(rnd() * hp.L.length)]; tw.push([q[0], q[1], 26 + rnd() * 30]); }
    // more rings keep arriving: they drop on the heap and stay
    const R = mulberry(5), D = Array.from({ length: 16 }, (_, i) => { const u = (R() * 1.3 - .62), x = cx + u * hw * .92; return { x, y1: y - 660 * Math.pow(1 - Math.pow(Math.abs(u), 1.8), .9) * .97 + 14, at: .25 + i * .2, a: R() * 120 - 60, r: 30 + R() * 7, s: R() > .5 ? 1 : -1 }; });
    const drops = D.map((q, i) => J(P + 'd' + i, 0, 0, 0, [A(ringArt(0, 0, q.r))]));
    return { layer: 0, static: true, ground: true, nodes: [A(fx(back)), A(fx(r1s)), A(fx(wetFloor(1240)))], extra: [
      { layer: 1, ground: true, fore: true, nodes: [liveGlow(600, 470, 520, '#a8ffd0', .26, P, P + 'G'), A(fx(coil)), ...drops, A(fx(hp.s)), A(fx(th)), twinkles(P, tw), liveGlow(cx, 860, 620, '#ffcf6e', .34, P, P + 'tg')],
        anim: (t, p) => { p[P + 'G'] = 1 + .05 * Math.sin(t * 1.5); p[P + 'tg'] = 1 + .06 * Math.sin(t * 2.2); D.forEach((q, i) => { const u = clamp((t - q.at) / .8, 0, 1), e = u * u, b = t > q.at + .8 ? Math.exp(-(t - q.at - .8) * 7) * Math.abs(Math.sin((t - q.at - .8) * 13)) * 34 : 0; p[P + 'd' + i] = { a: q.a + q.s * 260 * (1 - u), x: q.x, y: lerp(-120, q.y1, e) - b, sx: 1, sy: 1 }; }); } },
      { layer: 3, nodes: [motes(30, 9, [40, 300, 1040, 1300], '#ffeab0')] }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
  };

  // ---------- 10: the wheel of the four ages; each window holds the same door and the same ring ----------
  PROPS.yug_v = (o, S, P, rnd) => {
    const lip = lipV(P, '#1f5a52', '#8fd8bc'), cx = 540, cy = 566, R = 318;
    const r1s = rockSheet(rnd, 540, 530, 60, 7, 80, 'url(#hRockA)', TEAL), back = nagCity(1250, .7, [[60, 130, 460], [1020, 130, 460], [180, 130, 360], [900, 130, 360]]);
    let w = ''; for (let i = 0; i < 40; i++) w += `<path transform="translate(${cx},${cy}) rotate(${i * 9})" d="M-13,${-R - 24} L0,${-R - (i % 2 ? 92 : 64)} L13,${-R - 24} Z" fill="${i % 2 ? '#ffd27a' : '#e8813a'}" stroke="#5a2410" stroke-width="1.6"/>`;
    w += piece(ell(cx, cy, R + 34, R + 34) + ' ' + ellR(cx, cy, R - 34, R - 34), 'url(#goldV)', { cw: 7, card: '#fff0c4', shs: 2, extra: `<circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="#8e2630" stroke-width="34"/><circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="#fff0c4" stroke-width="7" stroke-dasharray="0.1 24" stroke-linecap="round"/>` });
    for (let i = 0; i < 8; i++) w += `<g transform="translate(${cx},${cy}) rotate(${i * 45})">` + piece(`M-9,-70 L-15,${-R + 40} L15,${-R + 40} L9,-70 Z`, 'url(#sGoldH)', { cw: 4, sh: false }) + piece(ell(0, -170, 16, 26), '#8e2630', { cw: 3, card: '#fff0c4', sh: false }) + '</g>';
    w += piece(ell(cx, cy, 92, 92), 'url(#sSun)', { cw: 7, card: '#fff0c4', extra: `<circle cx="${cx}" cy="${cy}" r="76" fill="none" stroke="#b5442e" stroke-width="5"/>` }) + sunMark(cx, cy, 58);
    const Y = ['#f0d9a0', '#a93a2e', '#1d3a7a', '#3a1838'], win = Y.map((c, i) => { const d = ell(0, 0, 112, 112), door = piece(foil(0, 58, 78, -6, 60, 7), 'url(#goldV)', { cw: 4 }) + `<path d="${foil(0, 44, 78, -2, 46, 7)}" fill="${i ? '#ffcf7a' : '#a93a2e'}" stroke="#5a2a14" stroke-width="2.6"/>` + piece(RR(-84, 76, 84, 92), 'url(#sMarb)', { cw: 3 }) + ringArt(0, 34, 25);
      return T(0, 0, [A(fx(piece(d, c, { cw: 8, card: '#fff0c4', trim: 'url(#goldV)', tw: 20, dots: '#fff0c4', shs: 1.8, extra: clipIn(d, door) })))], .86); });
    const gems = gemsAt(rnd, [[70, 1306, 1.0, 1, 5], [1012, 1306, 1.0, 2, 5]]), front = gemsAt(rnd, [[24, 1436, 1.2, 0, 6], [1060, 1436, 1.2, 0, 6]]);
    return { layer: 0, static: true, ground: true, nodes: [A(fx(back)), A(fx(r1s)), A(fx(wetFloor(1262)))], extra: [
      { layer: 1, ground: true, fore: true, nodes: [liveGlow(cx, cy, 640, '#ffcf7a', .34, P, P + 'G'), J(P + 'wh', cx, cy, 0, [A(fx(w))]), ...win.map((n, i) => J(P + 'w' + i, 0, 0, 0, [n])), A(gems)],
        anim: (t, p) => { const a = -14 + t * 19; p[P + 'wh'] = a; win.forEach((_, i) => { const q = (a + i * 90 - 45) * Math.PI / 180; p[P + 'w' + i] = { a: 1.6 * Math.sin(t * 1.4 + i), x: cx + R * Math.cos(q), y: cy + R * Math.sin(q), sx: 1, sy: 1 }; }); p[P + 'G'] = 1 + .05 * Math.sin(t * 1.6); } },
      { layer: 3, nodes: [motes(30, 12, [60, 200, 1020, 1300], '#ffeab0'), A(front)] }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
  };
}
