// rangmanch PACK 6 (cast half): faces that change, people who touch, and new screens.
//   faces   opts.mood + the `mood` action: calm | smile | laugh | angry | sad | fear (a brow card and a mouth card swap);
//           deities never show fear. `sing` (the mouth opens and closes, the head sways) and `weep` (head bowed, hand to the
//           face, the face turns sad) use the same rig.
//   touch   `embrace` (the actor steps to `with` and both arms go round; the other leans in), `carry` (lifts a child or a
//           lying figure into his arms and can walk on with it), `give` (`item` passes from one hand to the other hand),
//           `pour` (water from a kalash).
//   things  the `bee` (bhramara, hovers, can follow opts.path), the `arrow` piece (flies x0 -> x1 and sticks, or stands
//           stuck) and held "arrow".
//   screens camera move `pan` (from / to across a wide backdrop) and the `petal` join (a soft lotus wipe for a holy moment).
// Loads after bhakti5.js and only ADDS: every wrapper falls through to the function it replaces, and a figure that uses none
// of these words is built and drawn exactly as before. Our own cut-paper designs.
'use strict';

const M6 = { shots: new WeakMap() };
const MOODS = ['calm', 'smile', 'laugh', 'angry', 'sad', 'fear'];
// the gods themselves never show fear (sages, mothers and devas such as Indra may: the granths show them afraid)
const NO_FEAR = new Set(['shiva', 'kirata_shiva', 'vishnu', 'mohini', 'krishna', 'ram', 'hanuman', 'brahma', 'ganesha', 'parvati', 'durga', 'lakshmi', 'balaram', 'garuda', 'narasimha', 'yama']);
const PAIR = { embrace: 1, carry: 1, give: 1 };
const OPEN_MOUTH = new Set(['laugh', 'fear', 'sing']);
function m6reg(s) { let m = M6.shots.get(s); if (!m) M6.shots.set(s, m = { _pend: {} }); return m; }
function m6entry(s, id) { return (Array.isArray(s.cast) ? s.cast : []).find(c => c && c.id === id); }
function m6sorted(c) { return (Array.isArray(c && c.actions) ? c.actions : []).filter(x => x && typeof x === 'object').slice().sort((p, q) => (+p.t || 0) - (+q.t || 0)); }
function m6planX(c, t) { let x = c.x ?? .5; for (const q of m6sorted(c)) { if ((+q.t || 0) > t) break; if ((q.do === 'walk' || q.do === 'fly') && q.to != null) x = +q.to; } return x * W; }
function m6flipAt(segs, init, b, t) { return segs ? valueBefore(segs, 'ch.flip', init.flip, t) : (b.tl.chains['ch.flip'] ? evalChain(b.tl.chains['ch.flip'].list, b.tl.chains['ch.flip'].list.length - 1, t, b.tl.chains['ch.flip'].base) : b.tl.init.flip); }
function m6addSeg(b, key, t, d, to, ez = smo) { // a segment added to an actor whose timeline is already built
  const ch = b.tl.chains, base = key.startsWith('ch.') ? b.tl.init[key.slice(3)] : (key.endsWith('skirt') ? 1 : (b.rest[key] ?? 0));
  const c = ch[key] || (ch[key] = { list: [], base }); c.list.push({ t, d: Math.max(.01, d), to, ez }); c.list.sort((p, q) => p.t - q.t);
  c.list.forEach((s, i) => { s.from = evalChain(c.list, i - 1, s.t, c.base); });
}
function m6opts(a, patch) { // change a person's opts (held ...) and rebuild its options, keeping what the stage already worked out
  const keep = { act: a.po.act, fanSpread: a.po.fanSpread, _moods: a.po._moods };
  a.opts = { ...a.opts, ...patch }; a.po = personOpts(a.type, a.opts);
  for (const k in keep) if (keep[k] !== undefined) a.po[k] = keep[k];
}

