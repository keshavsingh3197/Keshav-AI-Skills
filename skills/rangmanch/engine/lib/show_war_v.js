// The Sikandar film in 9:16 (all numbers are pixels of a 1080 x 1920 frame). Reuses the pieces of show_war.js, laid out for a phone:
// picture from y 80 to 1420, captions on the dark lip at about 1517, carved stage front below (the Shorts buttons sit there).
'use strict';
const lipV = (P, tint = '#8e3a34', card = '#e8b45c') => {
  const lamps = [110, 325, 540, 755, 970];
  const art = piece(RR(-60, 1420, 1140, 1990), 'url(#sLip)', { card, cw: 6, extra: petals(-60, 1140, 1423, 36, 18, tint) }) + moulding(-60, 1140, 1606, 34)
    + lamps.map(x => piece(foil(x, 74, 1836, 1716, 66, 5), 'url(#goldV)', { cw: 4 }) + `<path d="${foil(x, 60, 1830, 1720, 56, 5)}" fill="#1c0a10" stroke="#5a2a14" stroke-width="3"/>` + piece(`M${x - 34},1786 C${x - 28},1812 ${x + 28},1812 ${x + 34},1786 Z`, GOLD, { cw: 3 })).join('')
    + [2, 3, 4, 5].map(i => lotusTile(217.5 + (i - 2) * 215, 1760, 22, '#e0a848')).join('') + moulding(-60, 1140, 1846, 30);
  return { nodes: [A(fx(art)), liveGlow(540, 1770, 620, '#ff9a3c', .3, P, P + 'lipg'), ...lamps.map((x, i) => flame(x, 1788, .6, P, 'lf' + i))], anim: (t, p) => { p[P + 'lipg'] = 1 + .07 * Math.sin(t * 3.1); lamps.forEach((_, i) => { p[P + 'lf' + i] = flick('', '', t + i * .7, i); }); } };
};

