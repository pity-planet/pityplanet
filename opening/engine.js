/* .webwobble opening: pixel effects. Canvas 2D + typed arrays, no dependencies.
   Every effect is run(st, src, dst, W, H, P, env). src and dst are Uint32Array (RGBA, alpha 255). */
(function () {
  'use strict';
  var WW = window.WW = {};
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var luma = function (p) { return (((p & 255) * 77) + (((p >> 8) & 255) * 150) + (((p >> 16) & 255) * 29)) >> 8; };
  var hex = function (s) { var n = parseInt(s.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
  var pack = function (r, g, b) { return (255 << 24) | (b << 16) | (g << 8) | r; };
  var INK = '#0B0B0B', PAPER = '#F7F6F3', ACC = '#FF3D00';
  WW.colors = { ink: INK, paper: PAPER, accent: ACC };
  function canvas(w, h) { var c = document.createElement('canvas'); c.width = w; c.height = h; return c; }

  /* ---------- datamosh: blocks drag old pixels along motion vectors and smear ---------- */
  WW.mosh = {
    init: function () { return { W: 0, H: 0, B: 0, frame: 0, boost: 0 }; },
    reset: function (st) { st.W = 0; },
    keyframe: function (st) { st.boost = 28; },
    /* pointer drag: add a vector to the blocks under (x, y) in pixels */
    push: function (st, x, y, dx, dy, radius) {
      if (!st.injx) return;
      var B = st.B, r = Math.max(1, radius / B);
      var cx = x / B, cy = y / B;
      for (var by = Math.floor(cy - r); by <= Math.ceil(cy + r); by++) {
        for (var bx = Math.floor(cx - r); bx <= Math.ceil(cx + r); bx++) {
          if (bx < 0 || by < 0 || bx >= st.bw || by >= st.bh) continue;
          var d = Math.hypot(bx + .5 - cx, by + .5 - cy);
          if (d > r) continue;
          var k = 1 - d / (r + .001), i = by * st.bw + bx;
          st.injx[i] = clamp(st.injx[i] + dx * k * .9, -40, 40);
          st.injy[i] = clamp(st.injy[i] + dy * k * .9, -40, 40);
        }
      }
    },
    run: function (st, src, dst, W, H, P, env) {
      var B = P.block | 0, bw = Math.ceil(W / B), bh = Math.ceil(H / B), n = W * H, i;
      if (st.W !== W || st.H !== H || st.B !== B) {
        st.W = W; st.H = H; st.B = B; st.bw = bw; st.bh = bh; st.frame = 0;
        st.M = new Uint32Array(src); st.old = new Uint32Array(n);
        st.lumC = new Uint8Array(n); st.lumP = new Uint8Array(n);
        st.mvx = new Float32Array(bw * bh); st.mvy = new Float32Array(bw * bh);
        st.injx = new Float32Array(bw * bh); st.injy = new Float32Array(bw * bh);
        st.hasPrev = false; st.seed = 1;
      }
      var M = st.M, old = st.old, nb = bw * bh, t = env.t;
      for (i = 0; i < n; i++) st.lumC[i] = luma(src[i]);
      /* 1. vectors */
      var strength = P.strength, track = env.moving && P.track > 0 && st.hasPrev;
      if (track) {
        var R = 8, lc = st.lumC, lp = st.lumP;
        for (var by = 0; by < bh; by++) for (var bx = 0; bx < bw; bx++) {
          var x0 = bx * B, y0 = by * B, x1 = Math.min(W, x0 + B), y1 = Math.min(H, y0 + B);
          var best = 1e9, bvx = 0, bvy = 0;
          for (var vy = -R; vy <= R; vy += 2) for (var vx = -R; vx <= R; vx += 2) {
            var sad = (Math.abs(vx) + Math.abs(vy)) * 6; /* prefer small vectors */
            for (var y = y0; y < y1; y += 2) {
              var sy = y + vy; if (sy < 0 || sy >= H) { sad += 40; continue; }
              for (var x = x0; x < x1; x += 2) {
                var sx = x + vx; if (sx < 0 || sx >= W) { sad += 20; continue; }
                var d = lc[y * W + x] - lp[sy * W + sx]; sad += d < 0 ? -d : d;
              }
            }
            if (sad < best) { best = sad; bvx = vx; bvy = vy; }
          }
          var k = by * bw + bx;
          st.mvx[k] = st.mvx[k] * .55 + bvx * .45; st.mvy[k] = st.mvy[k] * .55 + bvy * .45;
        }
      }
      /* 2. block copy from the previous mosh buffer */
      old.set(M);
      var flow = P.flow, bl = P.bleed | 0, hold = P.hold, moved = 0;
      var decay = .9;
      for (var by2 = 0; by2 < bh; by2++) for (var bx2 = 0; bx2 < bw; bx2++) {
        var k2 = by2 * bw + bx2;
        var fx = flow * Math.sin(by2 * .47 + t * .55) * Math.cos(bx2 * .21 - t * .35);
        var fy = flow * Math.cos(bx2 * .52 - t * .5) * Math.sin(by2 * .31 + t * .45);
        var vx2 = Math.round((st.mvx[k2] * (track ? 1 : 0) * strength) + fx + st.injx[k2]);
        var vy2 = Math.round((st.mvy[k2] * (track ? 1 : 0) * strength) + fy + st.injy[k2]);
        st.injx[k2] *= decay; st.injy[k2] *= decay;
        if (!vx2 && !vy2) continue;
        st.seed = (st.seed * 1664525 + 1013904223) >>> 0;
        if ((st.seed >>> 8) / 16777216 < hold) continue;
        var X0 = bx2 * B, Y0 = by2 * B;
        var ya = Math.max(0, Y0 - bl), yb = Math.min(H, Y0 + B + bl);
        var xa = Math.max(0, X0 - bl, -vx2), xb = Math.min(W, X0 + B + bl, W - vx2);
        if (xb <= xa) continue;
        for (var yy = ya; yy < yb; yy++) {
          var sy2 = yy + vy2; if (sy2 < 0 || sy2 >= H) continue;
          M.set(old.subarray(sy2 * W + xa + vx2, sy2 * W + xb + vx2), yy * W + xa);
        }
        moved++;
      }
      /* 3. slowly pull the buffer back toward the live frame (refresh). keyframe boosts it for a moment */
      var r = P.refresh + (st.boost > 0 ? .13 * (st.boost / 28) : 0);
      if (st.boost > 0) st.boost--;
      var rk = Math.round(clamp(r, 0, 1) * 256), s8 = new Uint8Array(src.buffer, src.byteOffset, n * 4), m8 = new Uint8Array(M.buffer, M.byteOffset, n * 4);
      if (rk > 0) {
        var rnd = st.seed;
        for (i = 0; i < n * 4; i += 4) {
          for (var c = 0; c < 3; c++) {
            var d2 = s8[i + c] - m8[i + c];
            rnd = (rnd * 1103515245 + 12345) >>> 0;
            var r8 = (rnd >>> 16) & 255;
            if (d2 > 0) m8[i + c] += (d2 * rk + r8) >> 8; else if (d2 < 0) m8[i + c] -= ((-d2) * rk + r8) >> 8;
          }
        }
        st.seed = rnd;
      }
      st.lumP.set(st.lumC); st.hasPrev = true; st.frame++;
      dst.set(M);
      return dst;
    }
  };

  /* ---------- pixel sort ---------- */
  WW.sort = {
    init: function () { return {}; },
    run: function (st, src, dst, W, H, P, env) {
      dst.set(src);
      var vert = P.dir === 'v', lines = vert ? W : H, len = vert ? H : W, stride = vert ? W : 1, lineStride = vert ? 1 : W;
      var sw = Math.sin(env.t * .35) * P.sweep;
      var lo = clamp(P.lo + sw, 0, 254), hi = clamp(P.hi + sw, lo + 1, 255), maxRun = P.run | 0, desc = P.order === 'desc';
      var keys = new Uint32Array(len), pix = new Uint32Array(len);
      for (var L = 0; L < lines; L++) {
        var base = L * lineStride, k = 0;
        while (k < len) {
          var p = src[base + k * stride], lm = luma(p);
          if (lm < lo || lm > hi) { k++; continue; }
          var s = k, cnt = 0;
          while (k < len && cnt < maxRun) {
            var q = src[base + k * stride], lq = luma(q);
            if (lq < lo || lq > hi) break;
            keys[cnt] = lq * 2048 + cnt; pix[cnt] = q; cnt++; k++;
          }
          if (cnt > 1) {
            var ks = keys.subarray(0, cnt); ks.sort();
            for (var j = 0; j < cnt; j++) {
              var o = desc ? ks[cnt - 1 - j] : ks[j];
              dst[base + (s + j) * stride] = pix[o & 2047];
            }
          }
        }
      }
      return dst;
    }
  };

  /* ---------- slit scan: every column (row, ring) reads a different moment ---------- */
  WW.slit = {
    init: function () { return { N: 0, W: 0, H: 0, head: 0, count: 0 }; },
    reset: function (st) { st.N = 0; },
    run: function (st, src, dst, W, H, P, env) {
      var N = P.depth | 0, hw = (W + 1) >> 1, hh = (H + 1) >> 1;
      if (st.N !== N || st.W !== W || st.H !== H) {
        st.N = N; st.W = W; st.H = H; st.hist = []; for (var a = 0; a < N; a++) st.hist.push(new Uint32Array(hw * hh)); st.head = 0; st.count = 0;
      }
      var buf = st.hist[st.head], t = env.t;
      /* still sources get a slow drift, otherwise every moment would look the same */
      var ox = 0, oy = 0;
      if (!env.moving) { ox = Math.round(Math.sin(t * .8) * W * .035 * P.drift); oy = Math.round(Math.cos(t * .6) * H * .035 * P.drift); }
      for (var y = 0; y < hh; y++) {
        var sy = clamp(y * 2 + oy, 0, H - 1) * W;
        for (var x = 0; x < hw; x++) buf[y * hw + x] = src[sy + clamp(x * 2 + ox, 0, W - 1)];
      }
      st.head = (st.head + 1) % N; if (st.count < N) st.count++;
      var newest = (st.head - 1 + N) % N, mode = P.mode, wob = Math.sin(t * .4) * P.wob, spread = P.spread;
      var cx = W / 2, cy = H / 2, rmax = Math.hypot(cx, cy);
      for (var yy = 0; yy < H; yy++) {
        var vrow = (yy >> 1) * hw;
        for (var xx = 0; xx < W; xx++) {
          var u;
          if (mode === 'h') u = xx / W; else if (mode === 'v') u = yy / H;
          else if (mode === 'r') u = Math.hypot(xx - cx, yy - cy) / rmax; else u = (xx / W + yy / H) / 2;
          u = clamp(u + wob * .5, 0, 1);
          var delay = Math.min(st.count - 1, Math.floor(u * spread * (N - 1)));
          dst[yy * W + xx] = st.hist[(newest - delay + N) % N][vrow + (xx >> 1)];
        }
      }
      return dst;
    }
  };

  /* ---------- tile mosaic ---------- */
  WW.mosaic = {
    init: function () { return {}; },
    run: function (st, src, dst, W, H, P) {
      var S = P.size | 0, g = P.gap | 0, shape = P.shape, brick = P.brick, lv = P.levels | 0;
      var bg = P.bg, bgc = bg === 'ink' ? pack.apply(null, hex(INK)) : bg === 'paper' ? pack.apply(null, hex(PAPER)) : 0;
      if (bg === 'keep') dst.set(src); else dst.fill(bgc);
      var rows = Math.ceil(H / S) + 1, cols = Math.ceil(W / S) + 2;
      for (var ty = 0; ty < rows; ty++) {
        var offx = brick && (ty & 1) ? -(S >> 1) : 0, y0 = ty * S, y1 = Math.min(H, y0 + S);
        if (y0 >= H) break;
        for (var tx = 0; tx < cols; tx++) {
          var x0 = tx * S + offx, x1 = x0 + S, xa = Math.max(0, x0), xb = Math.min(W, x1);
          if (xb <= xa) continue;
          var r = 0, gg = 0, b = 0, c = 0;
          for (var y = y0; y < y1; y += 2) for (var x = xa; x < xb; x += 2) { var p = src[y * W + x]; r += p & 255; gg += (p >> 8) & 255; b += (p >> 16) & 255; c++; }
          if (!c) continue;
          r = (r / c) | 0; gg = (gg / c) | 0; b = (b / c) | 0;
          if (lv > 1) { var q = 255 / (lv - 1); r = Math.round(Math.round(r / q) * q); gg = Math.round(Math.round(gg / q) * q); b = Math.round(Math.round(b / q) * q); }
          var col = pack(r, gg, b), lm = (r * 77 + gg * 150 + b * 29) >> 8;
          var cx = x0 + S / 2, cy = y0 + S / 2, rad = S / 2 - g / 2;
          if (P.bylum) rad *= .3 + .7 * (lm / 255);
          for (var y2 = y0; y2 < y1; y2++) for (var x2 = xa; x2 < xb; x2++) {
            var ok;
            if (shape === 'sq') ok = x2 - x0 >= g / 2 && x1 - x2 > g / 2 && y2 - y0 >= g / 2 && y1 - y2 > g / 2;
            else if (shape === 'dot') { var dx = x2 + .5 - cx, dy = y2 + .5 - cy; ok = dx * dx + dy * dy <= rad * rad; }
            else { var ex = Math.abs(x2 + .5 - cx), ey = Math.abs(y2 + .5 - cy); ok = ex + ey <= rad * 1.25; }
            if (ok) dst[y2 * W + x2] = col;
          }
        }
      }
      return dst;
    }
  };

  /* ---------- ascii ---------- */
  var RAMPS = { classic: ' .:-=+*#%@', slash: ' ./\\|-+x/#@', hangul: ' ·ㅡㅣㅁㅂㅎ가꿈', bin: ' 0101' };
  WW.ascii = {
    init: function () { return { cv: null }; },
    run: function (st, src, dst, W, H, P) {
      if (!st.cv || st.cv.width !== W || st.cv.height !== H) { st.cv = canvas(W, H); st.cx = st.cv.getContext('2d', { willReadFrequently: true }); }
      var cx = st.cx, cs = P.cell | 0, cw = Math.max(3, Math.round(cs * .6)), ch = cs;
      var ramp = Array.from(RAMPS[P.ramp] || RAMPS.classic), nr = ramp.length;
      var paper = P.colors === 'ink' ? PAPER : INK, inkc = P.colors === 'ink' ? INK : PAPER;
      cx.fillStyle = P.colors === 'src' ? INK : paper; cx.fillRect(0, 0, W, H);
      cx.font = cs + 'px OpMono, monospace'; cx.textBaseline = 'top';
      var cols = Math.floor(W / cw), rows = Math.floor(H / ch), contrast = P.contrast;
      for (var ry = 0; ry < rows; ry++) for (var rx = 0; rx < cols; rx++) {
        var x0 = rx * cw, y0 = ry * ch, r = 0, g = 0, b = 0, c = 0;
        for (var y = y0; y < y0 + ch; y += 3) for (var x = x0; x < x0 + cw; x += 2) { var p = src[y * W + x]; r += p & 255; g += (p >> 8) & 255; b += (p >> 16) & 255; c++; }
        r = (r / c) | 0; g = (g / c) | 0; b = (b / c) | 0;
        var l = (r * 77 + g * 150 + b * 29) / 65280;
        l = clamp((l - .5) * contrast + .5, 0, 1); if (P.invert) l = 1 - l;
        var idx = Math.min(nr - 1, Math.floor(l * nr)); if (idx === 0) continue;
        cx.fillStyle = P.colors === 'src' ? 'rgb(' + r + ',' + g + ',' + b + ')' : P.colors === 'acc' ? ACC : inkc;
        cx.fillText(ramp[idx], x0, y0);
      }
      dst.set(new Uint32Array(cx.getImageData(0, 0, W, H).data.buffer));
      return dst;
    }
  };

  /* ---------- ripple text inside a drawn curve ---------- */
  WW.buildMask = function (pts, W, H, brush, soft, invert) {
    var cv = canvas(W, H), cx = cv.getContext('2d', { willReadFrequently: true });
    cx.fillStyle = '#000'; cx.fillRect(0, 0, W, H);
    cx.fillStyle = '#fff'; cx.strokeStyle = '#fff'; cx.lineJoin = 'round'; cx.lineCap = 'round';
    if (pts.length > 2) {
      var P = pts.map(function (p) { return [p[0] * W, p[1] * H]; }), n = P.length;
      cx.beginPath();
      cx.moveTo((P[n - 1][0] + P[0][0]) / 2, (P[n - 1][1] + P[0][1]) / 2);
      for (var i = 0; i < n; i++) { var a = P[i], b = P[(i + 1) % n]; cx.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); }
      cx.closePath(); cx.fill();
      if (brush > 0) { cx.lineWidth = brush; cx.stroke(); }
    }
    var d = cx.getImageData(0, 0, W, H).data, m = new Uint8Array(W * H);
    for (var k = 0; k < m.length; k++) m[k] = d[k * 4];
    var r = soft | 0;
    if (r > 0) { /* two box blur passes, both axes */
      var tmp = new Uint8Array(W * H);
      for (var pass = 0; pass < 2; pass++) {
        for (var y = 0; y < H; y++) { var s = 0, o = y * W; for (var x = -r; x <= r; x++) s += m[o + clamp(x, 0, W - 1)]; for (x = 0; x < W; x++) { tmp[o + x] = s / (2 * r + 1); s += m[o + clamp(x + r + 1, 0, W - 1)] - m[o + clamp(x - r, 0, W - 1)]; } }
        for (x = 0; x < W; x++) { s = 0; for (y = -r; y <= r; y++) s += tmp[clamp(y, 0, H - 1) * W + x]; for (y = 0; y < H; y++) { m[y * W + x] = s / (2 * r + 1); s += tmp[clamp(y + r + 1, 0, H - 1) * W + x] - tmp[clamp(y - r, 0, H - 1) * W + x]; } }
      }
    }
    if (invert) for (k = 0; k < m.length; k++) m[k] = 255 - m[k];
    return m;
  };

  WW.ripple = {
    init: function () { return { key: '', W: 0, H: 0, mk: '' }; },
    reset: function (st) { st.key = ''; st.mk = ''; },
    run: function (st, src, dst, W, H, P, env) {
      /* text layer, rebuilt only when text or size changes */
      var tkey = [W, H, P.size, env.text].join('|');
      if (st.key !== tkey) {
        st.key = tkey;
        var cv = canvas(W, H), cx = cv.getContext('2d', { willReadFrequently: true });
        cx.fillStyle = '#000'; cx.fillRect(0, 0, W, H); cx.fillStyle = '#fff';
        var fs = P.size | 0; cx.font = fs + 'px OpMono, monospace'; cx.textBaseline = 'top';
        var words = (env.text || '.webwobble').split(/\s+/).filter(Boolean), lh = Math.round(fs * 1.3), line = 0, wi = 0;
        for (var y = 0; y < H; y += lh, line++) {
          var s = '';
          wi = (line * 7) % words.length;
          while (cx.measureText(s).width < W + 4) { s += words[wi % words.length] + ' '; wi++; }
          cx.fillText(s, -((line * 13) % 40), y);
        }
        var d = cx.getImageData(0, 0, W, H).data; st.T = new Uint8Array(W * H);
        for (var k = 0; k < st.T.length; k++) st.T[k] = d[k * 4];
      }
      var mkey = [W, H, env.curveVer, P.brush, P.soft, P.invert].join('|');
      if (st.mk !== mkey) { st.mk = mkey; st.mask = WW.buildMask(env.curve, W, H, P.brush, P.soft, P.invert); }
      var T = st.T, M = st.mask, t = env.t * P.speed, A = P.amp, kx = 2 * Math.PI / P.wave, ky = 2 * Math.PI / (P.wave * 1.7);
      var colY = new Int16Array(W), rowX = new Int16Array(H), x, y;
      for (x = 0; x < W; x++) colY[x] = Math.round(A * Math.sin(kx * x + t * 2.2));
      for (y = 0; y < H; y++) rowX[y] = Math.round(A * .6 * Math.sin(ky * y - t * 1.7));
      var tc = hex(P.color === 'accent' ? ACC : P.color === 'paper' ? PAPER : INK);
      var vc = hex(P.color === 'ink' ? PAPER : INK), veil = P.veil, oa = P.outside;
      var s8 = new Uint8Array(src.buffer, src.byteOffset, W * H * 4), d8 = new Uint8Array(dst.buffer, dst.byteOffset, W * H * 4);
      for (y = 0; y < H; y++) {
        var row = y * W, dxr = rowX[y];
        for (x = 0; x < W; x++) {
          var i = row + x, m = M[i] / 255, a;
          if (m > 0) {
            var sx = clamp(x + dxr, 0, W - 1), sy = clamp(y + colY[x], 0, H - 1);
            a = (T[i] * oa * (1 - m) + T[sy * W + sx] * m) / 255;
          } else a = T[i] * oa / 255;
          var o = i * 4, vv = veil * m, r = s8[o], g = s8[o + 1], b = s8[o + 2];
          if (vv > 0) { r += (vc[0] - r) * vv; g += (vc[1] - g) * vv; b += (vc[2] - b) * vv; }
          if (a > 0) { r += (tc[0] - r) * a; g += (tc[1] - g) * a; b += (tc[2] - b) * a; }
          d8[o] = r; d8[o + 1] = g; d8[o + 2] = b; d8[o + 3] = 255;
        }
      }
      return dst;
    }
  };

  /* ---------- csv -> grid canvas ---------- */
  WW.parseCSV = function (text) {
    var rows = [], row = [], cell = '', q = false, i, c;
    var first = text.split('\n')[0] || '', delim = (first.split('\t').length > first.split(',').length) ? '\t' : (first.split(';').length > first.split(',').length ? ';' : ',');
    for (i = 0; i < text.length; i++) {
      c = text[i];
      if (q) { if (c === '"') { if (text[i + 1] === '"') { cell += '"'; i++; } else q = false; } else cell += c; }
      else if (c === '"') q = true;
      else if (c === delim) { row.push(cell); cell = ''; }
      else if (c === '\n' || c === '\r') { if (c === '\r' && text[i + 1] === '\n') i++; row.push(cell); rows.push(row); row = []; cell = ''; }
      else cell += c;
    }
    if (cell.length || row.length) { row.push(cell); rows.push(row); }
    return rows.filter(function (r) { return r.some(function (x) { return x.trim() !== ''; }); }).slice(0, 4000);
  };

  WW.drawCSV = function (cx, W, H, rows, tsec, speed) {
    cx.fillStyle = PAPER; cx.fillRect(0, 0, W, H);
    if (!rows.length) return;
    var ncol = Math.min(14, Math.max.apply(null, rows.map(function (r) { return r.length; })));
    var head = rows[0], body = rows.slice(1), cw = W / ncol, rh = Math.max(14, Math.round(H / 34));
    var fs = Math.round(rh * .66);
    cx.font = fs + 'px OpMono, monospace'; cx.textBaseline = 'middle';
    var mins = [], maxs = [];
    for (var c = 0; c < ncol; c++) {
      var v = body.map(function (r) { return parseFloat(r[c]); }).filter(function (x) { return isFinite(x); });
      mins[c] = v.length ? Math.min.apply(null, v) : 0; maxs[c] = v.length ? Math.max.apply(null, v) : 1;
    }
    var vis = Math.ceil(H / rh) + 1, off = (tsec * speed * rh * 2) % Math.max(1, body.length * rh), start = Math.floor(off / rh), frac = off - start * rh;
    for (var i = 0; i < vis; i++) {
      var r = body.length ? body[(start + i) % body.length] : [], y = i * rh - frac + rh;
      for (c = 0; c < ncol; c++) {
        var s = (r[c] || '').trim(), n = parseFloat(s);
        if (isFinite(n) && maxs[c] > mins[c]) {
          var k = (n - mins[c]) / (maxs[c] - mins[c]);
          cx.fillStyle = 'rgba(255,61,0,' + (.08 + .8 * k).toFixed(2) + ')'; cx.fillRect(c * cw + 1, y, Math.max(2, (cw - 2) * k), rh - 1);
        }
        cx.fillStyle = INK; cx.fillText(s.slice(0, Math.max(2, Math.floor(cw / (fs * .6)))), c * cw + 4, y + rh / 2);
      }
    }
    cx.fillStyle = INK; cx.fillRect(0, 0, W, rh);
    cx.fillStyle = PAPER;
    for (c = 0; c < ncol; c++) cx.fillText(String(head[c] || '').slice(0, Math.max(2, Math.floor(cw / (fs * .6)))), c * cw + 4, rh / 2);
  };
})();