// ---------- faces ----------
const M6K = '#120c08';
let M6RAK = null;
function m6rak() { if (!M6RAK) { const s = faceExtra({ face: 'rakshasa' }), i = s.indexOf('<path d="M36,-47'); M6RAK = i > 0 ? { eye: s.slice(0, i), mouth: s.slice(i) } : { eye: '\u0000', mouth: '\u0000' }; } return M6RAK; }
function m6monkeyBrow(fur, d = 'M20,-88 C28,-94 40,-92 46,-86') { return `<path d="${d}" fill="none" stroke="${shade(fur, -.45)}" stroke-width="4" stroke-linecap="round"/>`; }
const M6LIB_MF = '<path d="M42,-51 C40,-49 38,-49 36,-50" fill="none" stroke="#8e3328" stroke-width="2.6" stroke-linecap="round"/>';
const M6LIB_MM = `<path d="M44,-50 L36,-50" stroke="${EDGE}" stroke-width="2.2" stroke-linecap="round"/>`;
const M6MONKEY_M = '<path d="M68,-48 C60,-45 52,-45 46,-47" fill="none" stroke="#5a2a1c" stroke-width="2.4" stroke-linecap="round"/>';
const M6BIGMUST = 'M30,-56 C38,-61 48,-60 54,-55';
function m6eyeCands(o) {
  const c = [], fur = skinColor(o.skin), LF = o.female || o.child;
  for (const s of [1, 1.05]) c.push({ str: calmEye(30, -74, s), x: 30, y: -74, s, kind: 'lotus' });
  if (typeof halfEye === 'function') for (const s of [1, 1.05]) c.push({ str: halfEye(30, -74, s), x: 30, y: -74, s, kind: 'lotus' });
  c.push({ str: fierceEye(30, -76, 1.06), x: 30, y: -76, s: 1.06, kind: 'fierce' });
  c.push({ str: m6rak().eye, x: 30, y: -75, s: 1, kind: 'demon' });
  c.push({ str: calmEye(32, -78, .9) + m6monkeyBrow(fur), x: 32, y: -78, s: .9, kind: 'monkey', fur });
  c.push({ str: eyeArt(30, -74, LF ? 1.08 : 1, { lash: LF, brow: o.old ? '#e8e2d4' : M6K, browW: o.old ? 4 : 2.6, browUp: o.beard === 'full' ? 1 : 0 }), x: 30, y: -74, s: (LF ? 1.08 : 1) * .8, kind: 'lib', browC: o.old ? '#e8e2d4' : M6K, bw: o.old ? 4 : 2.6, lash: LF });
  return c;
}
function m6mouthCands() {
  return [{ str: LIPS_M, kind: 'bhakti' }, { str: LIPS_F, kind: 'bhaktiF' }, { str: M6LIB_MF, kind: 'libF' }, { str: M6LIB_MM, kind: 'bhakti' }, { str: m6rak().mouth, kind: 'demon' }, { str: M6MONKEY_M, kind: 'monkey' }];
}
// one eye (with its brow) for a mood, in the face's own coordinates; c = the eye it replaces (centre, size, kind)
function m6eye(m, c) {
  const { x, y } = c, s = c.s, R = r1, fierce = c.kind === 'fierce' || c.kind === 'demon', w = (fierce ? 9.5 : 11) * s;
  const browC = c.browC || M6K, bw = (fierce ? 4.6 : c.bw || 2.4) * s * (m === 'angry' ? 1.45 : 1);
  const iris = c.kind === 'demon' ? '#b3261e' : M6K;
  const up = m === 'fear' ? 1.6 : m === 'angry' ? .78 : 1, lo = m === 'fear' ? 1.55 : 1;
  const top = `M${R(x - w)},${R(y + 1)} C${R(x - 6 * s)},${R(y - 5.5 * s * up)} ${R(x + 5 * s)},${R(y - 6 * s * up)} ${R(x + w)},${R(y - 1 * s)}`;
  const white = `${top} C${R(x + 5 * s)},${R(y + 3.5 * s * lo)} ${R(x - 5 * s)},${R(y + 4 * s * lo)} ${R(x - w)},${R(y + 1)} Z`;
  const wing = !fierce ? `<path d="M${R(x - w)},${R(y + 1)} L${R(x - w - 7 * s)},${R(y - 2.5 * s)}" stroke="${M6K}" stroke-width="${R(2.2 * s)}" stroke-linecap="round"/>` : '';
  const B = { calm: [-8, -15, -8.5], smile: [-9, -16.5, -9.5], laugh: [-10.5, -18.5, -10.5], sad: [-7, -10, -14.5], fear: [-12, -21.5, -12.5] }[m];
  const brow = m === 'angry' ? `<path d="M${R(x - 12 * s)},${R(y - 12.5 * s)} Q${R(x)},${R(y - 11 * s)} ${R(x + 11 * s)},${R(y - 4.5 * s)}" fill="none" stroke="${browC}" stroke-width="${R(bw)}" stroke-linecap="round"/>`
    : `<path d="M${R(x - 12 * s)},${R(y + B[0] * s)} Q${R(x)},${R(y + B[1] * s)} ${R(x + 12 * s)},${R(y + B[2] * s)}" fill="none" stroke="${browC}" stroke-width="${R(bw)}" stroke-linecap="round"/>`;
  let e;
  if (m === 'laugh') { // eyes crinkled shut: an upturned lid card, laugh lines at the outer corner
    const lid = `M${R(x - w)},${R(y + 1.5 * s)} C${R(x - 5 * s)},${R(y - 6 * s)} ${R(x + 5 * s)},${R(y - 6.5 * s)} ${R(x + w)},${R(y - .5 * s)} C${R(x + 5 * s)},${R(y - 3 * s)} ${R(x - 5 * s)},${R(y - 2.4 * s)} ${R(x - w)},${R(y + 1.5 * s)} Z`;
    e = `<path d="${lid}" fill="#2a1a12" stroke="${M6K}" stroke-width="${R(1.6 * s)}" stroke-linejoin="round"/>` +
      `<path d="M${R(x - w - 1 * s)},${R(y + 3 * s)} l${R(-5 * s)},${R(1.6 * s)} M${R(x - w)},${R(y + 6 * s)} l${R(-4 * s)},${R(3.4 * s)}" stroke="#3a2418" stroke-width="${R(1.4 * s)}" stroke-linecap="round"/>` +
      `<path d="M${R(x - w + 2 * s)},${R(y + 5 * s)} C${R(x - 3 * s)},${R(y + 3 * s)} ${R(x + 4 * s)},${R(y + 3 * s)} ${R(x + w - 2 * s)},${R(y + 2 * s)}" fill="none" stroke="#3a2418" stroke-width="${R(1.2 * s)}" opacity=".7"/>`;
  } else {
    const pupil = m === 'fear' ? `<circle cx="${R(x + 2 * s)}" cy="${R(y - 1.2 * s)}" r="${R(2.5 * s)}" fill="${iris}"/>` + (c.kind === 'demon' ? `<circle cx="${R(x + 2 * s)}" cy="${R(y - 1.2 * s)}" r="${R(1.2 * s)}" fill="${M6K}"/>` : '')
      : `<circle cx="${R(x + 3.2 * s)}" cy="${R(y + (m === 'sad' ? 1.2 : m === 'angry' ? .6 : 0) * s)}" r="${R(3.3 * s)}" fill="${iris}"/>` + (c.kind === 'demon' ? `<circle cx="${R(x + 3.2 * s)}" cy="${R(y)}" r="${R(1.5 * s)}" fill="${M6K}"/>` : '');
    const lidD = m === 'angry' ? `${top} C${R(x + 4 * s)},${R(y + .8 * s)} ${R(x - 5 * s)},${R(y + 1.2 * s)} ${R(x - w)},${R(y + 1)} Z`
      : m === 'sad' ? `${top} C${R(x + 4 * s)},${R(y - 2.6 * s)} ${R(x - 5 * s)},${R(y + .4 * s)} ${R(x - w)},${R(y + 1)} Z`
      : `${top} C${R(x + 4 * s)},${R(y - 2.4 * s)} ${R(x - 5 * s)},${R(y - 2.2 * s)} ${R(x - w)},${R(y + 1)} Z`;
    e = `<path d="${white}" fill="${c.kind === 'demon' ? '#f4e8c8' : '#f1e4c4'}" stroke="${EDGE}" stroke-width="1.6"/>` + pupil +
      (m === 'fear' ? '' : `<path d="${lidD}" fill="#3a2a1e" opacity="${m === 'angry' ? .72 : .55}"/>`) +
      `<path d="${top}" fill="none" stroke="${M6K}" stroke-width="${R((m === 'fear' ? 2 : m === 'angry' ? 3 : 2.6) * s)}" stroke-linecap="round"/>` + wing;
    if (m === 'smile') e += `<path d="M${R(x - w + 1.5 * s)},${R(y + 3.2 * s)} C${R(x - 4 * s)},${R(y + 1 * s)} ${R(x + 4 * s)},${R(y + .6 * s)} ${R(x + w - 1.5 * s)},${R(y - .2 * s)}" fill="none" stroke="#3a2418" stroke-width="${R(1.5 * s)}" stroke-linecap="round"/>`;
  }
  let out = e + brow;
  if (c.kind === 'monkey') out += m6monkeyBrow(c.fur, { calm: 'M20,-88 C28,-94 40,-92 46,-86', smile: 'M20,-89.5 C28,-95.5 40,-93.5 46,-87.5', laugh: 'M20,-91 C28,-97 40,-95 46,-89', angry: 'M20,-90 C28,-92 38,-86 46,-81', sad: 'M20,-86 C28,-89 40,-94 46,-93', fear: 'M20,-92 C28,-100 40,-98 46,-90' }[m]);
  if (m === 'laugh') out += `<circle cx="${R(x - 8 * s)}" cy="${R(y + 15 * s)}" r="${R(6 * s)}" fill="#c4604a" opacity=".12"/>`;
  return out;
}
// one mouth for a mood. kind: bhakti | bhaktiF | libF (lips on the face) | demon (the tusked mouth) | monkey (on the muzzle) |
// beard (only the open mouths, drawn just under a moustache) | ravan (the open mouths under Ravan's great moustache)
function m6mouth(m, kind) {
  const F = kind === 'bhaktiF' || kind === 'libF', c = F ? '#9c2f28' : '#7a2e26', sw = F ? 3 : 2.6, o = F ? -1 : 0;
  const P = (d, w = sw, col = c) => `<path d="${d}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round"/>`;
  const open = (d, teeth) => `<path d="${d}" fill="#4a1410" stroke="${c}" stroke-width="1.6" stroke-linejoin="round"/>` + (teeth ? `<path d="${teeth}" fill="#f4ecd8"/>` : '');
  const blush = kind === 'bhaktiF' ? '<circle cx="20" cy="-58" r="6" fill="#c46a4e" opacity=".25"/>' : '';
  const sh = (d) => d.replace(/(-?\d+\.?\d*),(-?\d+\.?\d*)/g, (q, a, b) => `${r1(+a + o)},${r1(+b + o)}`);
  if (kind === 'monkey') return {
    smile: P('M69,-50 C61,-44 52,-44 46,-48', 2.4, '#5a2a1c'), sad: P('M68,-45 C60,-48 52,-48 46,-46', 2.4, '#5a2a1c'), angry: P('M68,-47 L46,-47.6', 2.8, '#5a2a1c'),
    laugh: open('M46,-48 C54,-46 62,-46 69,-50 C66,-41 55,-38.5 48.5,-43 Z', 'M47.5,-47.4 C54,-45.8 61.5,-45.8 67.6,-49 L67,-47.2 C61,-44.2 54,-44.2 48,-45.6 Z'),
    fear: '<ellipse cx="57" cy="-45" rx="3.4" ry="4" fill="#4a1410" stroke="#5a2a1c" stroke-width="1.4"/>', sing: '<ellipse cx="57" cy="-45.6" rx="4" ry="3.2" fill="#4a1410" stroke="#5a2a1c" stroke-width="1.4"/>' }[m] || '';
  if (kind === 'beard') return {
    laugh: open('M35,-49 C38.5,-47.5 43,-47.5 45.5,-49.5 C44.8,-44 41.5,-41.5 38,-42.5 C35.5,-43.5 35,-46 35,-49 Z', 'M36,-48.6 C39,-47.4 42.6,-47.4 45,-49 L44.8,-47.4 C42.4,-46.2 39,-46.2 36.2,-47.2 Z'),
    fear: '<ellipse cx="41" cy="-46" rx="3" ry="3.6" fill="#3a0c0a" stroke="#5a1e18" stroke-width="1.4"/>', sing: '<ellipse cx="41" cy="-46.4" rx="3.4" ry="2.8" fill="#3a0c0a" stroke="#5a1e18" stroke-width="1.4"/>' }[m] || '';
  if (kind === 'ravan') return {
    laugh: open('M33,-47 C37,-45.5 42,-45.5 44.5,-47 L43.8,-40.5 C40.5,-37.6 36,-38.6 34,-42.6 Z', 'M34,-46.4 C37.6,-45.2 41.6,-45.2 44.2,-46.4 L44,-44.6 C41.4,-43.6 37.6,-43.6 34.4,-44.6 Z'),
    fear: '<ellipse cx="39.5" cy="-43" rx="3" ry="3.6" fill="#3a0c0a" stroke="#5a1e18" stroke-width="1.4"/>', sing: '<ellipse cx="39.5" cy="-43.4" rx="3.4" ry="2.8" fill="#3a0c0a" stroke="#5a1e18" stroke-width="1.4"/>' }[m] || '';
  if (kind === 'demon') { const fang = '<path d="M36,-47 L40,-58 L43,-47 Z" fill="#f4ecd8" stroke="#1a120c" stroke-width="1.2"/>', q = '#3a0c0a';
    return { smile: fang + P('M33,-51 C38,-46 44,-46 48,-52', 2.6, q), angry: fang + P('M33,-49 L48,-50.6', 3, q), sad: fang + P('M33,-47.5 C38,-50.5 44,-50.5 48,-48', 2.6, q),
      laugh: open('M33,-51 C38,-49 44,-49 47.5,-51.5 C46.5,-44 41,-41.5 37,-43 C34.5,-44.5 33.4,-47.5 33,-51 Z') + '<path d="M36,-50 L38,-55 L40,-49.6 Z M43,-49.8 L45,-54.6 L46.6,-50.4 Z" fill="#f4ecd8" stroke="#1a120c" stroke-width="1"/>',
      fear: fang + '<ellipse cx="42" cy="-48.6" rx="3.2" ry="3.8" fill="#3a0c0a" stroke="#1a120c" stroke-width="1.2"/>', sing: '<ellipse cx="42" cy="-49" rx="3.6" ry="3" fill="#3a0c0a" stroke="#1a120c" stroke-width="1.2"/>' }[m] || ''; }
  const d = { // bhakti / bhaktiF / libF: lips at the edge of the profile
    smile: P(sh('M35,-52 C38,-47.5 43,-47 46.5,-51')) + P(sh('M34.6,-53.4 L33.6,-51.2'), 1.4),
    sad: P(sh('M35.5,-48 C38.5,-51 43,-51.2 46,-49.4')),
    angry: P(sh('M36,-49.2 L46,-50.6'), sw + .3) + P(sh('M36,-49.2 L34.4,-47.2'), 1.4),
    laugh: open(sh('M33.5,-52.4 C37,-51.4 42,-51.4 45,-52.4 C44.6,-47 41.8,-44.6 38.5,-45 C35.6,-45.4 34,-48.4 33.5,-52.4 Z'), sh('M34.6,-51.8 C37.5,-51 41.5,-51 44.4,-51.8 L44.2,-50 C41.5,-49.3 37.5,-49.3 34.8,-50 Z')),
    fear: `<ellipse cx="${r1(41.5 + o)}" cy="${r1(-48.8 + o)}" rx="3" ry="3.8" fill="#4a1410" stroke="${c}" stroke-width="1.4"/>`,
    sing: `<ellipse cx="${r1(41.5 + o)}" cy="${r1(-49.2 + o)}" rx="3.6" ry="2.8" fill="#4a1410" stroke="${c}" stroke-width="1.4"/>`,
  }[m];
  return d ? d + blush : '';
}
function m6findA(list, pred, out = []) { // every [list, index] whose A node passes pred (depth first)
  list.forEach((n, i) => { if (!n) return; if (n.k === 'A' && pred(n)) out.push([list, i]); else if (n.kids) m6findA(n.kids, pred, out); }); return out;
}
// inspect (and with `apply`, rig) a head: take the eye and the mouth out of the face card, put one card per mood on its own
// joint where they were (r.me.<mood> eyes, r.mm.<mood> mouths); open mouths of a bearded face go just under the moustache
function m6faceRig(kids, p, o, moods, apply) {
  let eye = null, eyeAt = null, mouth = null, mouthAt = null;
  for (const c of m6eyeCands(o)) { const f = m6findA(kids, n => n.svg.includes(c.str)); if (f.length) { eye = c; eyeAt = f[0]; break; } }
  for (const c of m6mouthCands()) { const f = m6findA(kids, n => n.svg.includes(c.str)); if (f.length) { mouth = c; mouthAt = f[0]; break; } }
  let mustAt = null; const top = kids;
  const jaw = top.findIndex(n => n && n.k === 'J' && n.name === p + 'jaw'); if (jaw >= 0) mustAt = [top, jaw + 1];
  const big = top.findIndex(n => n && n.k === 'A' && n.svg.includes(M6BIGMUST)); if (big >= 0 && (!mustAt || big > mustAt[1])) mustAt = [top, big];
  const beardKind = big >= 0 ? 'ravan' : 'beard';
  const info = { eye: !!eye, mouth: !!mouth, beard: !!mustAt };
  if (!apply || !(eye || mouth || mustAt)) return info;
  const ins = []; // [list, index, node]
  if (eye) { const [l, i] = eyeAt; l[i] = A(l[i].svg.split(eye.str).join('')); for (const m of moods) if (m !== 'sing') ins.push([l, i + 1, J(p + 'me.' + m, 0, 0, 0, [A(m === 'calm' ? eye.str : m6eye(m, eye))])]); }
  if (mouth) { const [l, i] = mouthAt; l[i] = A(l[i].svg.split(mouth.str).join(''));
    for (const m of moods) { if (mustAt && OPEN_MOUTH.has(m)) continue; const art = m === 'calm' ? mouth.str : m6mouth(m, mouth.kind); if (art) ins.push([l, i + 1, J(p + 'mm.' + m, 0, 0, 0, [A(art)])]); } }
  if (mustAt) for (const m of moods) if (OPEN_MOUTH.has(m)) { const art = mouth && mouth.kind === 'demon' ? m6mouth(m, 'demon') : m6mouth(m, beardKind); if (art) ins.push([mustAt[0], mustAt[1] + 1, J(p + 'mm.' + m, 0, 0, 0, [A(art)])]); }
  ins.sort((q, r) => r[1] - q[1]); for (const [l, i, n] of ins) l.splice(i, 0, n); // from the back, so earlier indices stay true
  return info;
}
function m6headJ(b, p) { for (const n of [...b.main, ...b.back]) { const h = findJ(n, p + 'head'); if (h) return h; } return null; }