PROPS.jhelum_v = (o, S, P, rnd) => {
  const sx = 560, sy = 452, FB = 770, NB = 1030, lip = lipV(P);
  let rays = ''; for (let i = 0; i < 40; i++) rays += `<path transform="translate(${sx},${sy}) rotate(${i * 9})" d="M-11,-258 L0,${i % 2 ? -400 : -340} L11,-258 Z" fill="${i % 2 ? '#ffd27a' : '#ff9a4c'}" opacity=".85"/>`;
  const sun = rays + piece(ell(sx, sy, 240, 240), 'url(#wSun)', { card: '#fff4cf', cw: 7, extra: `<circle cx="${sx}" cy="${sy}" r="218" fill="none" stroke="#e8813a" stroke-width="5"/><circle cx="${sx}" cy="${sy}" r="201" fill="none" stroke="#fff8e0" stroke-width="7" stroke-dasharray="0.1 21" stroke-linecap="round"/>` });
  const back = sun + hills(690, 120, .0098, 2.4, 'url(#wHillA)', '#ffc890', -60, 1140) + hills(730, 70, .017, 5, 'url(#wHillB)', '#e8a08a', -60, 1140);
  const towns = fort(70, FB, 190, 190) + fort(1010, FB, 190, 190) + chhatri(70, FB - 208, 1.0) + chhatri(1010, FB - 208, 1.0);
  const far = piece(`M-60,${FB - 6} C240,${FB - 18} 760,${FB - 18} 1140,${FB - 6} L1140,${FB + 60} C800,${FB + 84} 300,${FB + 84} -60,${FB + 56} Z`, 'url(#wBankR)', { card: '#ffd9a0', cw: 6 });
  const water = piece(RR(-60, FB + 20, 1140, NB + 80), 'url(#wRiverV)', { card: false, sh: false });
  let tx = ''; for (let i = 0; i < 90; i++) tx += `<path d="M${r1(-40 + rnd() * 1160)},${r1(NB + 30 + rnd() * 370)} h${r1(12 + rnd() * 34)}" stroke="#ffcf8a" stroke-width="2" opacity="${r1(.1 + rnd() * .22)}"/>`;
  const near = piece(`M-60,${NB + 26} C160,${NB - 12} 420,${NB + 2} 620,${NB + 26} C800,${NB + 48} 960,${NB + 40} 1140,${NB + 14} L1140,1460 L-60,1460 Z`, 'url(#wBankL)', { card: '#ffd9a0', cw: 7, extra: tx });
  const deco = tuft(640, NB + 70, .8, '#7a6236') + tuft(1010, NB + 62, .9, '#7a6236') + tuft(40, NB + 60, .8, '#7a6236') + [[700, 1310, .9], [860, 1120, .7]].map(([x, y, k]) => piece(`M${x - 34 * k},${y} C${x - 36 * k},${y - 22 * k} ${x - 10 * k},${y - 34 * k} ${x + 8 * k},${y - 28 * k} C${x + 30 * k},${y - 26 * k} ${x + 40 * k},${y - 8 * k} ${x + 36 * k},${y} Z`, '#a8785a', { card: '#ffd9a0', cw: 3 })).join('');
  const cp = new Path2D('M0,0 C10,-26 44,-32 52,-10 C54,4 38,8 34,-4'), rows = [0, 1, 2, 3, 4, 5].map(i => ({ y: FB + 92 + 36 * i + 3 * i * i, s: .62 + .15 * i, v: (i % 2 ? 1 : -1) * (12 + 4 * i), a: .6 + .06 * i })), clip = new Path2D(`M-60,${FB + 58} C300,${FB + 86} 800,${FB + 86} 1140,${FB + 62} L1140,${NB + 12} C960,${NB + 38} 800,${NB + 46} 620,${NB + 24} C420,${NB} 160,${NB - 14} -60,${NB + 24} Z`);
  const waves = Lv((ctx, pose) => { const t = pose._t || 0; ctx.save(); ctx.clip(clip); ctx.lineCap = 'round'; const ga = ctx.globalAlpha;
    for (const w of rows) { const st = 74 * w.s, off = ((t * w.v) % st + st) % st; for (let x = -80 - st + off; x < 1160; x += st) { ctx.save(); ctx.translate(x, w.y + 3 * Math.sin(t * 1.5 + x * .02)); ctx.scale(w.s, w.s); ctx.globalAlpha = ga * w.a; ctx.strokeStyle = '#143048'; ctx.lineWidth = 8; ctx.stroke(cp); ctx.strokeStyle = '#ffe2b0'; ctx.lineWidth = 4; ctx.stroke(cp); ctx.restore(); } }
    ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 17; i++) { const y = FB + 74 + i * 14, w = (110 + i * 6) * (.7 + .3 * Math.sin(t * 2.2 + i * 1.7)); ctx.globalAlpha = ga * .2; ctx.fillStyle = '#ffcf7a'; ctx.beginPath(); ctx.ellipse(sx + 8 * Math.sin(t * 1.3 + i), y, w, 3.4, 0, 0, 7); ctx.fill(); } ctx.restore(); });
  const fg = [[36, 1.5], [150, 1.0], [930, 1.1], [1040, 1.6]].map(([x, s]) => tuft(x, 1424, s, '#5a4a2c')).join('');
  return { layer: 0, static: true, ground: true, nodes: [A(fx(back)), A(fx(towns)), A(water), A(fx(far)), A(fx(near + deco))], extra: [
    { layer: 1, ground: true, fore: true, nodes: [liveGlow(sx, sy, 520, '#ffb75a', .3, P, P + 'G'), waves], anim: (t, p) => { p[P + 'G'] = 1 + .04 * Math.sin(t * 1.4); } },
    { layer: 3, nodes: [petalFall(10, 77, [0, 60, 1080, 1380], ['#f0912a', '#ffcf7a', '#e0653a']), A(fg)] }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
};
lg('wRiverV', [[0, '#ffb866'], [.3, '#d9745a'], [.6, '#4d6f86'], [1, '#1d3f5e']]);

const BOATV = { s: .8, dx: -212, dy: 445 };
PROPS.toofan_v = (o, S, P, rnd) => {
  const b = PROPS.toofan(o, S, P, rnd), [e1, e2, e3] = b.extra, n1 = e1.nodes, lip = lipV(P, '#24505c', '#8fb0a8'), B = k => T(BOATV.dx, BOATV.dy, k, BOATV.s), farT = k => T(-611, 124, k, .9);
  // n1 = flash, far clouds, bolt, near clouds, 3 glows, 3 flames, wave row 1, wave row 2
  return { layer: 0, static: true, ground: true, nodes: [farT(b.nodes)], extra: [
    { layer: 1, ground: true, fore: true, nodes: [T(-1300, 20, [n1[0]], 1.3), T(-1010, 10, [n1[1]], 1.25), farT([n1[2]]), T(-330, 50, [n1[3]], 1.25), farT(n1.slice(4, 10)), T(-80, 244, [n1[10]]), T(-80, 272, [n1[11]])], anim: e1.anim },
    { layer: 2, nodes: [B(e2.nodes)], anim: e2.anim },
    { layer: 3, nodes: [B([e3.nodes[0]]), T(-80, 125, [e3.nodes[1]], 1.15), T(-330, 132, [e3.nodes[1]], 1.28), T(-300, 0, [e3.nodes[2]], 1.35)], anim: e3.anim }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
};

PROPS.shahi_tent_v = (o, S, P, rnd) => {
  const b = PROPS.shahi_tent(o, S, P, rnd), [e1] = b.extra, lip = lipV(P), Z = k => T(-897, 120, k, 1.3);
  return { layer: 0, static: true, ground: true, nodes: [Z(b.nodes)], extra: [{ layer: 1, ground: true, fore: true, nodes: [Z(e1.nodes)], anim: e1.anim }, { layer: 'front', nodes: lip.nodes, anim: lip.anim }] };
};
