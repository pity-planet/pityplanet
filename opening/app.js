/* .webwobble opening: inputs, effect stack, controls. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var lang = document.documentElement.lang === 'ko' ? 'ko' : 'en';
  var L = function (pair) { return pair[lang === 'ko' ? 1 : 0]; };

  var TXT = {
    hintView: ['Pick a tool below the picture to draw a curve or drag blocks.', '그림 아래에서 도구를 골라 곡선을 그리거나 블록을 끈다.'],
    hintCurve: ['Draw a shape with a finger or the mouse. Text ripples only inside it.', '손가락이나 마우스로 모양을 그린다. 글자는 그 안에서만 일렁인다.'],
    hintDrag: ['Drag across the picture. Blocks under the pointer are pulled and smeared.', '그림 위를 끌면 포인터 아래의 블록이 끌려가며 번진다.'],
    noCam: ['The camera could not be opened. Check the permission for this site.', '카메라를 열 수 없다. 이 사이트의 카메라 권한을 확인한다.'],
    noVid: ['This video could not be played.', '이 영상을 재생할 수 없다.'],
    noImg: ['This image could not be read.', '이 이미지를 읽을 수 없다.'],
    csvEmpty: ['The table is empty.', '표가 비어 있다.'],
    paused: ['Pause', '멈춤'], play: ['Play', '재생'],
    pausedL: ['Paused', '멈춰 있다'], reduced: ['Motion is paused because the device asks for less motion. Press Play to start.', '기기 설정이 움직임 줄이기라서 멈춰 있다. 재생을 누르면 시작한다.'],
    inSample: ['Sample picture.', '샘플 그림이다.'], inImage: ['Image loaded.', '이미지를 불러왔다.'], inVideo: ['Video loaded. It plays in a loop and stays on this device.', '영상을 불러왔다. 반복 재생되며 이 기기를 벗어나지 않는다.'],
    inCam: ['Camera on. Nothing is recorded or sent.', '카메라가 켜졌다. 녹화하거나 전송하지 않는다.'], inCsv: ['Table loaded. Rows scroll slowly; numbers become bars.', '표를 불러왔다. 행이 천천히 올라가고 숫자는 막대가 된다.'],
    off: ['Off', '끔'], on: ['On', '켬'], up: ['Move up', '위로'], down: ['Move down', '아래로']
  };

  /* ---------- effect definitions ---------- */
  var FX = [
    { id: 'slit', fn: 'slit', on: false, t: ['Slit scan', '슬릿 스캔'], d: ['Each column reads a different moment, so time smears across the picture. Stills drift slowly to give it motion.', '열마다 다른 순간을 읽어 시간이 화면에 번진다. 정지 이미지는 천천히 흔들려 움직임이 생긴다.'], p: [
      { k: 'mode', t: 'sel', v: 'h', o: [['h', ['Columns', '가로 방향']], ['v', ['Rows', '세로 방향']], ['r', ['Rings', '동심원']], ['d', ['Diagonal', '대각선']]], l: ['Direction', '방향'] },
      { k: 'depth', t: 'range', v: 20, min: 6, max: 32, step: 2, l: ['Depth (frames)', '깊이 (프레임)'] },
      { k: 'spread', t: 'range', v: .8, min: .1, max: 1, step: .05, l: ['Spread', '퍼짐'] },
      { k: 'wob', t: 'range', v: .3, min: 0, max: 1, step: .05, l: ['Breathing', '숨쉬기'] },
      { k: 'drift', t: 'range', v: 1, min: 0, max: 2, step: .1, l: ['Still drift', '정지 이미지 흔들림'] }] },
    { id: 'mosh', fn: 'mosh', on: true, t: ['Datamosh', '데이터모시'], d: ['Blocks keep their old pixels and drag along motion, so the picture smears and bleeds. Drag over the picture with the block tool to pull blocks by hand.', '블록이 옛 픽셀을 쥔 채 움직임을 따라 끌려가며 화면이 번진다. 블록 끌기 도구로 직접 끌어 볼 수 있다.'], p: [
      { k: 'block', t: 'range', v: 16, min: 8, max: 48, step: 4, l: ['Block size', '블록 크기'] },
      { k: 'flow', t: 'range', v: 1.5, min: 0, max: 10, step: .5, l: ['Drift of blocks', '블록 흐름'] },
      { k: 'strength', t: 'range', v: 1.4, min: 0, max: 3, step: .1, l: ['Follow motion', '움직임 따라가기'] },
      { k: 'bleed', t: 'range', v: 2, min: 0, max: 10, step: 1, l: ['Bleed (px)', '번짐 (px)'] },
      { k: 'hold', t: 'range', v: .1, min: 0, max: .9, step: .05, l: ['Stuck blocks', '멈춘 블록'] },
      { k: 'refresh', t: 'range', v: .08, min: 0, max: .3, step: .01, l: ['Return to live', '원본으로 돌아옴'] },
      { k: 'track', t: 'chk', v: true, l: ['Follow video and camera motion', '영상·카메라 움직임 따라가기'] }] },
    { id: 'sort', fn: 'sort', on: false, t: ['Pixel sort', '픽셀 정렬'], d: ['Runs of pixels within a brightness range are sorted into streaks.', '밝기 범위 안의 픽셀 줄이 정렬되어 줄무늬가 된다.'], p: [
      { k: 'dir', t: 'sel', v: 'h', o: [['h', ['Horizontal', '가로']], ['v', ['Vertical', '세로']]], l: ['Direction', '방향'] },
      { k: 'order', t: 'sel', v: 'asc', o: [['asc', ['Dark to light', '어두운 쪽부터']], ['desc', ['Light to dark', '밝은 쪽부터']]], l: ['Order', '순서'] },
      { k: 'lo', t: 'range', v: 40, min: 0, max: 250, step: 5, l: ['From brightness', '밝기 시작'] },
      { k: 'hi', t: 'range', v: 215, min: 5, max: 255, step: 5, l: ['To brightness', '밝기 끝'] },
      { k: 'run', t: 'range', v: 160, min: 10, max: 900, step: 10, l: ['Longest streak (px)', '가장 긴 줄 (px)'] },
      { k: 'sweep', t: 'range', v: 25, min: 0, max: 90, step: 5, l: ['Slow sweep', '느린 흔들림'] }] },
    { id: 'mosaic', fn: 'mosaic', on: false, t: ['Tile mosaic', '타일 모자이크'], d: ['The picture becomes tiles of one average colour each.', '화면이 타일로 바뀌고 타일마다 평균 색 하나를 갖는다.'], p: [
      { k: 'shape', t: 'sel', v: 'sq', o: [['sq', ['Square', '네모']], ['dot', ['Dot', '동그라미']], ['dia', ['Diamond', '마름모']]], l: ['Shape', '모양'] },
      { k: 'size', t: 'range', v: 14, min: 4, max: 48, step: 2, l: ['Tile size', '타일 크기'] },
      { k: 'gap', t: 'range', v: 2, min: 0, max: 8, step: 1, l: ['Gap (px)', '간격 (px)'] },
      { k: 'levels', t: 'range', v: 0, min: 0, max: 8, step: 1, l: ['Colour steps (0 = all)', '색 단계 (0 = 전체)'] },
      { k: 'bg', t: 'sel', v: 'ink', o: [['ink', ['Ink', '검정']], ['paper', ['Paper', '종이']], ['keep', ['Keep picture', '그림 유지']]], l: ['Behind the tiles', '타일 뒤'] },
      { k: 'brick', t: 'chk', v: false, l: ['Offset every other row', '한 줄씩 어긋나게'] },
      { k: 'bylum', t: 'chk', v: false, l: ['Dot size follows brightness', '밝기에 따라 크기 변화'] }] },
    { id: 'ascii', fn: 'ascii', on: false, t: ['ASCII', '아스키'], d: ['The picture is redrawn as characters.', '화면을 글자로 다시 그린다.'], p: [
      { k: 'ramp', t: 'sel', v: 'classic', o: [['classic', ['Classic', '기본']], ['slash', ['Slashes', '빗금']], ['hangul', ['Hangul', '한글']], ['bin', ['Zero and one', '0과 1']]], l: ['Characters', '글자'] },
      { k: 'cell', t: 'range', v: 11, min: 7, max: 22, step: 1, l: ['Size', '크기'] },
      { k: 'contrast', t: 'range', v: 1.3, min: .5, max: 3, step: .1, l: ['Contrast', '대비'] },
      { k: 'colors', t: 'sel', v: 'ink', o: [['ink', ['Ink on paper', '종이 위 먹']], ['paper', ['Paper on ink', '먹 위 종이']], ['acc', ['Orange on paper', '종이 위 주황']], ['src', ['Picture colours', '그림 색']]], l: ['Colour', '색'] },
      { k: 'invert', t: 'chk', v: false, l: ['Invert', '반전'] }] },
    { id: 'ripple', fn: 'ripple', on: true, t: ['Rippling text in a curve', '곡선 안에서 일렁이는 글자'], d: ['Text covers the picture. Only inside the drawn shape does it ripple. Use the curve tool to draw your own.', '글자가 화면을 덮고, 그려 둔 모양 안에서만 일렁인다. 곡선 도구로 직접 그린다.'], p: [
      { k: 'text', t: 'sel', v: 'tags', o: [['tags', ['Tags', '태그']], ['csv', ['Table values', '표 값']], ['own', ['My text', '직접 쓴 글']]], l: ['Text', '글자'] },
      { k: 'own', t: 'txt', v: '.webwobble', l: ['My text', '직접 쓴 글'] },
      { k: 'size', t: 'range', v: 13, min: 8, max: 28, step: 1, l: ['Text size', '글자 크기'] },
      { k: 'amp', t: 'range', v: 6, min: 0, max: 24, step: 1, l: ['Ripple height (px)', '일렁임 높이 (px)'] },
      { k: 'wave', t: 'range', v: 70, min: 20, max: 240, step: 5, l: ['Wavelength (px)', '파장 (px)'] },
      { k: 'speed', t: 'range', v: .6, min: 0, max: 2, step: .05, l: ['Speed', '속도'] },
      { k: 'veil', t: 'range', v: .55, min: 0, max: 1, step: .05, l: ['Veil inside the shape', '모양 안 베일'] },
      { k: 'outside', t: 'range', v: .22, min: 0, max: 1, step: .02, l: ['Text outside the shape', '모양 밖 글자 농도'] },
      { k: 'color', t: 'sel', v: 'ink', o: [['ink', ['Ink', '검정']], ['accent', ['Orange', '주황']], ['paper', ['Paper', '종이']]], l: ['Text colour', '글자 색'] },
      { k: 'brush', t: 'range', v: 14, min: 0, max: 80, step: 2, l: ['Line thickness (px)', '선 두께 (px)'] },
      { k: 'soft', t: 'range', v: 3, min: 0, max: 16, step: 1, l: ['Edge softness', '가장자리 부드러움'] },
      { k: 'invert', t: 'chk', v: false, l: ['Ripple outside instead', '바깥에서 일렁이기'] }] }
  ];
  /* order the user sees; mosh + ripple on by default */
  var ORDER = ['slit', 'mosh', 'sort', 'mosaic', 'ascii', 'ripple'];
  var byId = {}; FX.forEach(function (f) { byId[f.id] = f; f.P = {}; f.p.forEach(function (q) { f.P[q.k] = q.v; }); f.st = WW[f.fn].init(); });

  var TAGS_TEXT = '데이터모시 datamosh データモッシュ 픽셀 정렬 pixel sort ピクセルソート 슬릿 스캔 slit-scan スリットスキャン 타일 모자이크 tile mosaic モザイク 아스키 ascii 곡선 마스크 curve mask 曲線マスク 일렁이는 글자 rippling text 揺れる文字 웹캠 webcam 영상 video 動画 이미지 image 画像 /  // ';
  var DEFAULT_CURVE = [[.05, .43], [.2, .3], [.36, .27], [.5, .38], [.64, .47], [.8, .42], [.95, .3], [.98, .42], [.88, .6], [.72, .67], [.56, .61], [.42, .53], [.28, .55], [.14, .63], [.03, .54]];
  var curve = DEFAULT_CURVE.map(function (p) { return p.slice(); }), curveVer = 1;

  /* ---------- state ---------- */
  var W = 576, H = 720, out = $('#out'), ov = $('#ov'), octx = out.getContext('2d'), vctx = ov.getContext('2d');
  var srcCv = document.createElement('canvas'), sctx = srcCv.getContext('2d', { willReadFrequently: true });
  var bufA, bufB, imgData, srcPix, staticDirty = true;
  var facing = 'user';
  var input = { kind: 'sample', media: null, csv: null, video: null, stream: null };
  var tool = 'view', paused = false, t0 = performance.now(), tNow = 0, tOffset = 0, lastDraw = 0, fps = 0, frames = 0, fpsT = performance.now();
  var reduced = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduced) paused = true;
  var needDraw = true, lowCount = 0, rec = null, recT0 = 0, recChunks = [];

  var SAMPLE_CSV = (function () {
    var s = 'n,sine,cosine,triangle,steps,wobble\n';
    for (var i = 0; i < 60; i++) {
      var tri = Math.abs(((i % 20) / 10) - 1);
      s += i + ',' + Math.sin(i / 6).toFixed(3) + ',' + Math.cos(i / 9).toFixed(3) + ',' + tri.toFixed(2) + ',' + (Math.floor(i / 8) * 7) + ',' + (Math.sin(i * 1.3) * Math.cos(i * .4)).toFixed(3) + '\n';
    }
    return s;
  })();

  function setSize() {
    var ratio = $('#ratio').value.split(':'), rw = +ratio[0], rh = +ratio[1], long = +$('#detail').value;
    if (rw >= rh) { W = long; H = Math.round(long * rh / rw); } else { H = long; W = Math.round(long * rw / rh); }
    W &= ~1; H &= ~1;
    out.width = ov.width = srcCv.width = W; out.height = ov.height = srcCv.height = H;
    bufA = new Uint32Array(W * H); bufB = new Uint32Array(W * H);
    imgData = new ImageData(new Uint8ClampedArray(bufB.buffer), W, H);
    srcPix = new Uint32Array(W * H);
    FX.forEach(function (f) { if (WW[f.fn].reset) WW[f.fn].reset(f.st); });
    staticDirty = true; needDraw = true; curveVer++;
    $('#status').textContent = W + '×' + H;
  }

  /* ---------- source ---------- */
  function coverDraw(el, w, h, mirror) {
    var s = Math.max(W / w, H / h), dw = w * s, dh = h * s;
    sctx.save();
    if (mirror) { sctx.translate(W, 0); sctx.scale(-1, 1); }
    sctx.drawImage(el, (W - dw) / 2, (H - dh) / 2, dw, dh);
    sctx.restore();
  }
  function drawSample() {
    var c = sctx, g = c.createLinearGradient(0, 0, W, H);
    g.addColorStop(0, '#EDECE7'); g.addColorStop(1, '#86857F'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    c.fillStyle = '#FF3D00'; c.beginPath(); c.arc(W * .62, H * .34, W * .3, 0, 7); c.fill();
    c.fillStyle = '#0B0B0B'; c.save(); c.translate(W * .1, H * .78); c.rotate(-.28); c.fillRect(0, 0, W * 1.1, H * .09); c.restore();
    c.fillStyle = '#F7F6F3'; for (var i = 0; i < 7; i++) c.fillRect(W * .06 + i * W * .045, H * .08, W * .02, H * (.18 + .05 * (i % 3)));
    c.fillStyle = '#0B0B0B'; c.beginPath(); c.arc(W * .28, H * .55, W * .11, 0, 7); c.fill();
    c.fillStyle = '#F7F6F3'; c.beginPath(); c.arc(W * .28, H * .55, W * .045, 0, 7); c.fill();
    var fs = Math.round(W * .122); c.font = '700 ' + fs + 'px OpUnb, sans-serif'; c.textBaseline = 'alphabetic';
    var a = '.web', b = 'wobble', wa = c.measureText(a).width;
    c.save(); c.translate(W * .06, H * .95); c.fillStyle = '#FF3D00'; c.fillText(a, 0, 0); c.fillStyle = '#0B0B0B'; c.fillText(b, wa, 0); c.restore();
  }
  function renderStatic() {
    var c = sctx; c.fillStyle = '#000'; c.fillRect(0, 0, W, H);
    if (input.kind === 'sample') drawSample();
    else if (input.kind === 'image' && input.media) coverDraw(input.media, input.media.naturalWidth, input.media.naturalHeight, false);
    srcPix.set(new Uint32Array(sctx.getImageData(0, 0, W, H).data.buffer));
    staticDirty = false;
  }
  function getSource(t) {
    var k = input.kind;
    if (k === 'video' || k === 'webcam') {
      var v = input.video;
      if (v && v.readyState >= 2 && v.videoWidth) {
        sctx.fillStyle = '#000'; sctx.fillRect(0, 0, W, H);
        coverDraw(v, v.videoWidth, v.videoHeight, k === 'webcam' && facing === 'user');
        srcPix.set(new Uint32Array(sctx.getImageData(0, 0, W, H).data.buffer));
      }
      return srcPix;
    }
    if (k === 'csv') {
      WW.drawCSV(sctx, W, H, input.csv || [], t, paused ? 0 : .5);
      srcPix.set(new Uint32Array(sctx.getImageData(0, 0, W, H).data.buffer));
      return srcPix;
    }
    if (staticDirty) renderStatic();
    return srcPix;
  }

  function stopMedia() {
    if (input.stream) { input.stream.getTracks().forEach(function (t) { t.stop(); }); input.stream = null; }
    if (input.video) { input.video.pause(); input.video.removeAttribute('src'); input.video.srcObject = null; input.video.load(); }
    if (input.url) { URL.revokeObjectURL(input.url); input.url = null; }
    input.video = null; input.media = null;
  }
  function note(key) { $('#inote').textContent = L(TXT[key]); }
  function setInput(kind) {
    $$('#inputs button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.in === kind); });
    input.kind = kind; staticDirty = true; needDraw = true;
    FX.forEach(function (f) { if (WW[f.fn].reset) WW[f.fn].reset(f.st); });
    $('#csvbox').hidden = kind !== 'csv'; if (kind !== 'webcam') $('#flip').hidden = true;
  }
  function makeVideo() {
    var v = document.createElement('video');
    v.muted = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('webkit-playsinline', ''); v.loop = true; v.autoplay = true;
    return v;
  }
  function useSample() { stopMedia(); setInput('sample'); note('inSample'); }
  function useImage(file) {
    var url = URL.createObjectURL(file), im = new Image();
    im.onload = function () { stopMedia(); input.media = im; input.url = url; setInput('image'); note('inImage'); };
    im.onerror = function () { URL.revokeObjectURL(url); note('noImg'); };
    im.src = url;
  }
  function useVideo(file) {
    var url = URL.createObjectURL(file), v = makeVideo();
    v.onerror = function () { note('noVid'); };
    v.src = url;
    var p = v.play(); if (p && p.catch) p.catch(function () {});
    stopMedia(); input.video = v; input.url = url; setInput('video'); note('inVideo');
    if (paused) {}
  }
  function useCam() {
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) { note('noCam'); return; }
    navigator.mediaDevices.getUserMedia({ video: { facingMode: facing, width: { ideal: 960 }, height: { ideal: 720 } }, audio: false }).then(function (stream) {
      stopMedia();
      var v = makeVideo(); v.srcObject = stream; input.stream = stream; input.video = v;
      var p = v.play(); if (p && p.catch) p.catch(function () {});
      setInput('webcam'); note('inCam'); $('#flip').hidden = false;
    }).catch(function () { note('noCam'); });
  }
  function useCSV(text) {
    var rows = WW.parseCSV(text || '');
    if (!rows.length) { note('csvEmpty'); return; }
    stopMedia(); input.csv = rows; input.csvText = text; setInput('csv'); note('inCsv');
  }

  /* ---------- render loop ---------- */
  function csvText() {
    if (!input.csv) return '';
    var parts = []; input.csv.slice(0, 80).forEach(function (r) { r.slice(0, 12).forEach(function (c) { if (c.trim()) parts.push(c.trim().replace(/\s+/g, '_')); }); });
    return parts.join(' ');
  }
  function textFor() {
    var P = byId.ripple.P;
    if (P.text === 'csv') return csvText() || (SAMPLE_CSV.replace(/[\n,]+/g, ' '));
    if (P.text === 'own') return P.own || '.webwobble';
    return TAGS_TEXT;
  }
  function frame(now) {
    requestAnimationFrame(frame);
    if (document.hidden) return;
    if (now - lastDraw < 33) return;                /* 30 fps at most */
    var live = input.kind === 'video' || input.kind === 'webcam';
    var anim = !paused;
    if (!anim && !needDraw) return;
    lastDraw = now;
    if (anim) tNow = (now - t0) / 1000 + tOffset; else if (!needDraw) return;
    needDraw = false; updateCap();
    var env = { t: tNow, moving: live && anim, text: textFor(), curve: curve, curveVer: curveVer };
    var src = getSource(tNow), a = bufA, b = bufB, cur = src;
    a.set(src); cur = a;
    ORDER.forEach(function (id) {
      var f = byId[id]; if (!f.on) return;
      var dst = cur === a ? b : a, res = WW[f.fn].run(f.st, cur, dst, W, H, f.P, env);
      cur = res;
    });
    if (cur !== bufB) bufB.set(cur);
    octx.putImageData(imgData, 0, 0);
    drawOverlay();
    if (rec && rec.state === 'recording' && now - recT0 > 60000) stopRec();
    frames++; if (now - fpsT > 1000) {
      if (frames < 16 && !paused && !rec && lowCount++ >= 2 && $('#detail').value !== '480') { var o = $('#detail'); o.selectedIndex = Math.max(0, o.selectedIndex - 1); setSize(); lowCount = 0; frames = 0; fpsT = now; return; }
      if (frames >= 20) lowCount = 0; fps = frames; frames = 0; fpsT = now; $('#status').textContent = W + '×' + H + '  ' + fps + ' fps' + (paused ? '  ' + L(TXT.pausedL) : ''); }
  }

  function updateCap() {
    var names = ORDER.filter(function (id) { return byId[id].on; }).map(function (id) { return L(byId[id].t); });
    var inn = { sample: ['Sample', '샘플'], image: ['Image', '이미지'], video: ['Video', '영상'], webcam: ['Camera', '카메라'], csv: ['Table', '표'] }[input.kind];
    $('#cap').innerHTML = '<b>' + (lang === 'ko' ? '그림 1' : 'Fig. 1') + '</b> ' + L(inn) + (names.length ? ' → ' + names.join(' → ') : '');
  }
  function drawOverlay() {
    vctx.clearRect(0, 0, W, H);
    var show = tool === 'curve' || (byId.ripple.on && tool !== 'view');
    var pts = drawing ? draft : curve;
    if (!show || pts.length < 2) return;
    vctx.save(); vctx.lineWidth = Math.max(2, W / 240); vctx.strokeStyle = '#FF3D00'; vctx.setLineDash([W / 60, W / 90]); vctx.lineJoin = 'round';
    vctx.beginPath();
    var n = pts.length;
    if (!drawing && n > 2) {
      vctx.moveTo((pts[n - 1][0] + pts[0][0]) / 2 * W, (pts[n - 1][1] + pts[0][1]) / 2 * H);
      for (var i = 0; i < n; i++) { var a = pts[i], c = pts[(i + 1) % n]; vctx.quadraticCurveTo(a[0] * W, a[1] * H, (a[0] + c[0]) / 2 * W, (a[1] + c[1]) / 2 * H); }
      vctx.closePath();
    } else { vctx.moveTo(pts[0][0] * W, pts[0][1] * H); for (var j = 1; j < n; j++) vctx.lineTo(pts[j][0] * W, pts[j][1] * H); }
    vctx.stroke(); vctx.restore();
  }

  /* ---------- pointer tools ---------- */
  var drawing = false, draft = [], last = null;
  function pos(e) { var r = ov.getBoundingClientRect(); return [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height]; }
  ov.addEventListener('pointerdown', function (e) {
    if (tool === 'view') return;
    ov.setPointerCapture(e.pointerId); var p = pos(e);
    if (tool === 'curve') { drawing = true; draft = [p]; } else last = p;
    needDraw = true; e.preventDefault();
  });
  ov.addEventListener('pointermove', function (e) {
    if (tool === 'view') return;
    var p = pos(e);
    if (tool === 'curve' && drawing) {
      var q = draft[draft.length - 1];
      if (Math.hypot((p[0] - q[0]) * W, (p[1] - q[1]) * H) > 5) { draft.push(p); needDraw = true; }
    } else if (tool === 'drag' && last) {
      var f = byId.mosh;
      if (!f.on) { f.on = true; renderFX(); }
      WW.mosh.push(f.st, p[0] * W, p[1] * H, (p[0] - last[0]) * W * 1.5, (p[1] - last[1]) * H * 1.5, Math.max(f.P.block * 2, 28));
      last = p; needDraw = true;
    }
  });
  function endPtr() {
    if (tool === 'curve' && drawing) {
      drawing = false;
      if (draft.length >= 2) { curve = draft.length > 90 ? thin(draft, 90) : draft.slice(); curveVer++; var r = byId.ripple; if (!r.on) { r.on = true; renderFX(); } }
      draft = [];
    }
    last = null; needDraw = true;
  }
  function thin(a, n) { var o = [], s = (a.length - 1) / (n - 1); for (var i = 0; i < n; i++) o.push(a[Math.round(i * s)]); return o; }
  ov.addEventListener('pointerup', endPtr); ov.addEventListener('pointercancel', endPtr);

  function setTool(t) {
    tool = t; $('#stage').className = 'stage tool-' + t;
    $$('#tools button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.tool === t); });
    $('#hint').textContent = t === 'curve' ? L(TXT.hintCurve) : t === 'drag' ? L(TXT.hintDrag) : '';
    needDraw = true;
  }

  /* ---------- controls ---------- */
  function fmt(v) { return (Math.round(v * 100) / 100).toString(); }
  function renderFX() {
    var box = $('#fx'); box.innerHTML = '';
    ORDER.forEach(function (id, idx) {
      var f = byId[id], card = document.createElement('div'); card.className = 'fx' + (f.on ? '' : ' off');
      var head = document.createElement('header');
      head.innerHTML = '<h3></h3>';
      $('h3', head).textContent = L(f.t);
      var sw = document.createElement('button'); sw.type = 'button'; sw.className = 'sw'; sw.setAttribute('aria-pressed', f.on); sw.textContent = L(f.on ? TXT.on : TXT.off);
      sw.onclick = function () { f.on = !f.on; if (f.on && WW[f.fn].reset) WW[f.fn].reset(f.st); needDraw = true; renderFX(); };
      var up = document.createElement('button'); up.type = 'button'; up.className = 'mv'; up.textContent = '↑'; up.setAttribute('aria-label', L(TXT.up)); up.disabled = idx === 0;
      var dn = document.createElement('button'); dn.type = 'button'; dn.className = 'mv'; dn.textContent = '↓'; dn.setAttribute('aria-label', L(TXT.down)); dn.disabled = idx === ORDER.length - 1;
      up.onclick = function () { ORDER.splice(idx, 1); ORDER.splice(idx - 1, 0, id); needDraw = true; renderFX(); };
      dn.onclick = function () { ORDER.splice(idx, 1); ORDER.splice(idx + 1, 0, id); needDraw = true; renderFX(); };
      head.appendChild(sw); head.appendChild(up); head.appendChild(dn); card.appendChild(head);
      var body = document.createElement('div'); body.className = 'body';
      var d = document.createElement('p'); d.className = 'desc'; d.textContent = L(f.d); body.appendChild(d);
      f.p.forEach(function (q) {
        var w = document.createElement('div'); w.className = 'pr' + (q.t === 'chk' ? ' chk' : '');
        var uid = 'p-' + f.id + '-' + q.k;
        if (q.t === 'range') {
          w.innerHTML = '<div class="lab"><label for="' + uid + '"></label><output></output></div><input type="range" id="' + uid + '" min="' + q.min + '" max="' + q.max + '" step="' + q.step + '">';
          var inp = $('input', w), outp = $('output', w); $('label', w).textContent = L(q.l);
          inp.value = f.P[q.k]; outp.textContent = fmt(f.P[q.k]);
          inp.oninput = function () { f.P[q.k] = +inp.value; outp.textContent = fmt(+inp.value); needDraw = true; };
        } else if (q.t === 'sel') {
          w.innerHTML = '<label for="' + uid + '"></label><select id="' + uid + '"></select>';
          $('label', w).textContent = L(q.l); var sel = $('select', w);
          q.o.forEach(function (o) { var op = document.createElement('option'); op.value = o[0]; op.textContent = L(o[1]); sel.appendChild(op); });
          sel.value = f.P[q.k]; sel.onchange = function () { f.P[q.k] = sel.value; needDraw = true; };
        } else if (q.t === 'chk') {
          w.innerHTML = '<label><input type="checkbox"><span></span></label>'; $('span', w).textContent = L(q.l);
          var cb = $('input', w); cb.checked = !!f.P[q.k]; cb.onchange = function () { f.P[q.k] = cb.checked; needDraw = true; };
        } else if (q.t === 'txt') {
          w.innerHTML = '<label for="' + uid + '"></label><input type="text" id="' + uid + '" maxlength="200" style="min-height:44px;border:1px solid #0B0B0B;background:#fff;padding:0 10px">';
          $('label', w).textContent = L(q.l); var ti = $('input', w); ti.value = f.P[q.k];
          ti.oninput = function () { f.P[q.k] = ti.value; if (f.P.text !== 'own') f.P.text = 'own'; needDraw = true; };
        }
        body.appendChild(w);
      });
      if (f.id === 'ripple') {
        var row = document.createElement('div'); row.className = 'presets';
        [['reset', ['Default curve', '기본 곡선']], ['clear', ['Clear curve', '곡선 지우기']]].forEach(function (a) {
          var b = document.createElement('button'); b.type = 'button'; b.textContent = L(a[1]);
          b.onclick = function () { curve = a[0] === 'reset' ? DEFAULT_CURVE.map(function (p) { return p.slice(); }) : []; curveVer++; needDraw = true; };
          row.appendChild(b);
        });
        body.appendChild(row);
      }
      card.appendChild(body); box.appendChild(card);
    });
  }

  var PRESETS = [
    { n: ['Mosh', '모시'], on: ['mosh', 'ripple'], o: { mosh: { flow: 3, hold: .15, refresh: .03 } } },
    { n: ['Text wave', '글자 물결'], on: ['ripple'], o: { ripple: { amp: 9, veil: .6 } } },
    { n: ['Scan + sort', '스캔 + 정렬'], on: ['slit', 'sort'], o: {} },
    { n: ['Tiles + ascii', '타일 + 아스키'], on: ['mosaic', 'ascii'], o: { mosaic: { size: 18, bg: 'keep' }, ascii: { colors: 'src', cell: 9 } } },
    { n: ['Everything, gently', '전부 순하게'], on: ['slit', 'mosh', 'sort', 'ripple'], o: { slit: { spread: .5 }, mosh: { flow: 2 }, sort: { run: 80 } } },
    { n: ['Shuffle', '무작위'], rnd: true }
  ];
  function applyPreset(p) {
    FX.forEach(function (f) { f.on = false; f.p.forEach(function (q) { f.P[q.k] = q.v; }); if (WW[f.fn].reset) WW[f.fn].reset(f.st); });
    if (p.rnd) {
      var n = 2 + Math.floor(Math.random() * 2), ids = ORDER.slice().sort(function () { return Math.random() - .5; }).slice(0, n);
      ids.forEach(function (id) {
        var f = byId[id]; f.on = true;
        f.p.forEach(function (q) {
          if (q.t === 'range') { var span = q.max - q.min, v = q.min + Math.random() * span; f.P[q.k] = Math.round(v / q.step) * q.step; }
          else if (q.t === 'sel' && q.k !== 'text') f.P[q.k] = q.o[Math.floor(Math.random() * q.o.length)][0];
        });
        if (f.id === 'sort') { f.P.lo = Math.min(f.P.lo, 150); f.P.hi = Math.max(f.P.hi, f.P.lo + 60); }
        if (f.id === 'ripple') { f.P.text = 'tags'; f.P.veil = Math.max(.35, f.P.veil); f.P.outside = Math.min(.5, f.P.outside); f.P.amp = Math.min(f.P.amp, 14); }
        if (f.id === 'mosaic') f.P.size = Math.max(f.P.size, 8);
      });
    } else {
      p.on.forEach(function (id) { byId[id].on = true; });
      Object.keys(p.o).forEach(function (id) { Object.keys(p.o[id]).forEach(function (k) { byId[id].P[k] = p.o[id][k]; }); });
    }
    needDraw = true; renderFX();
  }
  function renderPresets() {
    var box = $('#presets'); box.innerHTML = '';
    PRESETS.forEach(function (p) { var b = document.createElement('button'); b.type = 'button'; b.textContent = L(p.n); b.onclick = function () { applyPreset(p); }; box.appendChild(b); });
  }

  /* ---------- save ---------- */
  function savePNG() {
    var s = +$('#xs').value, c = document.createElement('canvas'); c.width = W * s; c.height = H * s;
    var x = c.getContext('2d'); x.imageSmoothingEnabled = false; x.drawImage(out, 0, 0, c.width, c.height);
    c.toBlob(function (blob) {
      if (!blob) return;
      var name = 'webwobble-' + new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19) + '.png';
      var file = null; try { file = new File([blob], name, { type: 'image/png' }); } catch (e) {}
      var touch = window.matchMedia && matchMedia('(pointer:coarse)').matches;
      if (touch && file && navigator.canShare && navigator.canShare({ files: [file] })) { navigator.share({ files: [file] }).catch(function () {}); return; }
      var url = URL.createObjectURL(blob), a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click();
      setTimeout(function () { a.remove(); URL.revokeObjectURL(url); }, 4000);
    }, 'image/png');
  }

  /* ---------- video record ---------- */
  function pickMime() {
    var c = ['video/mp4;codecs=avc1', 'video/mp4', 'video/webm;codecs=vp9', 'video/webm;codecs=vp8', 'video/webm'];
    for (var i = 0; i < c.length; i++) if (window.MediaRecorder && MediaRecorder.isTypeSupported && MediaRecorder.isTypeSupported(c[i])) return c[i];
    return '';
  }
  function stopRec() { if (rec && rec.state === 'recording') rec.stop(); }
  function toggleRec() {
    if (rec && rec.state === 'recording') { stopRec(); return; }
    if (!window.MediaRecorder || !out.captureStream) { $('#status').textContent = lang === 'ko' ? '이 브라우저는 녹화를 지원하지 않는다.' : 'This browser cannot record.'; return; }
    if (paused) { paused = false; setPauseLabel(); }
    var mime = pickMime(), stream = out.captureStream(30), chunks = [];
    try { rec = new MediaRecorder(stream, mime ? { mimeType: mime, videoBitsPerSecond: 6e6 } : { videoBitsPerSecond: 6e6 }); } catch (e) { rec = new MediaRecorder(stream); }
    rec.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); };
    rec.onstop = function () {
      var type = rec.mimeType || mime || 'video/webm', ext = /mp4/.test(type) ? 'mp4' : 'webm', blob = new Blob(chunks, { type: type });
      $('#rec').setAttribute('aria-pressed', 'false'); setRecLabel(false); rec = null;
      var name = 'webwobble-' + new Date().toISOString().replace(/[:.]/g, '-').slice(0, 19) + '.' + ext, file = null;
      try { file = new File([blob], name, { type: type }); } catch (e) {}
      if (window.matchMedia && matchMedia('(pointer:coarse)').matches && file && navigator.canShare && navigator.canShare({ files: [file] })) { navigator.share({ files: [file] }).catch(function () {}); return; }
      var url = URL.createObjectURL(blob), a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click();
      setTimeout(function () { a.remove(); URL.revokeObjectURL(url); }, 6000);
    };
    rec.start(500); recT0 = performance.now(); $('#rec').setAttribute('aria-pressed', 'true'); setRecLabel(true);
  }
  function setRecLabel(on) { $('#rec').innerHTML = on ? '<span class="en">Stop (max 60 s)</span><span class="ko">정지 (최대 60초)</span>' : '<span class="en">Record</span><span class="ko">녹화</span>'; }

  /* ---------- language ---------- */
  function applyLang() {
    document.documentElement.lang = lang; document.title = lang === 'ko' ? '오프닝 | .webwobble' : 'Opening | .webwobble';
    $('#lg').textContent = lang === 'ko' ? 'EN' : '한';
    $('#lg').setAttribute('aria-label', lang === 'ko' ? 'English' : '한국어');
    setPauseLabel(); setRecLabel(!!(rec && rec.state === 'recording'));
    renderFX(); renderPresets(); setTool(tool); if (input.kind) note(({ sample: 'inSample', image: 'inImage', video: 'inVideo', webcam: 'inCam', csv: 'inCsv' })[input.kind]);
    if (reduced && paused) $('#hint').textContent = L(TXT.reduced);
  }
  function setPauseLabel() { $('#pause').innerHTML = '<span class="en">' + TXT[paused ? 'play' : 'paused'][0] + '</span><span class="ko">' + TXT[paused ? 'play' : 'paused'][1] + '</span>'; }

  /* ---------- wire up ---------- */
  function init() {
    $('#lg').onclick = function () { lang = lang === 'ko' ? 'en' : 'ko'; try { localStorage.setItem('pp_lang', lang); } catch (e) {} applyLang(); };
    $$('#tools button').forEach(function (b) { b.onclick = function () { setTool(b.dataset.tool); }; });
    $('#pause').onclick = function () { paused = !paused; if (!paused) tOffset = tNow - (performance.now() - t0) / 1000; setPauseLabel(); needDraw = true; if (!paused && reduced) $('#hint').textContent = ''; };
    $('#key').onclick = function () { WW.mosh.keyframe(byId.mosh.st); needDraw = true; };
    $('#save').onclick = savePNG; $('#rec').onclick = toggleRec;
    $('#flip').onclick = function () { facing = facing === 'user' ? 'environment' : 'user'; useCam(); };
    $('#ratio').value = innerWidth < 700 ? '4:5' : '4:5'; $('#detail').value = innerWidth < 700 ? '640' : '800';
    $('#ratio').onchange = $('#detail').onchange = setSize;
    $$('#inputs button').forEach(function (b) {
      b.onclick = function () {
        var k = b.dataset.in;
        if (k === 'sample') useSample();
        else if (k === 'image') $('#f-image').click();
        else if (k === 'video') $('#f-video').click();
        else if (k === 'webcam') useCam();
        else if (k === 'csv') { if (input.kind === 'csv') $('#f-csv').click(); else { $('#csvta').value = input.csvText || SAMPLE_CSV; useCSV($('#csvta').value); } }
      };
    });
    $('#f-image').onchange = function (e) { if (e.target.files[0]) useImage(e.target.files[0]); e.target.value = ''; };
    $('#f-video').onchange = function (e) { if (e.target.files[0]) useVideo(e.target.files[0]); e.target.value = ''; };
    $('#f-csv').onchange = function (e) {
      var f = e.target.files[0]; if (!f) return;
      var r = new FileReader(); r.onload = function () { $('#csvta').value = String(r.result).slice(0, 400000); useCSV($('#csvta').value); }; r.readAsText(f); e.target.value = '';
    };
    $('#csvapply').onclick = function () { useCSV($('#csvta').value); };
    /* drop or paste a file anywhere on the page */
    function take(f) {
      if (!f) return;
      if (/^image\//.test(f.type)) useImage(f); else if (/^video\//.test(f.type)) useVideo(f);
      else if (/csv|text|\.(csv|tsv|txt)$/i.test(f.type + f.name)) { var r = new FileReader(); r.onload = function () { $('#csvta').value = String(r.result).slice(0, 400000); useCSV($('#csvta').value); }; r.readAsText(f); }
    }
    document.addEventListener('dragover', function (e) { e.preventDefault(); });
    document.addEventListener('drop', function (e) { e.preventDefault(); take(e.dataTransfer && e.dataTransfer.files[0]); });
    document.addEventListener('paste', function (e) { var fs = e.clipboardData && e.clipboardData.files; if (fs && fs[0]) take(fs[0]); });
    document.addEventListener('keydown', function (e) {
      if (/INPUT|TEXTAREA|SELECT/.test((e.target.tagName || ''))) return;
      if (e.key === ' ') { e.preventDefault(); $('#pause').click(); } else if (e.key === 's') savePNG(); else if (e.key === 'k') $('#key').click();
    });
    document.addEventListener('visibilitychange', function () { if (!document.hidden) needDraw = true; });
    setSize();
    var fontsReady = document.fonts && document.fonts.load ? Promise.all([document.fonts.load('13px OpMono', '가a'), document.fonts.load('700 40px OpUnb', '.web')]) : Promise.resolve();
    fontsReady.catch(function () {}).then(function () { staticDirty = true; needDraw = true; FX.forEach(function (f) { if (WW[f.fn].reset) WW[f.fn].reset(f.st); }); });
    applyLang(); useSample();
    requestAnimationFrame(frame);
    window.__wwdebug = { FX: FX, byId: byId, setInput: setInput, get W() { return W; }, get H() { return H; } };
  }
  init();
})();