// ---------- the pour stream (a live draw on the held kalash): water falls from the lip in screen space ----------
function m6pourStream(p) {
  return Lv((ctx, pose, m) => {
    const k = +(pose[p + 'pourK'] || 0); if (!(k > .01)) return;
    const t = pose._t || 0, u = mscale(m), L = (pose[p + 'pourL'] || 1) * 300 * u;
    const [mx, my] = mapp(m, 18, 20), [ax, ay] = mapp(m, 1, 0), [ox, oy] = mapp(m, 0, 0), dx = Math.sign(ax - ox) || 1;
    const pts = []; for (let i = 0; i <= 14; i++) { const s = i / 14; pts.push([mx + dx * L * .16 * Math.sqrt(s) * k, my + L * (.12 * s + .88 * s * s)]); }
    const a0 = ctx.globalAlpha; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const line = () => { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (const q of pts.slice(1)) ctx.lineTo(q[0], q[1]); };
    ctx.globalAlpha = a0 * .55 * k; ctx.strokeStyle = '#9fc6d8'; ctx.lineWidth = 13 * u; line(); ctx.stroke();
    ctx.globalAlpha = a0 * .8 * k; ctx.strokeStyle = '#dff0f6'; ctx.lineWidth = 6 * u; line(); ctx.stroke();
    ctx.setLineDash([16 * u, 22 * u]); ctx.lineDashOffset = -t * 260 * u; ctx.globalAlpha = a0 * .95 * k; ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2.6 * u; line(); ctx.stroke(); ctx.setLineDash([]);
    const [ex, ey] = pts[pts.length - 1]; // the splash: a flat ring and a few drops that leap and fall
    ctx.globalAlpha = a0 * .6 * k; ctx.strokeStyle = '#e6f4f8'; ctx.lineWidth = 2.4 * u; ctx.beginPath(); ctx.ellipse(ex, ey, 22 * u * (1 + .15 * Math.sin(t * 9)), 6 * u, 0, 0, Math.PI * 2); ctx.stroke();
    ctx.fillStyle = '#eef8fb'; for (let i = 0; i < 6; i++) { const ph = ((t * 1.7 + i / 6) % 1), dxp = (i - 2.5) * 9 * u, h = 26 * u * Math.sin(Math.PI * ph); ctx.globalAlpha = a0 * .8 * k * (1 - ph); ctx.beginPath(); ctx.arc(ex + dxp * ph * 1.6, ey - h, 2.8 * u, 0, Math.PI * 2); ctx.fill(); }
    ctx.restore(); ctx.globalAlpha = a0;
  });
}

