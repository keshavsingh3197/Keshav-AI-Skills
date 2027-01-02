// rangmanch PACK 7 — 2.5D DEPTH, LIGHTING & ATMOSPHERE
// Upgrades every Rangmanch shot (existing and new plans alike) from flat 2D cutouts into a
// layered 2.5D miniature / shadow-theatre stage without altering any make_plan.py or breaking
// granth-accurate artwork:
//   1) Multi-plane stereo parallax (stage-safe on painted floors) + gentle 2.5D camera drift
//   2) Inter-plane atmospheric horizon mist separating distant backdrop from foreground cast
//   3) Volumetric light shafts (angled sun/moon beams + radial divine rays behind darshan)
//   4) Animated water specular shimmer on Ganga / Yamuna / ocean / Kshir Sagar scenes
//   5) Serene divine tejas aura behind respected deities (stronger on darshan frames)
//   6) Grounded two-layer floor contact shadows + directional floor shadow under cast & mounts
//   7) Sculpted per-actor directional form shading + floor AO + real-time fire/yajna bounce glow
//   8) Foreground 1.35x-parallax out-of-focus bokeh particles + soft proscenium wing depth
//
// Enabled by default (strength 1.0). Override per plan with `plan.look.depth25d = false` or `0..1.5`.
'use strict';
(() => {
  const HOOKS = window.PS_HOOKS = window.PS_HOOKS || { idle: [] };

  // Pre-baked soft bokeh sprites (zero per-frame canvas filter cost)
  let BOKEH_WARM = null, BOKEH_COOL = null, BOKEH_EMBER = null;
  function makeBokeh(c0, c1, c2) {
    const cv = new OffscreenCanvas(96, 96), x = cv.getContext('2d');
    const g = x.createRadialGradient(48, 48, 2, 48, 48, 46);
    g.addColorStop(0, c0); g.addColorStop(0.42, c1); g.addColorStop(0.78, c2); g.addColorStop(1, 'rgba(0,0,0,0)');
    x.fillStyle = g; x.fillRect(0, 0, 96, 96);
    return cv;
  }
  function ensureSprites() {
    if (BOKEH_WARM) return;
    BOKEH_WARM = makeBokeh('rgba(255,244,205,0.92)', 'rgba(255,214,135,0.48)', 'rgba(240,175,85,0.12)');
    BOKEH_COOL = makeBokeh('rgba(232,244,255,0.88)', 'rgba(176,208,248,0.44)', 'rgba(128,162,216,0.10)');
    BOKEH_EMBER = makeBokeh('rgba(255,232,160,0.95)', 'rgba(255,152,58,0.58)', 'rgba(220,86,28,0.14)');
  }

  function strength(plan) {
    const d = plan && plan.look ? plan.look.depth25d : undefined;
    if (d === false || d === 0) return 0;
    if (typeof d === 'number' && isFinite(d)) return clamp(d, 0, 1.5);
    return 1.0;
  }

  // Classify shot environment once from its raw set pieces + sky
  const WATER_PIECES = new Set([
    'river', 'waves', 'sea', 'ocean', 'yamuna_bank', 'ganga_ghat', 'kshir_sagar', 'milk_ocean',
    'ocean_of_milk', 'lotus_lake', 'lake', 'pond', 'boat', 'setu', 'bridge', 'shore', 'seashore',
  ]);
  const FIRE_PIECES = new Set([
    'yajna_shala', 'fire', 'bonfire', 'yajna', 'havan', 'torch', 'brazier', 'forge', 'lanka_burn', 'lamp', 'diya',
  ]);
  const INDOOR_PIECES = new Set(['kara_griha', 'cave', 'rajmahal_inner', 'palace_hall', 'court', 'ram_court']);
  const DARK_PRISON = new Set(['kara_griha']);

  function shotMeta(s, b) {
    if (b._d25) return b._d25;
    const raw = Array.isArray(s.set) ? s.set : [];
    const names = raw.map(e => String((e && e.piece) || '').toLowerCase());
    let hasWater = false, waterKind = null, indoor = false, prison = false;
    const fires = [];
    for (const e of raw) {
      if (!e || typeof e !== 'object') continue;
      const p = String(e.piece || '').toLowerCase();
      if (WATER_PIECES.has(p) || p.includes('river') || p.includes('yamuna') || p.includes('ganga') || p.includes('ocean') || p.includes('kshir')) {
        hasWater = true; waterKind = waterKind || p;
      }
      if (INDOOR_PIECES.has(p)) indoor = true;
      if (DARK_PRISON.has(p)) prison = true;
      if (FIRE_PIECES.has(p)) {
        if (p === 'yajna_shala') {
          const v = STAGE.fmt !== '16x9';
          fires.push({ x: W * 0.5, y: v ? H * 0.655 : H * 0.72, r: 420 * U, power: 1.0 });
        } else {
          const fx = (e.x != null ? +e.x : 0.5) * W;
          const fy = (e.y != null ? +e.y : (FLOOR - 0.04)) * H;
          const sc = Math.max(0.7, +(e.scale || 1));
          fires.push({ x: fx, y: fy, r: (p === 'lamp' || p === 'diya' ? 210 : 360) * U * Math.min(1.6, sc), power: p === 'lamp' || p === 'diya' ? 0.55 : 0.95 });
        }
      }
    }
    const skyN = String(b.skyName || '').toLowerCase();
    const cool = !!(b.sky && b.sky.cool) || skyN === 'night' || skyN === 'chandni' || skyN === 'moonlit' || skyN === 'kailash' || skyN === 'storm';
    const warmGold = skyN === 'dawn' || skyN === 'subah' || skyN === 'swarga' || skyN === 'kshir' || skyN === 'amber' || skyN === 'naya_din' || skyN === 'dusk' || skyN === 'sanjh';
    const isVoid = skyN === 'void' || skyN === 'dark' || skyN === 'black';
    const darshanActors = b.actors.filter(a => a.po && a.po.pose === 'darshan');
    b._d25 = { hasWater, waterKind, fires, indoor, prison, cool, warmGold, isVoid, darshanActors, names };
    return b._d25;
  }

  // 1) Stage-safe multi-plane stereo parallax factor
  HOOKS.parallax = function (s, lk, baseK, plan) {
    const K = strength(plan);
    if (!K) return baseK;
    const isStage = !!(s && s._stage);
    const map = {
      0: isStage ? 0.90 : 0.80,
      hang: 0.92,
      1: 0.95,
      2: 1.00,
      3: 1.18,
      fore: 1.35,
      frame: 0,
    };
    const target = map[lk] !== undefined ? map[lk] : baseK;
    return lerp(baseK, target, Math.min(1, K));
  };

  // Gentle horizontal 2.5D breathing parallax drift so depth planes feel alive even on push/still shots
  HOOKS.camera = function (s, tau, c, plan) {
    const K = strength(plan);
    if (!K) return;
    const ph = (hashStr(s.id) % 100) / 100 * 6.28;
    const t = s.start + tau;
    c.px += 6.5 * U * K * Math.sin(2 * Math.PI * t / 9.2 + ph);
  };

  // 2) Inter-plane atmospheric depth mist, volumetric light shafts, water shimmer, divine aura
  HOOKS.afterBack = function (ctx, s, b, c, tau, plan) {
    const K = strength(plan);
    if (!K || b.sil) return;
    const meta = shotMeta(s, b);
    const u = Math.max(0.65, U);
    const t = s.start + tau;
    const floorY = STAGE.floorY;

    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);

    // 2A) Back-plane optical depth recession (gentle peripheral darkening keeps backdrop behind cast + balances luma)
    if (!meta.isVoid) {
      ctx.save();
      ctx.globalCompositeOperation = 'multiply';
      const recA = (meta.indoor ? 0.18 : 0.13) * K;
      const bgRec = ctx.createRadialGradient(W * 0.5, floorY - H * 0.18, H * 0.16, W * 0.5, floorY - H * 0.12, Math.max(W, H) * 0.72);
      bgRec.addColorStop(0, 'rgba(255,255,255,1)');
      bgRec.addColorStop(0.62, meta.cool ? `rgba(224,230,246,${(1 - recA * 0.25).toFixed(3)})` : `rgba(242,232,216,${(1 - recA * 0.25).toFixed(3)})`);
      bgRec.addColorStop(1, meta.cool ? `rgba(${Math.round(255 * (1 - recA))},${Math.round(255 * (1 - recA * 0.85))},${Math.round(255 * (1 - recA * 0.55))},1)` : `rgba(${Math.round(255 * (1 - recA * 0.85))},${Math.round(255 * (1 - recA))},${Math.round(255 * (1 - recA * 1.15))},1)`);
      ctx.fillStyle = bgRec;
      ctx.fillRect(0, 0, W, H);
      ctx.restore();

      // Inter-plane atmospheric horizon mist (skips overly bright daytime walls, shines on outdoor/night/cosmic backdrops)
      if (!meta.indoor) {
        const mistTop = floorY - H * 0.42;
        const mistBot = Math.min(H, floorY + H * 0.12);
        const mg = ctx.createLinearGradient(0, mistTop, 0, mistBot);
        const col = meta.cool
          ? ['162,192,236', 0.16]
          : meta.warmGold
            ? ['252,222,166', 0.15]
            : ['236,204,154', 0.13];
        const aPeak = col[1] * K;
        mg.addColorStop(0, `rgba(${col[0]},0)`);
        mg.addColorStop(0.58, `rgba(${col[0]},${aPeak.toFixed(3)})`);
        mg.addColorStop(0.84, `rgba(${col[0]},${(aPeak * 0.72).toFixed(3)})`);
        mg.addColorStop(1, `rgba(${col[0]},0)`);
        ctx.globalCompositeOperation = 'screen';
        ctx.globalAlpha = 1;
        ctx.fillStyle = mg;
        ctx.fillRect(0, mistTop, W, mistBot - mistTop);
      }

      // Soft theatrical floor-plane light pool right behind the standing cast (makes contact shadows read cleanly)
      ctx.save();
      ctx.globalCompositeOperation = 'screen';
      const fpR = W * 0.42;
      const fpY = floorY - 4 * u;
      ctx.translate(W * 0.5, fpY);
      ctx.scale(1, 0.16);
      const fpCol = meta.cool ? '186,214,252' : '255,222,158';
      const fpA = (meta.indoor ? 0.10 : 0.13) * K;
      const fpg = ctx.createRadialGradient(0, 0, fpR * 0.08, 0, 0, fpR);
      fpg.addColorStop(0, `rgba(${fpCol},${fpA.toFixed(3)})`);
      fpg.addColorStop(0.6, `rgba(${fpCol},${(fpA * 0.42).toFixed(3)})`);
      fpg.addColorStop(1, `rgba(${fpCol},0)`);
      ctx.fillStyle = fpg;
      ctx.beginPath();
      ctx.arc(0, 0, fpR, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }

    // 2B) Volumetric light shafts (slanted stage spotlights / dawn sunbeams / moonlight shafts)
    if (!meta.isVoid) {
      ctx.save();
      ctx.globalCompositeOperation = 'screen';
      const rayCol = meta.cool ? '196,220,255' : (meta.fires.length ? '255,216,144' : '255,232,176');
      const rayCount = meta.prison ? 1 : (meta.indoor ? 3 : 4);
      const baseAlpha = (meta.prison ? 0.085 : meta.indoor ? 0.055 : meta.cool ? 0.065 : 0.078) * K;
      const mRay = layerM(c, 0.88);
      for (let i = 0; i < rayCount; i++) {
        const frac = rayCount === 1 ? 0.34 : (0.14 + i * (0.72 / (rayCount - 1)));
        const sway = Math.sin(t * 0.38 + i * 1.9) * 28 * u;
        const [rx] = mapp(mRay, W * frac + sway, 0);
        const topW = (meta.prison ? 75 : (95 + (i % 2) * 45)) * u;
        const botW = topW * 2.25;
        const slant = (meta.prison ? 190 : 240) * u;
        const yEnd = Math.min(H * 0.92, floorY + 120 * u);
        const pulse = 0.82 + 0.18 * Math.sin(t * 0.7 + i * 2.3);
        const rg = ctx.createLinearGradient(rx, -20, rx + slant * 0.65, yEnd);
        rg.addColorStop(0, `rgba(${rayCol},${(baseAlpha * pulse * 1.15).toFixed(3)})`);
        rg.addColorStop(0.55, `rgba(${rayCol},${(baseAlpha * pulse * 0.65).toFixed(3)})`);
        rg.addColorStop(1, `rgba(${rayCol},0)`);
        ctx.fillStyle = rg;
        ctx.beginPath();
        ctx.moveTo(rx - topW * 0.5, -30);
        ctx.lineTo(rx + topW * 0.5, -30);
        ctx.lineTo(rx + slant + botW * 0.5, yEnd);
        ctx.lineTo(rx + slant - botW * 0.5, yEnd);
        ctx.closePath();
        ctx.fill();
      }
      ctx.restore();
    }

    // 2C) Animated water specular shimmer on river / ocean / Kshir Sagar scenes
    if (meta.hasWater) {
      ctx.save();
      const mW = layerM(c, s._stage ? 0.92 : 0.95);
      const v = STAGE.fmt !== '16x9';
      let wy0, wy1;
      if (meta.waterKind === 'yamuna_bank' || meta.waterKind === 'ganga_ghat') {
        wy0 = v ? H * 0.56 : H * 0.59;
        wy1 = v ? H * 0.68 : H * 0.75;
      } else if (meta.waterKind === 'kshir_sagar' || meta.waterKind === 'milk_ocean' || meta.waterKind === 'ocean_of_milk') {
        wy0 = floorY - H * 0.08;
        wy1 = Math.min(H * 0.86, floorY + H * 0.12);
      } else {
        wy0 = floorY - H * 0.11;
        wy1 = floorY + H * 0.025;
      }
      const rnd = mulberry(shotSeed(s) ^ 0x517cc1b7);
      const glintCol = meta.cool ? '210,232,255' : '255,232,172';
      ctx.globalCompositeOperation = 'screen';
      const count = v ? 22 : 34;
      for (let i = 0; i < count; i++) {
        const bx = W * (0.04 + rnd() * 0.92);
        const by = lerp(wy0, wy1, rnd());
        const len = (24 + rnd() * 58) * u;
        const spd = (10 + rnd() * 18) * (i % 2 ? 1 : -1);
        const ph = rnd() * 6.28;
        const sx = bx + Math.sin(t * 0.7 + ph) * 18 * u + ((t * spd) % (W * 0.08));
        const [px, py] = mapp(mW, sx, by);
        const shimmer = 0.35 + 0.65 * Math.pow(0.5 + 0.5 * Math.sin(t * 2.4 + ph), 2);
        const a = (0.16 + rnd() * 0.15) * shimmer * K;
        const lg = ctx.createLinearGradient(px - len * 0.5, py, px + len * 0.5, py);
        lg.addColorStop(0, `rgba(${glintCol},0)`);
        lg.addColorStop(0.5, `rgba(${glintCol},${a.toFixed(3)})`);
        lg.addColorStop(1, `rgba(${glintCol},0)`);
        ctx.fillStyle = lg;
        ctx.fillRect(px - len * 0.5, py - 1.8 * u, len, 3.6 * u);
      }
      ctx.restore();
    }

    // 2D) Dynamic warm firelight pool on stage floor & wall (yajna / bonfire / diya)
    if (meta.fires.length) {
      ctx.save();
      const mF = layerM(c, s._stage ? 0.94 : 1.0);
      ctx.globalCompositeOperation = 'screen';
      for (let i = 0; i < meta.fires.length; i++) {
        const fi = meta.fires[i];
        const [fx, fy] = mapp(mF, fi.x, fi.y);
        const flk = 1 + 0.065 * Math.sin(t * 9.3 + i * 2.1) + 0.04 * Math.sin(t * 15.7 + i);
        const R = fi.r * flk * mF[0];
        const a0 = 0.22 * fi.power * K * flk;
        const fg = ctx.createRadialGradient(fx, fy - 24 * u, 6 * u, fx, fy - 24 * u, R);
        fg.addColorStop(0, `rgba(255,224,136,${(a0 * 1.15).toFixed(3)})`);
        fg.addColorStop(0.32, `rgba(255,168,74,${(a0 * 0.72).toFixed(3)})`);
        fg.addColorStop(0.68, `rgba(228,112,42,${(a0 * 0.24).toFixed(3)})`);
        fg.addColorStop(1, 'rgba(200,88,24,0)');
        ctx.fillStyle = fg;
        ctx.fillRect(fx - R, fy - 24 * u - R, R * 2, R * 2);
      }
      ctx.restore();
    }

    // 2E) Serene divine tejas aura behind deities (behind Layer 2, in front of Layer 0!)
    for (const a of b.actors) {
      if (!a.po || !a.po.respect) continue;
      const st = actorState(a, tau);
      if (st.ch.alpha <= 0.05) continue;
      const lm = layerM(c, HOOKS.parallax(s, a.layer, LOOK.parallax[a.layer] ?? 1, plan));
      const isDarshan = a.po.pose === 'darshan';
      const [ax, ay] = mapp(lm, st.ch.x, a.yFeet + st.ch.dy * a.scale);
      const cy = ay - (isDarshan ? 330 : 290) * a.scale * lm[0];
      const R = (isDarshan ? 420 : 270) * a.scale * lm[0];
      const breath = 0.92 + 0.08 * Math.sin(t * 1.9 + a.phase);
      const isShiva = String(a.type).includes('shiva');
      const cCore = isShiva && meta.cool ? '220,238,255' : '255,232,162';
      const cMid = isShiva && meta.cool ? '164,202,248' : '248,186,88';
      const alpha = (isDarshan ? 0.34 : 0.13) * st.ch.alpha * K * breath;

      ctx.save();
      ctx.globalCompositeOperation = 'screen';
      const ag = ctx.createRadialGradient(ax, cy, R * 0.08, ax, cy, R);
      ag.addColorStop(0, `rgba(${cCore},${alpha.toFixed(3)})`);
      ag.addColorStop(0.45, `rgba(${cMid},${(alpha * 0.56).toFixed(3)})`);
      ag.addColorStop(1, `rgba(${cMid},0)`);
      ctx.fillStyle = ag;
      ctx.fillRect(ax - R, cy - R, R * 2, R * 2);

      // Slow-breathing celestial rays behind darshan deities only
      if (isDarshan) {
        const rays = 16;
        const rot = t * 0.055;
        ctx.translate(ax, cy);
        ctx.rotate(rot);
        for (let r = 0; r < rays; r++) {
          const ang = (r / rays) * Math.PI * 2;
          const rLen = R * (1.25 + 0.14 * Math.sin(t * 1.4 + r * 1.7));
          const spread = 0.075;
          const lg = ctx.createRadialGradient(0, 0, R * 0.12, 0, 0, rLen);
          lg.addColorStop(0, `rgba(${cCore},${(alpha * 0.52).toFixed(3)})`);
          lg.addColorStop(0.55, `rgba(${cMid},${(alpha * 0.22).toFixed(3)})`);
          lg.addColorStop(1, `rgba(${cMid},0)`);
          ctx.fillStyle = lg;
          ctx.beginPath();
          ctx.moveTo(0, 0);
          ctx.arc(0, 0, rLen, ang - spread, ang + spread);
          ctx.closePath();
          ctx.fill();
        }
      }
      ctx.restore();
    }

    ctx.restore();
  };

  // 3) Grounded two-layer floor contact shadow + directional projected shadow under every actor
  HOOKS.beforeCast = function (ctx, s, b, lk, lm, tau, plan) {
    const K = strength(plan);
    if (!K || b.sil) return;
    const actors = b.actors.filter(a => a.layer === lk);
    if (!actors.length) return;
    const u = Math.max(0.65, U);

    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalCompositeOperation = 'source-over';

    for (const a of actors) {
      const st = actorState(a, tau);
      const alpha = clamp(st.ch.alpha, 0, 1);
      if (alpha <= 0.02) continue;

      const isFly = (a.po && a.po.pose === 'fly') || a.type === 'eagle';
      // Trapdoor rising: fade shadow in as figure emerges from below floor
      const trapVis = (a.trap && st.ch.dy > 10) ? clamp(1 - st.ch.dy / 180, 0, 1) : 1;
      if (trapVis <= 0.02) continue;

      // Elevation above floor (only negative dy means lifted off ground; positive dy is kneeling/sitting)
      let elevPx = Math.max(0, -st.ch.dy * a.scale);
      let shadowYWorld = a.yFeet;
      if (isFly) {
        shadowYWorld = Math.max(a.yFeet, STAGE.floorY);
        elevPx = Math.max(90 * u, shadowYWorld - (a.yFeet + st.ch.dy * a.scale));
      }
      const elevFade = clamp(1 - elevPx / (H * 0.55), 0.18, 1);
      const [gx, gy] = mapp(lm, st.ch.x, shadowYWorld);

      // Estimate horizontal footprint width from actor type/mount/pose
      const mount = a.rides || (!isPerson(a.type) ? a.type : null);
      let baseW = 108;
      if (mount) {
        const mn = String(mount).toLowerCase();
        if (mn.includes('elephant') || mn.includes('airavata') || mn.includes('rath') || mn.includes('chariot') || mn.includes('viman')) baseW = 245;
        else if (mn.includes('shesh') || mn.includes('kaliya') || mn.includes('snake')) baseW = 220;
        else if (mn.includes('horse') || mn.includes('camel') || mn.includes('cow') || mn.includes('bull') || mn.includes('nandi') || mn.includes('buffalo') || mn.includes('lion')) baseW = 185;
        else baseW = 145;
      } else if (a.po && (a.po.pose === 'recline' || a.po.pose === 'lie')) {
        baseW = 210;
      } else if (a.po && (a.po.pose === 'sit' || a.po.pose === 'meditate' || a.po.pose === 'kneel' || st.ch.dy > 40)) {
        baseW = 135;
      } else if (a.po && a.po.pose === 'darshan') {
        baseW = 132;
      }
      const rx = baseW * a.scale * lm[0] * (isFly ? 1.18 : 1.0) * (0.85 + 0.15 * elevFade);
      const ry = Math.max(6 * u, rx * 0.155);
      const sAlpha = alpha * trapVis * elevFade * K;

      // Part A: Wider directional floor shadow (offset slightly right+down away from upper-left key light)
      const dx = 18 * u * lm[0], dy = 4 * u * lm[0];
      ctx.save();
      ctx.translate(gx + dx, gy + dy);
      ctx.scale(1, (ry * 1.45) / (rx * 1.32));
      const g1 = ctx.createRadialGradient(0, 0, rx * 0.12, 0, 0, rx * 1.32);
      g1.addColorStop(0, `rgba(14,8,4,${(0.30 * sAlpha).toFixed(3)})`);
      g1.addColorStop(0.55, `rgba(14,8,4,${(0.14 * sAlpha).toFixed(3)})`);
      g1.addColorStop(1, 'rgba(14,8,4,0)');
      ctx.fillStyle = g1;
      ctx.beginPath();
      ctx.arc(0, 0, rx * 1.32, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();

      // Part B: Tight contact ambient-occlusion shadow directly beneath the feet (omitted when airborne; softer when seated)
      if (!isFly && elevPx < 45 * u) {
        const isSit = !!(a.po && a.po.pose === 'sit');
        const contactA = sAlpha * clamp(1 - elevPx / (45 * u), 0, 1) * (isSit ? 0.62 : 1.0);
        ctx.save();
        ctx.translate(gx, gy + 2 * u);
        ctx.scale(1, (ry * 0.68) / (rx * 0.84));
        const g2 = ctx.createRadialGradient(0, 0, rx * 0.08, 0, 0, rx * 0.84);
        g2.addColorStop(0, `rgba(8,4,2,${(0.48 * contactA).toFixed(3)})`);
        g2.addColorStop(0.62, `rgba(10,5,2,${(0.22 * contactA).toFixed(3)})`);
        g2.addColorStop(1, 'rgba(10,5,2,0)');
        ctx.fillStyle = g2;
        ctx.beginPath();
        ctx.arc(0, 0, rx * 0.84, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }
    }

    ctx.restore();
  };

  // 4) Per-actor sculpted directional 2.5D form shading + bottom foot AO + dynamic fire bounce light
  // Runs inside castPass on offscreen buffer L (masked strictly to actor silhouettes via source-atop)
  HOOKS.shadeCast = function (lx, s, b, lk, lm, x0, y0, w, h, tau, plan) {
    const K = strength(plan);
    if (!K || b.sil) return;
    const meta = shotMeta(s, b);
    const actors = b.actors.filter(a => a.layer === lk);
    if (!actors.length) return;
    const u = Math.max(0.65, U);
    const t = s.start + tau;

    lx.save();
    lx.setTransform(1, 0, 0, 1, 0, 0);

    // 4A) Sculpted directional volume gradient + subtle bottom ground-occlusion per actor
    for (const a of actors) {
      const st = actorState(a, tau);
      if (st.ch.alpha <= 0.02) continue;
      const [ax, ay] = mapp(lm, st.ch.x, a.yFeet);
      const figH = 540 * a.scale * lm[0];
      const figW = 240 * a.scale * lm[0];
      const topY = ay - figH;

      // Subtle cylindrical key-to-shadow falloff (top-left lit -> bottom-right warm/cool shadow)
      lx.globalCompositeOperation = 'source-atop';
      const sg = lx.createLinearGradient(ax - figW * 0.55, topY, ax + figW * 0.65, ay);
      if (meta.cool) {
        sg.addColorStop(0, `rgba(224,240,255,${(0.14 * K).toFixed(3)})`);
        sg.addColorStop(0.45, 'rgba(0,0,0,0)');
        sg.addColorStop(1, `rgba(12,20,46,${(0.28 * K).toFixed(3)})`);
      } else {
        sg.addColorStop(0, `rgba(255,242,204,${(0.15 * K).toFixed(3)})`);
        sg.addColorStop(0.45, 'rgba(0,0,0,0)');
        sg.addColorStop(1, `rgba(38,19,8,${(0.25 * K).toFixed(3)})`);
      }
      lx.fillStyle = sg;
      lx.fillRect(ax - figW * 0.85, topY - 40 * u, figW * 1.7, figH + 70 * u);

      // Gentle ground-contact darkening on bottom 13% of standing figures
      const isFly = (a.po && a.po.pose === 'fly') || a.type === 'eagle';
      if (!isFly && st.ch.dy >= -20) {
        const aoH = figH * 0.14;
        const ag = lx.createLinearGradient(0, ay - aoH, 0, ay + 12 * u);
        ag.addColorStop(0, 'rgba(18,10,5,0)');
        ag.addColorStop(1, `rgba(18,10,5,${(0.22 * K).toFixed(3)})`);
        lx.fillStyle = ag;
        lx.fillRect(ax - figW * 0.8, ay - aoH, figW * 1.6, aoH + 20 * u);
      }
    }

    // 4B) Dynamic warm bounce light from yajna / fire / diya onto nearby figures (clipped to L!)
    if (meta.fires.length) {
      const mF = layerM(camAt(s, tau), s._stage ? 0.94 : 1.0);
      lx.globalCompositeOperation = 'source-atop';
      for (let i = 0; i < meta.fires.length; i++) {
        const fi = meta.fires[i];
        const [fx, fy] = mapp(mF, fi.x, fi.y);
        const flk = 1 + 0.07 * Math.sin(t * 9.3 + i * 2.1) + 0.04 * Math.sin(t * 15.7 + i);
        const R = fi.r * 1.25 * mF[0] * flk;
        const aFire = 0.24 * fi.power * K * flk;
        const fg = lx.createRadialGradient(fx, fy - 30 * u, 12 * u, fx, fy - 30 * u, R);
        fg.addColorStop(0, `rgba(255,204,112,${aFire.toFixed(3)})`);
        fg.addColorStop(0.45, `rgba(255,148,56,${(aFire * 0.55).toFixed(3)})`);
        fg.addColorStop(1, 'rgba(255,120,36,0)');
        lx.fillStyle = fg;
        lx.fillRect(x0, y0, w, h);
      }
    }

    lx.restore();
  };

  // 5) Foreground 2.5D depth framing + out-of-focus 1.35x-parallax bokeh particles
  HOOKS.afterWorld = function (ctx, s, b, c, tau, plan) {
    const K = strength(plan);
    if (!K || b.sil) return;
    ensureSprites();
    const meta = shotMeta(s, b);
    const u = Math.max(0.65, U);
    const t = s.start + tau;

    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);

    // 5A) Soft theatrical side-wing depth shadow (frames the 2.5D diorama cleanly & aids vignette QA)
    const wingW = W * 0.065;
    const wingA = (0.30 * K).toFixed(3);
    const gL = ctx.createLinearGradient(0, 0, wingW, 0);
    gL.addColorStop(0, `rgba(8,4,2,${wingA})`); gL.addColorStop(1, 'rgba(8,4,2,0)');
    ctx.fillStyle = gL; ctx.fillRect(0, 0, wingW, H);
    const gR = ctx.createLinearGradient(W, 0, W - wingW, 0);
    gR.addColorStop(0, `rgba(8,4,2,${wingA})`); gR.addColorStop(1, 'rgba(8,4,2,0)');
    ctx.fillStyle = gR; ctx.fillRect(W - wingW, 0, wingW, H);

    // 5B) Extreme-foreground out-of-focus bokeh motes / fire embers (1.35x parallax!)
    const mFore = layerM(c, HOOKS.parallax(s, 'fore', 1.35, plan));
    const rnd = mulberry((shotSeed(s) ^ 0x25d001) >>> 0);
    const sprite = meta.fires.length ? BOKEH_EMBER : (meta.cool ? BOKEH_COOL : BOKEH_WARM);
    const count = meta.fires.length ? 16 : 12;
    ctx.globalCompositeOperation = 'screen';
    for (let i = 0; i < count; i++) {
      // Bias slightly toward outer & lower/upper framing edges so center faces stay crystal clear
      const edge = rnd() < 0.72;
      const fx0 = edge ? (rnd() < 0.5 ? W * (0.03 + rnd() * 0.24) : W * (0.73 + rnd() * 0.24)) : W * (0.25 + rnd() * 0.5);
      const fy0 = H * (0.12 + rnd() * 0.78);
      const spY = (meta.fires.length ? (32 + rnd() * 44) : (14 + rnd() * 24)) * u;
      const ph = rnd() * 6.28;
      const sz = (18 + rnd() * 28) * u;
      const wx = fx0 + Math.sin(t * 0.65 + ph) * 26 * u;
      const wy = ((fy0 - t * spY) % (H * 0.92) + H * 0.92) % (H * 0.92) + H * 0.04;
      const [px, py] = mapp(mFore, wx, wy);
      const fade = Math.min(1, (wy - H * 0.04) / (H * 0.14), (H * 0.96 - wy) / (H * 0.14));
      const tw = 0.58 + 0.42 * Math.sin(t * 1.6 + ph);
      const a = (meta.fires.length ? 0.28 : 0.19) * fade * tw * K;
      if (a <= 0.005) continue;
      ctx.globalAlpha = a;
      ctx.drawImage(sprite, px - sz, py - sz, sz * 2, sz * 2);
    }

    ctx.restore();
  };
})();