// ---------- people: wrappers ----------
const _m6build = buildPerson;
buildPerson = function (p, o) {
  const b = _m6build(p, o);
  if (o._moods && o._moods.length) { const hj = m6headJ(b, p); if (hj) m6faceRig(hj.kids, p, o, o._moods, true); }
  if (o._pour) { let hj = null; for (const n of b.main) hj = hj || findJ(n, p + 'held'); if (hj) hj.kids.push(m6pourStream(p)); }
  return b;
};
const _m6rest = personRest;
personRest = function (p, o, mode = 'stand') { // a receiver waits empty-handed: its arm rests as with no item, the item angle is kept for later
  if (!o._recv) { const P = _m6rest(p, o, mode); if (['arrow', 'baan', 'bana', 'shara'].includes(o.held) && mode === 'stand' && (!o.pose || o.pose === 'stand')) { P[p + 'fua'] = -18; P[p + 'ffa'] = -66; P[p + 'held'] = 84; } return P; }
  const P0 = _m6rest(p, { ...o, held: 'none', _recv: false }, mode), P1 = _m6rest(p, { ...o, _recv: false }, mode);
  P0[p + 'held'] = P1[p + 'held'] ?? 0; return P0;
};

// ---------- held "arrow": one arrow in the fist, point up ----------
function m6arrowArt() { // pointing +x, the point at (0,0), the nock at (-196,0)
  const fl = (y, c) => piece(`M-196,0 L-150,0 C-160,${y * .5} -176,${y} -196,${y * 1.1} Z`, c, { cw: 2.4, ew: 1.4, sh: false, extra: `<path d="M-190,${r1(y * .8)} L-156,${r1(y * .15)}" stroke="#00000030" stroke-width="1"/>` });
  return fl(-15, '#c0392b') + fl(15, '#efe6cf') + piece('M-200,-3.6 L-28,-3.6 L-28,3.6 L-200,3.6 Z', '#8a5a2c', { cw: 3, ew: 1.6, sh: false, extra: '<path d="M-200,0 H-30" stroke="#c9944e" stroke-width="1.2"/><path d="M-60,-3.6 V3.6 M-150,-3.6 V3.6" stroke="#d8a443" stroke-width="2.4"/>' }) +
    piece('M0,0 L-30,-10 L-24,0 L-30,10 Z', 'url(#steel)', { cw: 3, ew: 1.6, sh: false, extra: '<path d="M-2,0 L-26,0" stroke="#8d8676" stroke-width="1.2"/>' }) + piece('M-206,-5 L-196,-5 L-196,5 L-206,5 Z', '#3a2410', { cw: 2, ew: 1.2, sh: false });
}
const _m6heldArt = heldArt;
heldArt = function (kind, o, p = '') {
  if (kind === 'arrow' || kind === 'baan' || kind === 'bana' || kind === 'shara') return T(0, 100, [A(`<g transform="translate(0,-128) rotate(-90)">${m6arrowArt()}</g>`)]);
  return _m6heldArt(kind, o, p);
};

// ---------- the cast hook: what each actor needs before its timeline is built ----------
window.PS_HOOKS = window.PS_HOOKS || { idle: [] };
PS_HOOKS.cast = PS_HOOKS.cast || [];
PS_HOOKS.cast.push((a, c, s) => {
  const reg = m6reg(s); reg[a.id] = a; a._shot = s;
  const acts = m6sorted(c), person = !!a.po;
  // the bee: hovers at .4 of the frame unless the plan places it; a path makes it turn both ways
  if (ANIMALS[a.type] && ANIMALS[a.type] === ANIMALS.bee) { if (c.y == null) a.yFeet = .4 * H; if (Array.isArray(a.opts && a.opts.path) || acts.some(q => q.do === 'fly' || q.do === 'walk')) a.needs = [1, -1]; }
  // pairs: who reaches for me in this shot
  for (const e of Array.isArray(s.cast) ? s.cast : []) {
    if (!e || e === c) continue;
    for (const q of m6sorted(e)) {
      if (!PAIR[q.do] || q.with !== a.id) continue;
      a.needs = [1, -1];
      if ((q.do === 'carry' || q.do === 'embrace') && c.z == null) a.z = Math.max(a.z, (+e.z || 0) + .01); // in front: its face and arms read over the other
      if (q.do === 'carry') { a.layer = e.layer != null ? clamp(+e.layer, 1, 3) : 2; }
      if (q.do === 'give' && person) { const giver = e.type && isPerson(e.type) ? personOpts(e.type, { ...(CHAR[e.id] ? CHAR[e.id].opts : {}), ...(e.opts || {}) }) : null; const item = q.item || (giver && giver.held);
        if (item && item !== 'none') { m6opts(a, { held: item }); a.po._recv = true; } }
    }
  }
  const pend = reg._pend[a.id]; if (pend && pend.length) { a._actions = [...(Array.isArray(c.actions) ? c.actions : []), { do: '_passive', t: 0, _list: pend.slice() }]; pend.length = 0; }
  if (!person) { for (const q of acts) if (['mood', 'sing', 'weep', 'pour', 'embrace', 'carry', 'give'].includes(q.do)) warn(`${q.do} needs a person (${a.id})`); return; }
  // items the actor must hold
  for (const q of acts) {
    if (q.do === 'give') { const item = q.item || a.po.held; if (!item || item === 'none') warn(`give: ${a.id} holds nothing; set item`); else if (a.po.held !== item || a.po._recv) { m6opts(a, { held: item }); a.po._recv = false; } }
    if (q.do === 'pour') { if (!['kalash', 'amrit'].includes(a.po.held)) m6opts(a, { held: 'kalash' }); a.po._pour = true; a.opts = { ...a.opts, _pour: true }; }
  }
  // faces: the moods this figure needs in this shot, and when each one starts
  const type = a.po.type; let init = a.opts.mood; if (init != null && !MOODS.includes(init)) { warn(`mood "${init}" unknown (${a.id}); using calm`); init = 'calm'; }
  init = init || 'calm'; if (init === 'fear' && NO_FEAR.has(type)) { warn(`a deity never shows fear (${a.id}); calm`); init = 'calm'; }
  const ev = []; let cur = init, sing = false;
  for (const q of acts) {
    const t = +q.t || 0;
    if (q.do === 'mood') { let to = q.to; if (!MOODS.includes(to)) { warn(`mood to "${to}" unknown (${a.id}); skipped`); continue; } if (to === 'fear' && NO_FEAR.has(type)) { warn(`a deity never shows fear (${a.id}); skipped`); continue; } ev.push({ t, to, d: +q.dur > 0 ? +q.dur : .35 }); cur = to; }
    if (q.do === 'weep') { const hold = +q.dur > 0 ? +q.dur : 2.4, back = cur; ev.push({ t: t + .15, to: 'sad', d: .4 }, { t: t + .6 + hold, to: back, d: .5 }); }
    if (q.do === 'sing') sing = true;
  }
  ev.sort((p, q) => p.t - q.t);
  const used = new Set([init, ...ev.map(e => e.to)]);
  if (used.size > 1 || init !== 'calm' || sing) {
    const moods = [...MOODS.filter(m => used.has(m)), ...(sing ? ['sing'] : [])], kids = headTree('r.', a.po), info = m6faceRig(kids, 'r.', a.po, moods, false);
    if (!info.eye && !info.mouth && !info.beard) { warn(`${type} has no face rig for moods; mood skipped (${a.id})`); return; }
    a.po._moods = moods; a.opts = { ...a.opts, _moods: moods.join(',') }; a._moodTL = { init, ev };
  }
});

// ---------- actions ----------
const M6ARM = ['fua', 'ffa', 'bua', 'bfa', 'torso', 'head', 'held'];
function m6step(ctx, toX, t) { // walk to toX (no turn back afterwards); returns the arrival time
  const { a, seg, adds, segs, init } = ctx, from = valueBefore(segs, 'ch.x', init.x, t), dist = Math.abs(toX - from); if (dist < 6) return t;
  const d = Math.max(.6, dist / ((a.rides ? 230 : 165) * U)), dir = Math.sign(toX - from), f = valueBefore(segs, 'ch.flip', init.flip, t); let t0 = t;
  if (Math.sign(f) !== dir) { seg('ch.flip', t, .35, dir); t0 += .2; } seg('ch.x', t0, d, toX, cruise); adds.push({ t: t0, d, kind: 'walk' }); return t0 + d;
}
function m6face(ctx, dir, t) { const f = valueBefore(ctx.segs, 'ch.flip', ctx.init.flip, t); if (Math.sign(f) !== dir) { ctx.seg('ch.flip', t, .3, dir); return t + .3; } return t; }
function m6partner(ctx, verb) {
  const { a, ac } = ctx, s = a._shot; if (!ctx.pj) { warn(`${verb} needs a person (${a.id})`); return null; }
  const pe = s && ac.with ? m6entry(s, ac.with) : null; if (!pe) { warn(`${verb}: no cast member "${ac.with}" in this shot (${a.id})`); return null; }
  return pe;
}
// a reaction the partner plays: straight into its timeline when it is built already, else when it is built
function m6tell(a, id, req) {
  const s = a._shot, reg = m6reg(s), b = reg[id];
  if (b && b.tl) { m6passive(b, req, (k, t, d, to, ez) => m6addSeg(b, k, t, d, to, ez), b.tl.adds, k => b.rest[k] ?? 0, t => m6flipAt(null, null, b, t)); }
  else (reg._pend[id] = reg._pend[id] || []).push(req);
}
function m6passive(b, q, seg, adds, rv, flipAt, init) {
  const pj = 'r.'; if (!b.po) return; init = init || b.tl.init;
  const turn = (dir, t) => { if (Math.sign(flipAt(t)) !== dir) seg('ch.flip', t - .3, .3, dir); };
  if (q.kind === 'embraced') { // turn to the one who comes, lean in, arms round
    turn(q.dir, q.t - .1); const u = q.up;
    seg(pj + 'torso', q.t, u, rv(pj + 'torso') + 6); seg(pj + 'head', q.t, u, 9); seg(pj + 'fua', q.t, u, -66); seg(pj + 'ffa', q.t, u, -48); seg(pj + 'bua', q.t, u, -58); seg(pj + 'bfa', q.t, u, -40);
    for (const k of ['torso', 'head', 'fua', 'ffa', 'bua', 'bfa']) seg(pj + k, q.t + u + q.d, .6, rv(pj + k));
  }
  if (q.kind === 'carried') { // a child sits on the arm facing the carrier; a lying figure keeps its pose across both arms
    b._carry = { by: q.by, t: q.t, d: q.d, lying: !!(b.po.hipPivot || Math.abs(init.rot) > 40), x0: null };
    if (!b._carry.lying) { const d = q.d; turn(q.dir, q.t); seg(pj + 'fth', q.t, d, -84); seg(pj + 'fsh', q.t, d, 92); seg(pj + 'bth', q.t, d, -76); seg(pj + 'bsh', q.t, d, 96); seg(pj + 'skirt', q.t, d, .62);
      seg(pj + 'fua', q.t, d, -30); seg(pj + 'ffa', q.t, d, -44); seg(pj + 'bua', q.t, d, 138); seg(pj + 'bfa', q.t, d, -36); seg(pj + 'head', q.t, d, -4); }
  }
  if (q.kind === 'receive') { // face the giver, reach out, take it, bring it in to the carrying pose of that item
    turn(q.dir, q.tg - .1); seg(pj + 'fua', q.tg, .6, -58); seg(pj + 'ffa', q.tg, .6, -30); seg(pj + 'held', q.tg, .6, 88);
    const P1 = _m6rest(pj, { ...b.po, _recv: false }, 'stand'); for (const k of ['fua', 'ffa', 'held']) seg(pj + k, q.th + .3, .7, P1[pj + k] ?? 0);
    b._recv = { th: q.th };
  }
}
window.PS_ACTIONS = window.PS_ACTIONS || {};
Object.assign(window.PS_ACTIONS, {
  mood: () => { }, // read from the plan by the cast hook (a.po._moods / a._moodTL)
  _passive: ctx => { for (const q of ctx.ac._list || []) m6passive(ctx.a, q, ctx.seg, ctx.adds, ctx.rv, t => valueBefore(ctx.segs, 'ch.flip', ctx.init.flip, t), ctx.init); },
  sing: ctx => { if (!ctx.pj) return warn(`sing needs a person (${ctx.a.id})`); ctx.adds.push({ t: ctx.t, d: ctx.dur || 2.4, kind: 'sing' }); },
  weep: ctx => { // head bowed, the hand to the face (the free hand when the front one holds a weapon), shoulders shake
    const { pj, t, seg, rv, adds, a } = ctx; if (!pj) return warn(`weep needs a person (${a.id})`);
    const hold = ctx.dur || 2.4, sd = ctx.side === 'b' || ctx.armed ? 'b' : 'f', u = .6;
    seg(pj + 'torso', t, u, (a.po.stoop || 0) + 10); seg(pj + 'head', t, u, 18);
    if (sd === 'f') { seg(pj + 'fua', t, u, -96); seg(pj + 'ffa', t, u, -118); seg(pj + 'held', t, u, rv(pj + 'held') + 40); } else { seg(pj + 'bua', t, u, -104); seg(pj + 'bfa', t, u, -112); }
    adds.push({ t: t + u, d: hold, kind: 'sob' });
    for (const k of ['torso', 'head', sd + 'ua', sd + 'fa', ...(sd === 'f' ? ['held'] : [])]) seg(pj + k, t + u + hold, .7, rv(pj + k));
  },
  pour: ctx => { // the kalash is raised and tipped, water runs for the hold, then the arm comes back
    const { pj, t, seg, rv, a, ac } = ctx; if (!pj) return warn(`pour needs a person (${a.id})`);
    const d = ctx.dur || 2.6; seg(pj + 'fua', t, .6, -76); seg(pj + 'ffa', t, .6, -40); seg(pj + 'torso', t, .6, (a.po.stoop || 0) + 5); seg(pj + 'head', t, .6, 6);
    for (const k of ['fua', 'ffa', 'torso', 'head']) seg(pj + k, t + d, .7, rv(pj + k));
    (a._pours = a._pours || []).push({ t, d, len: +ac.amount > 0 ? +ac.amount : 1 });
  },
  embrace: ctx => {
    const pe = m6partner(ctx, 'embrace'); if (!pe) return; const { a, t, seg, rv, pj } = ctx;
    const bx = m6planX(pe, t), ax = valueBefore(ctx.segs, 'ch.x', ctx.init.x, t), dir = Math.sign(bx - ax) || a.facing, gap = 150 * a.scale;
    const ta = Math.abs(bx - dir * gap - ax) > 8 ? m6step(ctx, bx - dir * gap, t) : m6face(ctx, dir, t), u = .6, hold = ctx.dur || 2.4;
    seg(pj + 'fua', ta, u, -82); seg(pj + 'ffa', ta, u, -42); seg(pj + 'bua', ta, u, -74); seg(pj + 'bfa', ta, u, -36); seg(pj + 'torso', ta, u, rv(pj + 'torso') + 8); seg(pj + 'head', ta, u, 12);
    if (a.po.held && a.po.held !== 'none') seg(pj + 'held', ta, u, rv(pj + 'held'));
    for (const k of ['fua', 'ffa', 'bua', 'bfa', 'torso', 'head']) seg(pj + k, ta + u + hold, .6, rv(pj + k));
    m6tell(a, pe.id, { kind: 'embraced', t: ta, up: u, d: hold, dir: -dir });
  },
  carry: ctx => {
    const pe = m6partner(ctx, 'carry'); if (!pe) return; const { a, t, seg, rv, pj } = ctx;
    const bx = m6planX(pe, t), ax = valueBefore(ctx.segs, 'ch.x', ctx.init.x, t), dir = Math.sign(bx - ax) || a.facing, gap = 70 * a.scale;
    const ta = Math.abs(bx - dir * gap - ax) > 8 ? m6step(ctx, bx - dir * gap, t) : m6face(ctx, dir, t);
    const bend = .55, lift = ctx.dur || 1.0; // stoop and reach down, then straighten with the arms holding
    seg(pj + 'torso', ta, bend, (a.po.stoop || 0) + 30); seg(pj + 'head', ta, bend, 14); seg(pj + 'fua', ta, bend, -44); seg(pj + 'ffa', ta, bend, -24); seg(pj + 'bua', ta, bend, -40); seg(pj + 'bfa', ta, bend, -30);
    seg(pj + 'torso', ta + bend, lift, (a.po.stoop || 0) + 2); seg(pj + 'head', ta + bend, lift, 4); seg(pj + 'fua', ta + bend, lift, -34); seg(pj + 'ffa', ta + bend, lift, -78); seg(pj + 'bua', ta + bend, lift, -56); seg(pj + 'bfa', ta + bend, lift, -64);
    a._carrying = true; m6tell(a, pe.id, { kind: 'carried', by: a.id, t: ta + bend * .6, d: lift + bend * .4, dir });
  },
  give: ctx => {
    const pe = m6partner(ctx, 'give'); if (!pe) return; const { a, t, seg, rv, pj } = ctx;
    const bx = m6planX(pe, t), ax = valueBefore(ctx.segs, 'ch.x', ctx.init.x, t), dir = Math.sign(bx - ax) || a.facing, gap = 196 * a.scale;
    const far = Math.abs(bx - ax) > gap + 8, tg = far ? m6step(ctx, bx - dir * gap, t) : m6face(ctx, dir, t), th = tg + .8;
    seg(pj + 'fua', tg, .6, -60); seg(pj + 'ffa', tg, .6, -28); seg(pj + 'held', tg, .6, 88);
    const P0 = _m6rest(pj, { ...a.po, held: 'none', _recv: false }, 'stand'); for (const k of ['fua', 'ffa']) seg(pj + k, th + .25, .6, P0[pj + k] ?? 0);
    a._give = { th }; m6tell(a, pe.id, { kind: 'receive', tg: tg + .1, th, dir: -dir });
  },
});

// ---------- every frame: moods, singing, sobbing, pouring, the hand-over, the carried figure ----------
PS_HOOKS.idle.push((a, P, tau, add, sn, ch) => {
  const rp = 'r.', o = a.po;
  if (o && o._moods && a._moodTL) {
    const tl = a._moodTL; let cur = tl.init, prev = cur, k = 1;
    for (const e of tl.ev) { if (tau < e.t) break; prev = k < 1 ? (k < .5 ? prev : cur) : cur; cur = e.to; k = clamp((tau - e.t) / e.d, 0, 1); }
    const w = {}; for (const m of MOODS) w[m] = 0; w[cur] += k; w[prev] += 1 - k;
    let so = 0; for (const ad of a.tl.adds) if (ad.kind === 'sing') { const u = (tau - ad.t) / ad.d; if (u >= 0 && u <= 1) { const env = u < .1 ? u / .1 : u > .9 ? (1 - u) / .1 : 1; so = Math.max(so, env * (.5 - .5 * Math.cos(2 * Math.PI * 2.1 * (tau - ad.t)))); add(rp + 'head', 3.5 * env * Math.sin(2 * Math.PI * .55 * (tau - ad.t))); add(rp + 'torso', .9 * env * Math.sin(2 * Math.PI * .55 * (tau - ad.t) + .6)); } }
    for (const m of o._moods) { if (m === 'sing') { P[rp + 'mm.sing'] = { a: 0, o: so }; continue; } P[rp + 'me.' + m] = { a: 0, o: w[m] }; P[rp + 'mm.' + m] = { a: 0, o: w[m] * (1 - so) }; }
    if (w.laugh > 0) { add(rp + 'head', w.laugh * (-3 + 2.4 * Math.sin(2 * Math.PI * 3.4 * tau))); add(rp + 'torso', w.laugh * .9 * Math.sin(2 * Math.PI * 3.4 * tau + .5)); ch.dy -= w.laugh * 1.4 * Math.abs(Math.sin(2 * Math.PI * 1.7 * tau)); }
    if (w.sad > 0) add(rp + 'head', 5 * w.sad); if (w.fear > 0) { add(rp + 'torso', -4 * w.fear); add(rp + 'head', -3 * w.fear); } if (w.angry > 0) add(rp + 'head', 2 * w.angry);
  } else if (o) for (const ad of a.tl.adds) if (ad.kind === 'sing') { const u = (tau - ad.t) / ad.d; if (u >= 0 && u <= 1) add(rp + 'head', 3.5 * Math.sin(2 * Math.PI * .55 * (tau - ad.t))); } // a face with no rig still sways
  if (o) for (const ad of a.tl.adds) if (ad.kind === 'sob') { const u = (tau - ad.t) / ad.d; if (u >= 0 && u <= 1) { const env = Math.min(1, u / .1, (1 - u) / .1); add(rp + 'torso', 1.4 * env * Math.max(0, Math.sin(2 * Math.PI * 2.4 * (tau - ad.t)))); add(rp + 'head', 1.2 * env * Math.sin(2 * Math.PI * 2.4 * (tau - ad.t) + 1)); } }
  // pour: the kalash tips to ~110 degrees in the world and the water runs
  if (o && a._pours && typeof P[rp + 'held'] === 'number') for (const q of a._pours) {
    const x = tau - q.t; if (x < 0 || x > q.d + .8) continue; const e = smo(Math.min((x - .3) / .6, (q.d + .7 - x) / .6));
    const world = (ch.rot || 0) + (P[rp + 'torso'] || 0) + (P[rp + 'fua'] || 0) + (P[rp + 'ffa'] || 0); P[rp + 'held'] = lerp(P[rp + 'held'], 110 - world, e);
    P[rp + 'pourK'] = smo(Math.min((x - .75) / .3, (q.d + .2 - x) / .3)); P[rp + 'pourL'] = q.len;
  }
  // give: the item leaves the giver's hand and appears in the receiver's at the hand-over
  if (o && typeof P[rp + 'held'] === 'number' && ((a._give && tau >= a._give.th) || (a._recv && tau < a._recv.th))) P[rp + 'held'] = { a: P[rp + 'held'], o: 0 };
  // carried: follow the carrier (its hands), facing it; the lift blends from where the figure stood
  const cy = a._carry; if (cy && tau >= cy.t) {
    const by = m6reg(a._shot)[cy.by]; if (!by || by._carry) return;
    const st = actorState(by, tau), f = clamp(st.ch.flip, -1, 1), k = smo((tau - cy.t) / cy.d);
    const lying = cy.lying, ox = lying ? 96 : 64, fy = lying ? -118 : -14;
    const hipY = by.yFeet + (st.ch.dy - PERSON_FOOT + fy) * by.scale, tx = st.ch.x + f * ox * by.scale, tdy = (hipY - a.yFeet) / a.scale + PERSON_FOOT;
    ch.x = lerp(ch.x, tx, k); ch.dy = lerp(ch.dy, tdy, k);
    if (!lying) { if (k > .5) ch.flip = f; ch.rot = lerp(ch.rot, (st.ch.rot || 0) * .6, k); }
    else ch.rot = lerp(ch.rot, Math.sign(ch.rot || -1) * 82, k);
  }
});

// ---------- the bee (bhramara): striped body, glassy wings on pins, hovers; opts.path [[x, y], ...] loops (opts.loop s) ----------
function buildBee(p, o = {}) {
  const gold = '#e8b030', dark = '#2a1a10';
  const abd = 'M-6,-14 C-24,-20 -48,-16 -58,-2 C-62,8 -52,18 -34,18 C-18,18 -6,12 -2,4 Z';
  let st = ''; for (const x of [-46, -32, -18]) st += `<path d="M${x},-18 C${x - 5},-6 ${x - 5},8 ${x},18" stroke="${dark}" stroke-width="7" fill="none"/>`;
  const id = uid('bee');
  const body = `<clipPath id="${id}"><path d="${abd}"/></clipPath>` + piece(abd, gold, { cw: 3, ew: 1.8, extra: `<g clip-path="url(#${id})">${st}</g><path d="M-54,-4 L-66,0 L-54,4 Z" fill="${dark}"/>` }) +
    piece('M-8,-14 C4,-20 18,-14 18,0 C18,12 4,16 -8,12 C-12,6 -12,-8 -8,-14 Z', '#5a3a1a', { cw: 3, ew: 1.8, extra: '<path d="M-4,-10 l-2,-4 M3,-12 l0,-4 M10,-10 l2,-4" stroke="#d8a443" stroke-width="1.4"/>' }) +
    piece('M16,-8 C22,-14 34,-12 36,-2 C38,8 28,12 20,10 C14,8 12,-2 16,-8 Z', dark, { cw: 3, ew: 1.8, extra: '<circle cx="28" cy="-3" r="3.4" fill="#f3cd7a"/><circle cx="29" cy="-3.6" r="1.2" fill="#fff"/>' }) +
    '<path d="M24,-10 C26,-24 34,-30 42,-30 M20,-10 C18,-26 22,-34 28,-38" fill="none" stroke="#2a1a10" stroke-width="2" stroke-linecap="round"/><circle cx="42" cy="-30" r="2.6" fill="#2a1a10"/><circle cx="28" cy="-38" r="2.6" fill="#2a1a10"/>' +
    '<path d="M-2,12 L-8,26 M6,12 L4,27 M12,10 L16,24" stroke="#2a1a10" stroke-width="2.2" stroke-linecap="round"/>';
  const wing = c => piece('M0,0 C-14,-20 -18,-50 -4,-58 C10,-62 20,-40 16,-18 C14,-8 8,-2 0,0 Z', c, { card: '#fff8e6', cw: 2.4, ew: 1.4, sh: false, to: .25, extra: '<path d="M0,-2 C-4,-20 -6,-38 -4,-52 M2,-6 C8,-18 12,-30 12,-40" stroke="#8aa8b8" stroke-width="1" fill="none" opacity=".7"/>' });
  return { back: [J(p + 'w1', -2, -12, 0, [A(`<g opacity=".72">${wing('#d6ecf4')}</g>`)])], main: [A(body), J(p + 'w2', 2, -12, 0, [A(`<g opacity=".8">${wing('#e8f6fa')}</g>`)])], foot: 0, pivot: [0, 0], height: 70 };
}
ANIMALS.bee = { build: buildBee, rest: p => ({ [p + 'w1']: -24, [p + 'w2']: 14 }), scale: .7, label: 'Bee (bhramara)' };
ANIMALS.bhramara = ANIMALS.bhramar = ANIMALS.bhanwara = ANIMALS.bhaunra = ANIMALS.bumblebee = ANIMALS.bee;
PS_HOOKS.idle.push((a, P, tau, add, sn, ch) => {
  if (a.po || ANIMALS[a.type] !== ANIMALS.bee) return; const mp = 'm.', ph = a.phase || 0, f = Math.sin(2 * Math.PI * 7.5 * tau + ph);
  P[mp + 'w1'] = -24 + 30 * f; P[mp + 'w2'] = 14 - 34 * f;
  const path = a.opts && a.opts.path;
  if (Array.isArray(path) && path.length > 1 && path.every(q => Array.isArray(q) && q.length >= 2)) { // a smooth closed loop through the points
    const n = path.length, per = +a.opts.loop > 0 ? +a.opts.loop : 1.6 * n, u = ((tau / per) % 1 + 1) % 1 * n, i = Math.floor(u), q = u - i, g = j => path[((j % n) + n) % n];
    const cr = (k) => { const p0 = g(i - 1)[k], p1 = g(i)[k], p2 = g(i + 1)[k], p3 = g(i + 2)[k]; return .5 * (2 * p1 + (-p0 + p2) * q + (2 * p0 - 5 * p1 + 4 * p2 - p3) * q * q + (-p0 + 3 * p1 - 3 * p2 + p3) * q * q * q); };
    const x = cr(0) * W, y = cr(1) * H, dx = (g(i + 1)[0] - g(i)[0]); ch.x = x; ch.dy = (y - a.yFeet) / a.scale; if (Math.abs(dx) > .002) ch.flip = Math.sign(dx);
  }
  ch.dy += 9 * Math.sin(2 * Math.PI * tau / 1.05 + ph); ch.x += 7 * U * Math.sin(2 * Math.PI * tau / 1.7 + ph); ch.rot += 7 * Math.sin(2 * Math.PI * tau / .9 + ph);
});

// ---------- the arrow piece: flies from (x0, y0) to (x, y) at t (dur s, arc) and sticks quivering; without x0 it stands stuck ----------
// {x, y, x0, y0, t, dur, arc, angle (stuck, degrees), stick: false (fades on arrival), scale, layer}
PROPS.arrow = (o, S, P, rnd) => {
  const k = SC(o) * 1.15, x1 = X(o, .62), y1 = Y(o, .55), fly = o.x0 != null, x0 = fly ? +o.x0 * W : x1, y0 = fly ? (o.y0 ?? o.y ?? .55) * H : y1;
  const t0 = +o.t || 0, d = +o.dur > 0 ? +o.dur : .55, arc = (o.arc ?? .05) * H, ang = (+o.angle || 0) * Math.PI / 180;
  const trail = Lv((ctx, pose) => { const v = +(pose[P + 'tr'] || 0); if (!(v > .01)) return; const L0 = -200 * k, L1 = L0 - 300 * k * v, g = ctx.createLinearGradient(L1, 0, L0, 0); g.addColorStop(0, 'rgba(255,236,190,0)'); g.addColorStop(1, `rgba(255,236,190,${.5 * v})`); ctx.fillStyle = g; ctx.fillRect(L1, -5 * k, L0 - L1, 10 * k); });
  const at = u => [lerp(x0, x1, u), lerp(y0, y1, u) - arc * 4 * u * (1 - u)];
  const dirAt = u => { const [ax, ay] = at(Math.max(0, u - .02)), [bx, by] = at(Math.min(1, u + .02)); return Math.atan2(by - ay, bx - ax); };
  const endA = fly ? dirAt(1) : ang;
  return { layer: o.layer ?? 2, nodes: [J(P + 'ar', 0, 0, 0, [trail, T(0, 0, [A(fx(m6arrowArt()))], k, k)])], anim: (t, p) => {
    if (!fly) { p[P + 'ar'] = { a: endA * 180 / Math.PI, x: x1, y: y1 }; return; }
    if (t < t0) { p[P + 'ar'] = { a: 0, x: x0, y: y0, o: 0 }; return; }
    const u = clamp((t - t0) / d, 0, 1);
    if (u < 1) { const [x, y] = at(u); p[P + 'ar'] = { a: dirAt(u) * 180 / Math.PI, x, y }; p[P + 'tr'] = Math.sin(Math.PI * Math.min(1, u * 1.4)); return; }
    const dt = t - t0 - d, al = o.stick === false ? clamp(1 - dt / .3, 0, 1) : 1;
    p[P + 'ar'] = { a: endA * 180 / Math.PI + 4 * Math.exp(-dt * 5) * Math.sin(dt * 46), x: x1, y: y1, o: al };
  } };
};
Object.assign(PROP_ALIAS, { baan: 'arrow', bana: 'arrow', shara: 'arrow', teer: 'arrow' });

// ---------- the petal join: the new scene opens through a lotus of petals, gold at the edges, petals drifting down ----------
let M6PB = null;
window.PS_PETAL = function (ctx, B, p, seed) {
  if (!M6PB || M6PB.width !== W || M6PB.height !== H) M6PB = new OffscreenCanvas(W, H);
  const mx = M6PB.getContext('2d'), cx = W / 2, cy = H * .46, R = Math.hypot(W, H) * .56, e = easeIO(clamp(p, 0, 1)), rot = (seed % 360) + 24 * e;
  const petals = (c, grow) => { const n = 8; c.beginPath(); c.arc(cx, cy, R * Math.pow(e, 1.25) * .95 * grow, 0, Math.PI * 2);
    for (let i = 0; i < n; i++) { const a = (rot + i * 360 / n) * Math.PI / 180, L = R * 1.22 * e * grow, wd = L * .3, ca = Math.cos(a), sa = Math.sin(a), px = (u, v) => [cx + ca * u - sa * v, cy + sa * u + ca * v];
      const [x0, y0] = px(0, 0), [x1, y1] = px(L * .45, -wd), [x2, y2] = px(L, 0), [x3, y3] = px(L * .45, wd); c.moveTo(x0, y0); c.quadraticCurveTo(x1, y1, x2, y2); c.quadraticCurveTo(x3, y3, x0, y0); } };
  mx.setTransform(1, 0, 0, 1, 0, 0); mx.globalCompositeOperation = 'source-over'; mx.globalAlpha = 1; mx.clearRect(0, 0, W, H);
  mx.fillStyle = '#fff'; petals(mx, 1); mx.fill('nonzero'); mx.globalCompositeOperation = 'source-in'; mx.drawImage(B, 0, 0); mx.globalCompositeOperation = 'source-over';
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const glow = Math.sin(Math.PI * clamp(p, 0, 1));
  ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = .5 * glow; ctx.filter = `blur(${22 * U}px)`; ctx.fillStyle = '#ffcf7a'; petals(ctx, 1.1); ctx.fill('nonzero'); ctx.filter = 'none'; // a warm glow ahead of the opening
  ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1; ctx.fillStyle = '#3b2608'; petals(ctx, 1.06); ctx.fill('nonzero'); // the dark card line
  const gg = ctx.createRadialGradient(cx, cy, 0, cx, cy, R * 1.3); gg.addColorStop(0, '#f1cd7c'); gg.addColorStop(.6, '#c88f34'); gg.addColorStop(1, '#8d5d1f'); ctx.fillStyle = gg; petals(ctx, 1.045); ctx.fill('nonzero'); // the gold edge
  ctx.drawImage(M6PB, 0, 0);
  ctx.globalCompositeOperation = 'source-over'; const r = mulberry(seed || 7); // drifting petal cards
  for (let i = 0; i < 28; i++) { const x0 = r() * W, sp = (.45 + r() * .55) * H, ph = r() * 6.28, sz = (16 + r() * 14) * U, col = ['#f0a8b8', '#e08aa0', '#f7c36a', '#f6dcc8'][i % 4];
    const y = -H * .1 + (r() * .5 + p) * sp, x = x0 + 40 * U * Math.sin(p * 5 + ph), a = ph + p * 6;
    ctx.globalAlpha = glow * .9; ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.beginPath(); ctx.moveTo(0, -sz); ctx.quadraticCurveTo(sz * .6, 0, 0, sz * .7); ctx.quadraticCurveTo(-sz * .6, 0, 0, -sz); ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = 1.6 * U; ctx.strokeStyle = '#8a4a2a'; ctx.stroke(); ctx.restore(); }
  ctx.restore();
};
