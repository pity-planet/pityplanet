import * as THREE from 'three';
import { PLACES, PRODUCTS, KIND, UI, FISH, CRITTERS, SMALLINFO, RES } from './data.js';

/* ---------- constants ---------- */
const R = 30;
const INK = 0x0E0B14, CREAM = 0xF2EDE4, RED = 0xFF3B4E, LILAC = 0xB7AEE0;
const rad = d => d * Math.PI / 180;
const dirFrom = (lat, lon) => new THREE.Vector3(Math.cos(rad(lat)) * Math.cos(rad(lon)), Math.sin(rad(lat)), Math.cos(rad(lat)) * Math.sin(rad(lon)));
const SUN = dirFrom(20, 0);
const qs = new URLSearchParams(location.search);
const hourOverride = qs.get('h') !== null && qs.get('h') !== '' ? parseFloat(qs.get('h')) : null;
function clockH() { if (hourOverride !== null) return hourOverride; const d = new Date(); return d.getHours() + d.getMinutes() / 60 + d.getSeconds() / 3600; }
const dayKey = () => { const d = new Date(); return d.getFullYear() * 10000 + (d.getMonth() + 1) * 100 + d.getDate(); };
function phaseOf(h) { return h < 5 ? 'night' : h < 7.5 ? 'dawn' : h < 11.5 ? 'morning' : h < 17 ? 'afternoon' : h < 19.5 ? 'evening' : 'night'; }
const isRain = h => qs.get('rain') === '1' || (h >= 19 && h < 19.34);
const Y = new THREE.Vector3(0, 1, 0), X = new THREE.Vector3(1, 0, 0), Z = new THREE.Vector3(0, 0, 1);
const $ = id => document.getElementById(id);
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
const rand = rng(48);

/* ---------- save / language ---------- */
let save = { found: [], visited: [], secrets: [], small: {}, ground: null, placed: [], day: 0, garden: [null, null, null, null, null, null], book: {}, friends: {}, lang: (navigator.language || '').startsWith('ko') ? 'ko' : 'en', mute: false };
try { Object.assign(save, JSON.parse(localStorage.getItem('pp3d') || '{}')); const sl = localStorage.getItem('pp_lang') || new URLSearchParams(location.search).get('lang'); if (sl === 'ko' || sl === 'en') save.lang = sl; } catch (e) { }
if (typeof save.small !== 'object' || !save.small) save.small = {};
if (!Array.isArray(save.paint)) save.paint = [];
if (!Array.isArray(save.garden) || save.garden.length !== 6) save.garden = [null, null, null, null, null, null];
const persist = () => { try { localStorage.setItem('pp3d', JSON.stringify(save)); localStorage.setItem('pp_lang', save.lang); } catch (e) { } };
let T = UI[save.lang];

/* ---------- renderer ---------- */
const canvas = $('gl');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
let pr = Math.min(window.devicePixelRatio || 1, 1.75);
renderer.setPixelRatio(pr);
const scene = new THREE.Scene();
scene.background = new THREE.Color(INK);
const camera = new THREE.PerspectiveCamera(55, 1, 0.3, 600);
function resize() {
  const w = window.innerWidth, h = window.innerHeight;
  renderer.setSize(w, h, false);
  camera.aspect = w / h; camera.fov = w / h < 0.8 ? 68 : 55; camera.updateProjectionMatrix();
}
window.addEventListener('resize', resize); resize();

/* ---------- lights, materials ---------- */
const hemi = new THREE.HemisphereLight(0xB7AEE0, 0x241c36, 0.5); scene.add(hemi);
const sunLight = new THREE.DirectionalLight(0xFFF0D8, 3.4);
sunLight.position.copy(SUN).multiplyScalar(100); scene.add(sunLight);

const grad = new THREE.DataTexture(new Uint8Array([60, 120, 190, 255]), 4, 1, THREE.RedFormat);
grad.minFilter = grad.magFilter = THREE.NearestFilter; grad.needsUpdate = true;
const matCache = {};
const mat = (c, extra) => { const k = c + (extra ? JSON.stringify(extra) : ''); return matCache[k] || (matCache[k] = new THREE.MeshToonMaterial(Object.assign({ color: c, gradientMap: grad }, extra || {}))); };
const basic = (c, extra) => new THREE.MeshBasicMaterial(Object.assign({ color: c }, extra || {}));
const outMat = new THREE.MeshBasicMaterial({ color: INK, side: THREE.BackSide });
const catOut = new THREE.MeshBasicMaterial({ color: 0xE9E2F7, side: THREE.BackSide });
function ol(m, s = 1.06, om = outMat) { const o = new THREE.Mesh(m.geometry, om); o.scale.setScalar(s); m.add(o); return m; }
function mk(geo, col, parent, x = 0, y = 0, z = 0, outline = true, extra) {
  const m = new THREE.Mesh(geo, typeof col === 'number' ? mat(col, extra) : col);
  m.position.set(x, y, z); if (parent) parent.add(m); if (outline) ol(m); return m;
}
function placeOn(obj, dir, yaw = 0, lift = 0) {
  obj.position.copy(dir).normalize().multiplyScalar(R + lift);
  obj.quaternion.setFromUnitVectors(Y, dir.clone().normalize()).multiply(new THREE.Quaternion().setFromAxisAngle(Y, yaw));
  return obj;
}
function offsetDir(dir, bearing, dist) { // move along the sphere
  const up = dir.clone().normalize();
  const ref = Math.abs(up.y) > 0.95 ? X : Y;
  const e = new THREE.Vector3().crossVectors(ref, up).normalize(), n = new THREE.Vector3().crossVectors(up, e);
  const t = e.multiplyScalar(Math.cos(bearing)).add(n.multiplyScalar(Math.sin(bearing)));
  return up.multiplyScalar(Math.cos(dist / R)).add(t.multiplyScalar(Math.sin(dist / R))).normalize();
}
const world = new THREE.Group(); scene.add(world);
const colliders = []; // {p:Vector3 (surface), r}
function collide(dir, r, lift = 0) { colliders.push({ p: dir.clone().multiplyScalar(R), r }); }

const dotTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.beginPath(); x.arc(16, 16, 14, 0, 7); x.fill(); return new THREE.CanvasTexture(c); })();
const PM = o => new THREE.PointsMaterial(Object.assign({ map: dotTex, alphaTest: .4 }, o));
/* ---------- stars ---------- */
{
  const n = 900, a = new Float32Array(n * 3), c = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    const v = new THREE.Vector3(rand() - .5, rand() - .5, rand() - .5).normalize().multiplyScalar(260 + rand() * 20);
    a.set([v.x, v.y, v.z], i * 3);
    const col = new THREE.Color(rand() < .25 ? LILAC : CREAM); c.set([col.r, col.g, col.b], i * 3);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(a, 3)); g.setAttribute('color', new THREE.BufferAttribute(c, 3));
  scene.add(new THREE.Points(g, PM({ size: 1.6, vertexColors: true, sizeAttenuation: false, fog: false })));
}

/* ---------- planet ---------- */
const hash3 = (x, y, z) => { const s = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return s - Math.floor(s); };
function vnoise(x, y, z) {
  const xi = Math.floor(x), yi = Math.floor(y), zi = Math.floor(z), xf = x - xi, yf = y - yi, zf = z - zi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf), w = zf * zf * (3 - 2 * zf);
  const l = (a, b, t) => a + (b - a) * t; let r = 0;
  const c = (i, j, k) => hash3(xi + i, yi + j, zi + k);
  return l(l(l(c(0, 0, 0), c(1, 0, 0), u), l(c(0, 1, 0), c(1, 1, 0), u), v), l(l(c(0, 0, 1), c(1, 0, 1), u), l(c(0, 1, 1), c(1, 1, 1), u), v), w);
}
{
  const geo = new THREE.IcosahedronGeometry(R, 28);
  const pos = geo.attributes.position, col = new Float32Array(pos.count * 3);
  const a = new THREE.Color(0x9a90c8), b = new THREE.Color(0xd9d0ea), c = new THREE.Color(0x7f75ae), t = new THREE.Color();
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
    const n = vnoise(x * .11, y * .11, z * .11) * .65 + vnoise(x * .3, y * .3, z * .3) * .35;
    if (n > .62) t.copy(b).lerp(a, Math.min(1, (.8 - n) * 3)); else if (n < .3) t.copy(c).lerp(a, n * 3); else t.copy(a);
    col.set([t.r, t.g, t.b], i * 3);
  }
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const planet = new THREE.Mesh(geo, mat(0xffffff, { vertexColors: true })); world.add(planet); window.__pgeo = geo; window.__pbase = col.slice();
  const core = new THREE.Mesh(new THREE.SphereGeometry(R - 0.3, 16, 12), basic(INK)); world.add(core);
}

/* ring */
const ringDir = dirFrom(-2, 72);
{
  const base = new THREE.Vector3().crossVectors(ringDir, X).normalize();
  const n = base.clone().applyAxisAngle(ringDir, 0.5);
  const q = new THREE.Quaternion().setFromUnitVectors(Z, n);
  const g = new THREE.Group(); g.quaternion.copy(q); world.add(g);
  const torus = new THREE.Mesh(new THREE.TorusGeometry(R + 16, 0.7, 6, 140), mat(CREAM)); g.add(torus);
  const torus2 = new THREE.Mesh(new THREE.TorusGeometry(R + 18.2, 0.35, 6, 140), mat(LILAC)); g.add(torus2);
  const rocks = new THREE.InstancedMesh(new THREE.OctahedronGeometry(0.6, 0), mat(0xffffff), 90);
  const m4 = new THREE.Matrix4(), cc = new THREE.Color();
  for (let i = 0; i < 90; i++) {
    const a = rand() * Math.PI * 2, rr = R + 14 + rand() * 6, s = .4 + rand() * 1.1;
    m4.compose(new THREE.Vector3(Math.cos(a) * rr, Math.sin(a) * rr, (rand() - .5) * 1.6), new THREE.Quaternion().random(), new THREE.Vector3(s, s, s));
    rocks.setMatrixAt(i, m4); rocks.setColorAt(i, cc.set([CREAM, LILAC, 0x8a8795][i % 3]));
  }
  g.add(rocks);
  world.userData.ring = g;
}

/* ---------- height profile (hills, dent, sea) ---------- */
const P = {}; PLACES.forEach(p => { p.dir = dirFrom(p.lat, p.lon); P[p.id] = p; });
function heightAt(dir) {
  let h = 0;
  const hill = P.sock, dh = Math.acos(Math.min(1, dir.dot(hill.dir))) * R;
  if (dh < 7.5) h += 2.2 * Math.sqrt(Math.max(0, 1 - (dh / 7.5) ** 2));
  const dd = Math.acos(Math.min(1, dir.dot(P.dent.dir))) * R;
  if (dd < 3.2) h -= 0.45 * Math.cos(dd / 3.2 * Math.PI / 2);
  const ds = Math.acos(Math.min(1, dir.dot(P.sea.dir))) * R;
  if (ds < 12) h -= 0.3 * Math.min(1, (12 - ds) / 3);
  return h;
}
const slowAt = dir => Math.acos(Math.min(1, dir.dot(P.sea.dir))) * R < 12 ? 0.55 : 1;

/* ---------- places ---------- */
const anim = []; // fns (t, dt)
const nearFns = [];
function group(placeId, yaw = 0) { const g = new THREE.Group(); placeOn(g, P[placeId].dir, yaw); world.add(g); return g; }
function groupAt(dir, yaw = 0, lift = 0) { const g = new THREE.Group(); placeOn(g, dir, yaw, lift); world.add(g); return g; }
const tangent = (placeId, bearing, dist) => offsetDir(P[placeId].dir, bearing, dist);

// Reel Lighthouse
{
  const g = group('lighthouse', 0.6);
  mk(new THREE.CylinderGeometry(1.3, 1.9, 11, 16), CREAM, g, 0, 5.5, 0);
  [2, 5, 8].forEach(y => mk(new THREE.CylinderGeometry(1.9 - y * 0.055 + .04, 1.9 - y * 0.055 + .04, .6, 16), LILAC, g, 0, y, 0, false));
  mk(new THREE.CylinderGeometry(1.6, 1.6, 1.5, 16), LILAC, g, 0, 11.7, 0);
  mk(new THREE.ConeGeometry(1.9, 1.2, 16), INK, g, 0, 13.0, 0);
  mk(new THREE.BoxGeometry(.9, 1.6, .3), INK, g, 0, .8, -1.85, false);
  const reel = new THREE.Group(); reel.position.set(0, 16.2, 0); g.add(reel);
  mk(new THREE.TorusGeometry(2.6, .55, 10, 28), CREAM, reel, 0, 0, 0);
  mk(new THREE.CylinderGeometry(1.5, 1.5, .5, 20).rotateX(Math.PI / 2), RED, reel, 0, 0, 0, false);
  mk(new THREE.CylinderGeometry(.5, .5, .9, 10).rotateX(Math.PI / 2), INK, reel, 0, 0, 0, false);
  for (let i = 0; i < 3; i++) { const b = mk(new THREE.BoxGeometry(.4, 2.2, .3), CREAM, reel, 0, 0, 0, false); b.rotation.z = i * Math.PI * 2 / 3; b.position.set(Math.sin(b.rotation.z) * -1.1, Math.cos(b.rotation.z) * 1.1, 0); }
  const moths = new THREE.Group(); moths.position.y = 13; g.add(moths);
  for (let i = 0; i < 6; i++) { const m = mk(new THREE.TetrahedronGeometry(.22), basic(RED), moths, Math.cos(i * 1.05) * 4, Math.sin(i * 2.1) * .8, Math.sin(i * 1.05) * 4, false); }
  let spin = 0.05;
  anim.push((t, dt) => { const near = P.lighthouse.near; spin += ((near ? 1.2 : 0.06) - spin) * Math.min(1, dt * 2); reel.rotation.z -= spin * dt; moths.rotation.y += dt * .7; moths.children.forEach((m, i) => m.position.y = Math.sin(t * 2 + i) * .8); });
  collide(P.lighthouse.dir, 2.5);
}
// Warm Rock
{
  const g = group('rock', 2);
  const r = mk(new THREE.DodecahedronGeometry(2.6, 0), 0x8a8795, g, 0, .6, 0); r.scale.set(1, .45, 1);
  mk(new THREE.CircleGeometry(1.7, 20).rotateX(-Math.PI / 2), basic(0xFFD9A8, { transparent: true, opacity: .55 }), g, 0, 1.52, 0, false);
  collide(P.rock.dir, 2.6);
}
// Sock Hill
{
  const g = group('sock', 0);
  const hill = new THREE.Mesh(new THREE.SphereGeometry(7.5, 28, 12, 0, Math.PI * 2, 0, Math.PI / 2), mat(0xcfc6e8)); hill.scale.y = 2.2 / 7.5; g.add(hill);
  const N = 36, socks = new THREE.InstancedMesh(new THREE.CapsuleGeometry(.28, 1.0, 3, 6), mat(0xffffff), N);
  const m4 = new THREE.Matrix4(), cc = new THREE.Color(), cols = [CREAM, LILAC, INK, RED, 0x8a8795, CREAM, LILAC];
  for (let i = 0; i < N; i++) {
    const a = rand() * 6.28, d = Math.sqrt(rand()) * 6.6, h = 2.2 * Math.sqrt(Math.max(0, 1 - (d / 7.5) ** 2));
    const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(rand() * 3, rand() * 6, rand() * 3));
    m4.compose(new THREE.Vector3(Math.cos(a) * d, h + .1, Math.sin(a) * d), q, new THREE.Vector3(1, 1, 1));
    socks.setMatrixAt(i, m4); socks.setColorAt(i, cc.set(cols[i % cols.length]));
  }
  g.add(socks);
}
// Cat House
{
  const g = group('house', 1.9); P.house.g = g;
  mk(new THREE.SphereGeometry(3, 22, 12, 0, Math.PI * 2, 0, Math.PI / 2), INK, g, 0, 0, 0, false);
  const tri = new THREE.Shape(); tri.moveTo(-.5, 0); tri.lineTo(.5, 0); tri.lineTo(0, 1.1); tri.closePath();
  const wg = new THREE.ShapeGeometry(tri);
  [-1.1, 1.1].forEach(x => { const w = new THREE.Mesh(wg, basic(0xFFE3A8)); w.rotation.y = Math.PI; w.position.set(x, 1.4, -2.72); g.add(w); });
  mk(new THREE.BoxGeometry(1.2, 1.9, .3), mat(RED), g, 0, .95, -2.9, false);
  mk(new THREE.BoxGeometry(2.2, .2, 1.2), CREAM, g, 0, .1, -3.7, false);
  mk(new THREE.SphereGeometry(.3, 8, 6), basic(0xFFE3A8), g, 2.4, .5, -3.2, false); // lamp
  g.userData.lamp = true;
  collide(P.house.dir, 3.5);
}
// Tape Forest
{
  const keyTree = Math.floor(rand() * 14);
  const trees = [], spots = [];
  for (let i = 0; i < 16; i++) {
    let d;
    for (let k = 0; k < 20; k++) {
      d = tangent('forest', rand() * 6.28, 2 + rand() * 10.5);
      if (spots.every(s => s.distanceTo(d) * R > 2.8)) break;
    }
    spots.push(d);
    const g = groupAt(d, rand() * 6);
    const h = 4 + rand() * 3.5;
    const cyl = new THREE.Mesh(new THREE.CylinderGeometry(.85, .85, h, 12, 1, true), new THREE.MeshToonMaterial({ color: 0x2a2438, gradientMap: grad, side: THREE.DoubleSide }));
    cyl.position.y = h / 2; g.add(cyl);
    mk(new THREE.TorusGeometry(.85, .12, 6, 14).rotateX(Math.PI / 2), CREAM, g, 0, h, 0, false);
    mk(new THREE.TorusGeometry(.85, .12, 6, 14).rotateX(Math.PI / 2), LILAC, g, 0, h * .55, 0, false);
    mk(new THREE.TorusGeometry(.7, .1, 6, 14, Math.PI * 1.4), CREAM, g, 0, h + .7, 0, false).rotation.set(0, 0, 0.3);
    if (i === keyTree) {
      for (let k = 0; k < 14; k++) mk(new THREE.BoxGeometry(.12, .5, .05), CREAM, g, Math.cos(k * 2.4) * 1.0, h * .45 + (k % 4) * .35, Math.sin(k * 2.4) * 1.0, false);
    }
    trees.push(g); collide(d, 1.0);
  }
  P.forest.keyDir = spots[keyTree];
  anim.push(t => trees.forEach((g, i) => { g.children[0].rotation.z = Math.sin(t * .9 + i) * .03; }));
}
// Laundry line
{
  const a = tangent('laundry', 0, 5), b = tangent('laundry', Math.PI, 5);
  [a, b].forEach(d => {
    const g = groupAt(d); mk(new THREE.CylinderGeometry(.25, .35, 5, 7), 0x5b4a62, g, 0, 2.5, 0);
    mk(new THREE.IcosahedronGeometry(1.7, 0), LILAC, g, 0, 5.6, 0); collide(d, .5);
  });
  const pa = a.clone().multiplyScalar(R + 5.2), pb = b.clone().multiplyScalar(R + 5.2), mid = a.clone().add(b).normalize().multiplyScalar(R + 4.2);
  const curve = new THREE.QuadraticBezierCurve3(pa, mid, pb);
  world.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 20, .08, 4), mat(CREAM)));
  const items = [];
  for (let i = 1; i <= 7; i++) {
    const p = curve.getPoint(i / 8); const g = new THREE.Group(); g.position.copy(p);
    g.quaternion.setFromUnitVectors(Y, p.clone().normalize()); world.add(g);
    const it = mk(new THREE.BoxGeometry(.8 + (i % 3) * .2, .9 + (i % 2) * .5, .06), [CREAM, LILAC, INK, 0x8a8795][i % 4], null, 0, -.5, 0, true);
    it.rotation.y = P.laundry.lon * 0 + .3; g.add(it); items.push(it);
  }
  anim.push(t => items.forEach((it, i) => it.rotation.z = Math.sin(t * 1.3 + i) * .12));
}
// Ring Station
{
  const g = group('station', 0.4);
  mk(new THREE.CylinderGeometry(3.4, 3.6, .5, 20), CREAM, g, 0, .25, 0);
  mk(new THREE.CylinderGeometry(3.5, 3.5, .15, 20), LILAC, g, 0, .52, 0, false);
  const loader = new THREE.TextureLoader();
  ['found', 'lost', 'almost', 'not_yet'].forEach((w, i) => {
    const a = i * Math.PI / 2 + .8, x = Math.cos(a) * 2.1, zz = Math.sin(a) * 2.1;
    const tray = mk(new THREE.BoxGeometry(1.4, .35, 1.0), 0xC9A96B, g, x, .85, zz); tray.rotation.y = -a + Math.PI / 2;
    const lab = new THREE.Mesh(new THREE.PlaneGeometry(1.3, .95), basic(0xffffff, { map: loader.load('img/hw/' + w + '.svg'), transparent: true }));
    lab.position.set(0, .2, .55); lab.rotation.x = -.5; tray.add(lab);
    const lbg = new THREE.Mesh(new THREE.PlaneGeometry(1.3, .95), basic(CREAM)); lbg.position.set(0, .195, .552); lbg.rotation.x = -.5; lbg.position.z = .548; tray.add(lbg);
  });
  const pole = mk(new THREE.CylinderGeometry(.1, .12, 3.5, 6), 0x5b4a62, g, -.2, 2.2, 0);
  const bell = new THREE.Group(); bell.position.set(0, 3.9, 0); g.add(bell);
  mk(new THREE.ConeGeometry(.5, .7, 12, 1, true), CREAM, bell, 0, -.3, 0, false).material = new THREE.MeshToonMaterial({ color: CREAM, gradientMap: grad, side: THREE.DoubleSide });
  bell.position.set(-.2, 3.9, 0);
  // the Sorter
  const sorter = new THREE.Group(); sorter.position.set(.3, .6, .2); g.add(sorter);
  const body = mk(new THREE.SphereGeometry(.45, 10, 8), CREAM, sorter, 0, .8, 0); body.scale.set(.8, 1.3, .8);
  mk(new THREE.SphereGeometry(.25, 8, 6), CREAM, sorter, 0, 1.55, 0);
  mk(new THREE.ConeGeometry(.1, .35, 4), INK, sorter, 0, 1.55, -.3, false).rotation.x = -Math.PI / 2;
  [-.1, .1].forEach(x => mk(new THREE.CylinderGeometry(.03, .03, .45), INK, sorter, x, .3, 0, false));
  anim.push((t) => { bell.rotation.z = Math.sin(t * 1.4) * .04; sorter.rotation.y = Math.sin(t * .4) * .5; });
  P.station.sorter = sorter;
  collide(P.station.dir, 3.4);
  world.userData.stationBell = bell;
}
// Slack Sea
let seaMesh, seaBase;
{
  const th = 14 / R;
  const geo = new THREE.SphereGeometry(R + .08, 48, 22, 0, Math.PI * 2, 0, th);
  seaMesh = new THREE.Mesh(geo, new THREE.MeshToonMaterial({ color: LILAC, gradientMap: grad, side: THREE.DoubleSide }));
  const g = group('sea'); g.add(seaMesh); seaMesh.position.y = -R;
  seaBase = Float32Array.from(geo.attributes.position.array);
  const things = [];
  // slipper, paper fish, cloud scrap
  const sl = mk(new THREE.CapsuleGeometry(.35, 1, 3, 6), 0xd98a95, g, 4, .35, 2); sl.rotation.z = Math.PI / 2; things.push(sl);
  const fish = mk(new THREE.ConeGeometry(.5, 1.2, 4), CREAM, g, -4, .4, 3); fish.rotation.z = Math.PI / 2; things.push(fish);
  const cl = mk(new THREE.IcosahedronGeometry(.9, 0), CREAM, g, 0, .6, -5, true); things.push(cl);
  anim.push((t) => {
    if (!P.sea.near2) return;
    const a = geo.attributes.position, n = new THREE.Vector3();
    for (let i = 0; i < a.count; i++) {
      const x = seaBase[i * 3], y = seaBase[i * 3 + 1], z = seaBase[i * 3 + 2];
      n.set(x, y, z).normalize(); const w = Math.sin(t * 1.1 + x * .45 + z * .38) * .12 + .06;
      a.setXYZ(i, x + n.x * w, y + n.y * w, z + n.z * w);
    }
    a.needsUpdate = true; things.forEach((m, i) => { m.position.y = .35 + Math.sin(t * 1.2 + i * 2) * .12; });
  });
}
// Bell Post
let bellPost;
{
  const g = group('bell'); mk(new THREE.CylinderGeometry(.18, .24, 3.4, 7), 0x5b4a62, g, 0, 1.7, 0);
  mk(new THREE.BoxGeometry(1.4, .15, .15), 0x5b4a62, g, .5, 3.3, 0, false);
  bellPost = new THREE.Group(); bellPost.position.set(.95, 3.2, 0); g.add(bellPost);
  const b = mk(new THREE.ConeGeometry(.45, .7, 12, 1, true), CREAM, bellPost, 0, -.35, 0, false); b.material = new THREE.MeshToonMaterial({ color: CREAM, gradientMap: grad, side: THREE.DoubleSide });
  collide(P.bell.dir, .45);
}
// The Dent
{
  const g = group('dent');
  mk(new THREE.CircleGeometry(3.2, 28).rotateX(-Math.PI / 2), basic(0x4a4268), g, 0, .05, 0, false);
  mk(new THREE.CircleGeometry(1.6, 20).rotateX(-Math.PI / 2), basic(0x342d4b), g, 0, .07, 0, false);
  mk(new THREE.TorusGeometry(3.3, .22, 6, 32).rotateX(Math.PI / 2), 0xd9d0ea, g, 0, .1, 0, false);
}
// The Ladder
{
  const g = group('ladder', .8);
  mk(new THREE.BoxGeometry(.14, 4.4, .14), CREAM, g, -.45, 2.2, 0, false); mk(new THREE.BoxGeometry(.14, 4.4, .14), CREAM, g, .45, 2.2, 0, false);
  for (let i = 0; i < 9; i++) mk(new THREE.BoxGeometry(.9, .1, .1), CREAM, g, 0, .5 + i * .45, 0, false);
  collide(P.ladder.dir, .7);
}
// Lilac Shed
{
  const g = group('shed', 2.4);
  mk(new THREE.BoxGeometry(4, 3, 3), LILAC, g, 0, 1.5, 0);
  const roof = mk(new THREE.CylinderGeometry(1.9, 1.9, 4.3, 3).rotateZ(Math.PI / 2), INK, g, 0, 3.4, 0, false); roof.rotation.x = 0; roof.scale.set(1, .75, 1.1);
  const door = mk(new THREE.BoxGeometry(1.2, 2.2, .1), INK, g, .6, 1.1, -1.6, false); door.rotation.y = .6; door.position.x = 1.1;
  for (let i = 0; i < 6; i++) { const t = mk(new THREE.BoxGeometry(.25, .4, .04), LILAC, g, -1.8 + i * .7, 2.9 - (i % 2) * .3, -1.55, false); }
  for (let i = 0; i < 5; i++) mk(new THREE.BoxGeometry(.8 + i % 2 * .4, .7, .8), [CREAM, LILAC, 0x8a8795][i % 3], g, -2.8 - (i % 2) * .4, .35 + Math.floor(i / 2) * .7, -1 + i * .55);
  collide(P.shed.dir, 2.6);
}
// One Puddle
let ripple;
{
  const g = group('puddle');
  mk(new THREE.CircleGeometry(2.4, 24).rotateX(-Math.PI / 2), basic(0x6f66a0), g, 0, .06, 0, false);
  ripple = mk(new THREE.TorusGeometry(1, .04, 4, 28).rotateX(Math.PI / 2), basic(CREAM), g, 0, .1, 0, false);
  anim.push(t => { const s = (t * .4 % 1); ripple.scale.setScalar(.3 + s * 1.9); ripple.material.opacity = 1 - s; ripple.material.transparent = true; });
}
// Night Side: stars close by
{
  const n = 120, a = new Float32Array(n * 3), base = [];
  for (let i = 0; i < n; i++) {
    const d = offsetDir(P.night.dir, rand() * 6.28, rand() * 17); const h = 1 + rand() * 9;
    const v = d.clone().multiplyScalar(R + h); a.set([v.x, v.y, v.z], i * 3);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(a, 3));
  const pts = new THREE.Points(g, PM({ color: CREAM, size: 7, sizeAttenuation: false, transparent: true, opacity: .95 })); world.add(pts);
  anim.push(t => { pts.material.size = 6 + Math.sin(t * 3) * 1.5; });
}
// Moon
const moon = new THREE.Group(); world.add(moon);
{
  const m = new THREE.Mesh(new THREE.IcosahedronGeometry(3.6, 2), mat(0xe6dfd0)); moon.add(m);
  for (let i = 0; i < 7; i++) { const c = new THREE.Mesh(new THREE.CircleGeometry(.5 + rand() * .5, 10), mat(0xbab2a0)); const d = new THREE.Vector3(rand() - .5, rand() - .5, rand() - .5).normalize(); c.position.copy(d).multiplyScalar(3.62); c.lookAt(d.multiplyScalar(10)); moon.add(c); }
  const lab = new THREE.Points(new THREE.BufferGeometry().setFromPoints(Array.from({ length: 12 }, () => new THREE.Vector3(rand() - .5, rand() - .5, rand() - .5).normalize().multiplyScalar(3.9))), PM({ color: 0xFFE9B0, size: 6, sizeAttenuation: false }));
  moon.add(lab);
}
const moonAxis = new THREE.Vector3(.2, .3, 1).normalize(), moonStart = new THREE.Vector3(-.5, .1, .85).normalize();
const moonDir = new THREE.Vector3();
function updateMoon(t) {
  const a = t * (Math.PI * 2 / 150);
  const v = moonStart.clone().applyAxisAngle(moonAxis, a); moon.position.copy(v).multiplyScalar(R + 22); moon.rotation.y = t * .1;
  moonDir.copy(v); P.moon.dir = moonDir;
}

/* ---------- cat ---------- */
const player = new THREE.Group(); world.add(player);
const catInner = new THREE.Group(); player.add(catInner);
const cat = new THREE.Group(); catInner.add(cat);
const catEyes = [];
let tailBits = [], tailBase = [], reelG, legL, legR, glowSpr;
{
  // v3 master (Blender lib.py cat()): s scales Blender units, ground at z=-1.55
  const s = .62, by = 1.55 * s;
  const body = mk(new THREE.SphereGeometry(1, 24, 18), INK, cat, 0, by, 0, false); body.scale.set(1.05 * s, 1.2 * s, .95 * s); ol(body, 1.06, catOut);
  // ears: triangles whose wide base sits on the head's top edge, mirrored, same size
  [[[-.98, .5], [-.82, 1.72], [-.15, 1.08]], [[.98, .5], [.82, 1.72], [.15, 1.08]]].forEach(pts => {
    const sh = new THREE.Shape(); pts.forEach((p, i) => i ? sh.lineTo(p[0] * s, p[1] * s) : sh.moveTo(p[0] * s, p[1] * s)); sh.closePath();
    const geo = new THREE.ExtrudeGeometry(sh, { depth: .46 * s, bevelEnabled: true, bevelSize: .03, bevelThickness: .03, bevelSegments: 1 });
    geo.translate(0, 0, -.23 * s);
    const cx = pts.reduce((a, p) => a + p[0], 0) / 3 * s, cy = pts.reduce((a, p) => a + p[1], 0) / 3 * s;
    geo.translate(-cx, -cy, 0);
    const e = mk(geo, INK, cat, cx, by + cy, 0, false); ol(e, 1.1, catOut);
  });
  [[-.27, .30], [.43, .27]].forEach(([x, z]) => { const e = mk(new THREE.SphereGeometry(.095 * s * 1.3, 12, 8), basic(CREAM), cat, x * s, by + z * s, -.9 * s, false); e.scale.set(1, 1.1, .4); catEyes.push(e); });
  const mkLeg = (x0, x1) => { const g = new THREE.Group(); g.position.set(x0 * s, .55 * s, 0); cat.add(g); const dx = (x1 - x0) * s; ol(mk(new THREE.CylinderGeometry(.095 * s, .095 * s, .55 * s, 8), INK, g, dx / 2, -.275 * s, 0, false), 1.4, catOut); mk(new THREE.SphereGeometry(.095 * s, 8, 6), INK, g, dx, -.55 * s, 0, false); return g; };
  legL = mkLeg(-.40, -.44); legR = mkLeg(.32, .36);
  // tail: the Blender bezier, sampled
  const tp = [[[.7, -.65], [.5, -.65], [1.68, -.65]], [[1.48, .25], [1.88, -.05], [1.18, .5]], [[1.68, .95], [1.28, .9], [1.9, 1.0]]];
  const bz = (p0, p1, p2, p3, t) => { const u = 1 - t; return [u * u * u * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t * t * t * p3[0], u * u * u * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t * t * t * p3[1]]; };
  const NT = 22; tailBase = [];
  for (let k = 0; k < NT; k++) {
    const f = k / (NT - 1) * 2, seg = Math.min(1, Math.floor(f)), t = f - seg;
    const A = tp[seg], B = tp[seg + 1];
    const p = bz(A[0], A[2], B[1], B[0], t); tailBase.push(p);
    const bit = mk(new THREE.SphereGeometry(.1 * s, 6, 5), INK, cat, 0, 0, 0, false);
    if (k % 4 === 2) { const d = new THREE.Mesh(new THREE.SphereGeometry(.03, 5, 4), basic(CREAM)); d.position.set(0, 0, -.06); bit.add(d); }
    tailBits.push(bit);
  }
  tailBase.s = s;
  reelG = new THREE.Group(); cat.add(reelG);
  mk(new THREE.CylinderGeometry(.26, .26, .12, 14).rotateX(Math.PI / 2), INK, reelG, 0, 0, 0, false);
  mk(new THREE.TorusGeometry(.28, .05, 6, 16), CREAM, reelG, 0, 0, 0, false);
  mk(new THREE.CylinderGeometry(.11, .11, .16, 10).rotateX(Math.PI / 2), RED, reelG, 0, 0, 0, false);
  const glowTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,90,90,.9)'); g.addColorStop(.4, 'rgba(255,70,90,.25)'); g.addColorStop(1, 'rgba(255,70,90,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, depthWrite: false, blending: THREE.AdditiveBlending })); glow.scale.setScalar(1.1); glowSpr = glow; reelG.add(glow);
  const pl = new THREE.PointLight(0xFF6a5a, 7, 14, 2); reelG.add(pl);
}
// dust bunnies
const bunnies = [];
for (let i = 0; i < 7; i++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(.32, 1), mat(LILAC, {})); world.add(b); bunnies.push(b); }
const trail = []; // unit vectors, most recent first
// rain
const rainN = 260, rainPos = new Float32Array(rainN * 3);
for (let i = 0; i < rainN; i++) rainPos.set([(rand() - .5) * 26, rand() * 12, (rand() - .5) * 26], i * 3);
const rain = new THREE.Points((() => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(rainPos, 3)); return g; })(), PM({ color: 0xa7a3b8, size: 3, sizeAttenuation: false, transparent: true, opacity: 0 }));
rain.frustumCulled = false; player.add(rain);

/* ---------- player state ---------- */
const pq = new THREE.Quaternion();
const ppos = new THREE.Vector3();
function setPlayer(dir, faceDir) {
  const u = dir.clone().normalize();
  const f = faceDir.clone().sub(u.clone().multiplyScalar(faceDir.dot(u))).normalize();
  const right = new THREE.Vector3().crossVectors(f, u);
  pq.setFromRotationMatrix(new THREE.Matrix4().makeBasis(right, u, f.clone().negate()));
  ppos.copy(u).multiplyScalar(R);
}
setPlayer(offsetDir(P.house.dir, 1.0, 8), P.lighthouse.dir);
const cq = pq.clone();
const input = { x: 0, y: 0, run: false };
let speedNow = 0, walkT = 0;
let idleT = 0, sitK = 0, sleepK = 0, blinkT = 3, hopT = 0, windT = 0, noon = 0, locked = false, climbT = -1, extraY = 0, bellRings = 0, fallT = 22 + rand() * 15;

/* ---------- products ---------- */
const stickers = {};
function makeSticker(obj) {
  const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d');
  const draw = (img) => {
    x.clearRect(0, 0, 256, 256);
    x.fillStyle = '#0E0B14'; x.beginPath(); x.arc(128, 128, 120, 0, 7); x.fill();
    x.strokeStyle = '#F2EDE4'; x.lineWidth = 7; x.stroke();
    x.strokeStyle = '#B7AEE0'; x.lineWidth = 3; x.beginPath(); x.arc(128, 128, 109, 0, 7); x.stroke();
    if (img) { const r = img.naturalWidth && img.naturalHeight ? img.naturalWidth / img.naturalHeight : 1; let w = 158, h = 158; if (r > 1) h = w / r; else w = h * r; x.drawImage(img, 128 - w / 2, 128 - h / 2, w, h); }
  };
  draw(null);
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const img = new Image(); img.onload = () => { draw(img); tex.needsUpdate = true; loadDone(); }; img.onerror = loadDone; img.src = '../art/objects/' + obj + '.svg';
  return tex;
}
let loadedN = 0, loadTotal = 0;
function loadDone() { loadedN++; const b = document.querySelector('#loadbar i'); if (b) b.style.width = Math.min(100, loadedN / loadTotal * 100) + '%'; if (loadedN >= loadTotal) { $('b-start').disabled = false; $('loadbar').classList.add('hide'); } }
const objs = [...new Set(PRODUCTS.map(p => p.obj))]; loadTotal = objs.length;
objs.forEach(o => stickers[o] = makeSticker(o));

/* ---------- things: on the ground, owned, put down ---------- */
const PBY = Object.fromEntries(PRODUCTS.map(p => [p.id, p]));
const r3 = v => [+v.x.toFixed(3), +v.y.toFixed(3), +v.z.toFixed(3)];
const fromArr = a => new THREE.Vector3(a[0], a[1], a[2]).normalize();
const ground = [], placedObjs = [];
function makeStandee(p, scale, ray) {
  const g = new THREE.Group();
  mk(new THREE.CylinderGeometry(.8, .8, .08, 16), basic(0xB7AEE0, { transparent: true, opacity: .7 }), g, 0, .08, 0, false);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: stickers[p.obj], depthWrite: true })); sp.scale.setScalar(scale); sp.position.y = scale * 1.05; g.add(sp);
  if (ray) { const r = new THREE.Mesh(new THREE.CylinderGeometry(.04, .04, 2, 4), basic(CREAM, { transparent: true, opacity: .5 })); r.position.y = 1.1; g.add(r); }
  return { g, sp };
}
function addGround(id, d) {
  const p = PBY[id]; if (!p) return null;
  const s = makeStandee(p, 2.1, true); placeOn(s.g, d, rand() * 6, heightAt(d)); world.add(s.g);
  const o = { id, p, g: s.g, sp: s.sp, d: d.clone(), ph: rand() * 6 }; ground.push(o); return o;
}
function addPlaced(id, d) {
  const p = PBY[id]; if (!p) return null;
  const s = makeStandee(p, 1.7, false); placeOn(s.g, d, rand() * 6, heightAt(d)); world.add(s.g);
  const o = { id, p, g: s.g, sp: s.sp, d: d.clone() }; placedObjs.push(o); return o;
}
function saveGround() { save.ground = ground.map(o => ({ id: o.id, d: r3(o.d) })); persist(); }
function spawnSpotFor(p) {
  const pl = P[p.at], rr = Math.random; let d, tries = 0;
  do { d = offsetDir(pl.dir, rr() * 6.28, pl.r * .45 + rr() * (pl.r * .8 + 3)); tries++; }
  while (tries < 80 && (colliders.some(c => c.p.distanceTo(d.clone().multiplyScalar(R)) < c.r + 1.4) || ground.some(o => o.d.distanceTo(d) * R < 4.5) || (p.at !== 'sea' && d.dot(P.sea.dir) > Math.cos(12.5 / R)) || d.dot(P.dent.dir) > Math.cos(3.8 / R) || (d.dot(P.sock.dir) > Math.cos(7.8 / R) && p.at !== 'sock')));
  return d;
}
function doorDir() { return P.house.g.localToWorld(new THREE.Vector3(0, 0, -4.6)).normalize(); }
function unownedIds() { const on = new Set([...save.found, ...ground.map(o => o.id)]); return PRODUCTS.filter(p => !on.has(p.id)).map(p => p.id); }
function pickRandom(a) { return a[Math.floor(Math.random() * a.length)]; }
let pendingDoorToast = false;
function checkDay() {
  const today = dayKey(); if (save.day === today) return;
  save.day = today;
  let n = 0;
  for (let i = 0; i < 2; i++) {
    const left = unownedIds(); if (!left.length || ground.length >= 16) break;
    const d = offsetDir(doorDir(), Math.random() * 6.28, 1.8 + Math.random() * 2.2); addGround(pickRandom(left), d); n++;
  }
  saveGround(); if (n) pendingDoorToast = true;
}
// initial state
if (Array.isArray(save.ground)) save.ground.forEach(g => { if (PBY[g.id] && !save.found.includes(g.id)) addGround(g.id, fromArr(g.d)); });
else { const ids = PRODUCTS.map(p => p.id).filter(i => !save.found.includes(i)).sort(() => Math.random() - .5).slice(0, 10); ids.forEach(i => addGround(i, spawnSpotFor(PBY[i]))); saveGround(); }
save.placed.forEach(o => { if (PBY[o.id]) addPlaced(o.id, fromArr(o.d)); });
checkDay();
const items = ground; // (older name)

/* ---------- audio ---------- */
let ac;
function tone(f, t0, dur, type = 'sine', vol = .12) {
  if (!ac || save.mute) return; const o = ac.createOscillator(), g = ac.createGain();
  o.type = type; o.frequency.value = f; g.gain.setValueAtTime(0, ac.currentTime + t0); g.gain.linearRampToValueAtTime(vol, ac.currentTime + t0 + .02); g.gain.exponentialRampToValueAtTime(.0001, ac.currentTime + t0 + dur);
  o.connect(g).connect(ac.destination); o.start(ac.currentTime + t0); o.stop(ac.currentTime + t0 + dur + .05);
}
const sfx = {
  pick() { tone(660, 0, .25, 'triangle'); tone(990, .09, .35, 'triangle'); tone(1320, .18, .5, 'sine', .07); },
  place() { tone(392, 0, .5, 'sine', .08); tone(523, .12, .7, 'sine', .06); },
  bell() { tone(660, 0, 1.1, 'sine', .14); tone(520, .55, 1.3, 'sine', .1); },
  wind() { for (let i = 0; i < 7; i++) tone(300 + i * 70, i * .09, .12, 'square', .04); },
  secret() { [392, 494, 587, 784].forEach((f, i) => tone(f, i * .1, .6, 'sine', .09)); },
  all() { [523, 659, 784, 1047, 1319].forEach((f, i) => tone(f, i * .12, .8, 'triangle', .1)); },
};
function unlockAudio() { if (!ac) { try { ac = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { } } if (ac && ac.state === 'suspended') ac.resume(); }

/* ---------- ui ---------- */
let toastTimer, lastLabel = 'aWind';
function toast(html, ms = 3200) { const t = $('toast'); t.innerHTML = html; t.classList.add('on'); clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove('on'), ms); }
const L = () => save.lang;
const pName = p => p[L()][0];
function updateCounts() { const h = clockH(), hh = Math.floor(h), mi = Math.floor((h - hh) * 60); $('counts').innerHTML = `<b>${String(hh).padStart(2, '0')}:${String(mi).padStart(2, '0')}</b> ${T.phases[phaseOf(h)]} &middot; ${T.shelf.replace("#", save.found.length)}`; $('b-pocket').textContent = T.pocket; $('b-paint').textContent = T.paint; }
function applyLang() {
  T = UI[L()]; document.documentElement.lang = L();
  $('h-tag').textContent = T.tag; $('h-line').textContent = T.heroLine; $('b-start').textContent = T.start; $('b-about').textContent = T.aboutBtn;
  $('b-lang').textContent = L() === 'en' ? '한국어' : 'English'; $('b-lang2').textContent = L() === 'en' ? '한' : 'EN';
  $('h-ctl').textContent = T.controls; $('keys').textContent = T.controls;
  $('b-map').textContent = T.map; $('b-act').textContent = T[lastLabel] || T.aWind;
  $('p-title').textContent = T.pocket; $('m-title').textContent = T.map;
  document.querySelectorAll('[data-close]').forEach(b => b.textContent = T.close);
  $('a-body').innerHTML = '<h2>' + T.aboutTitle + '</h2>' + T.about.map(s => `<h3>${s[0]}</h3><p>${s[1]}</p>`).join('');
  $('a-credit').textContent = T.credits;
  updateCounts(); buildGrid();
}
function buildGrid() {
  const pb = $('pbody'); if (!pb) return;
  pb.innerHTML = `<h3>${T.pThings}</h3><div id="grid"></div><h3>${T.pSmall}</h3><div class="chips" id="psmall"></div><h3>${T.pBook}</h3><div class="chips" id="pbook"></div>`;
  const g = $('grid');
  PRODUCTS.forEach(p => {
    const f = save.found.includes(p.id), out = save.placed.some(o => o.id === p.id), b = document.createElement('button'); b.className = f ? (out ? 'f out' : 'f') : 'un';
    b.innerHTML = `<img src="../art/objects/${p.obj}.svg" alt="">`; b.title = f ? pName(p) : T.unknown;
    if (f) b.onclick = () => showCard(p); g.appendChild(b);
  });
  const sm = Object.keys(save.small).filter(k => save.small[k] > 0);
  $('psmall').innerHTML = sm.length ? sm.map(k => `<span class="f">${SMALLINFO[k][L()]} &times;${save.small[k]}</span>`).join('') : `<span>${T.none}</span>`;
  const bk = [...FISH, ...CRITTERS].filter(x => save.book[x.id]);
  $('pbook').innerHTML = bk.length ? bk.map(x => `<span class="f" title="${x[L()][1]}">${x[L()][0]} &times;${save.book[x.id]}</span>`).join('') : `<span>${T.none}</span>`;
}
function showCard(p) {
  const f = L(), out = save.placed.some(o => o.id === p.id);
  $('card').innerHTML = `<img class="poster" src="img/p/${p.img}_${f}.jpg" alt="" onerror="if(!this.dataset.e){this.dataset.e=1;this.src='img/p/${p.img}_en.jpg'}else{this.onerror=null;this.style.padding='30px';this.style.background='#0E0B14';this.src='../art/objects/${p.obj}.svg'}">` +
    `<div class="t"><div class="k">${KIND[p.k][f]}</div><h3>${p[f][0]}</h3><p>${p[f][1]}</p><div class="row">${out ? `<button id="c-take">${T.takeBack}</button>` : `<button class="red" id="c-put">${T.putDown}</button>`}</div></div>`;
  if (out) $('c-take').onclick = () => { takeBack(p.id); showCard(p); toast(`<small>${T.pickedUp}</small>`, 1400); };
  else $('c-put').onclick = () => putDown(p.id);
  openL('cardL');
}
const layers = ['pocket', 'cardL', 'mapL', 'aboutL'];
function openL(id) { layers.forEach(l => $(l).classList.add('hide')); $(id).classList.remove('hide'); paused = true; if (id === 'mapL') drawMap(); }
function closeL() { layers.forEach(l => $(l).classList.add('hide')); paused = false; }
document.querySelectorAll('[data-close]').forEach(b => b.onclick = () => { closeL(); if (mode === 'hero') { /* back to hero */ } });
['pocket', 'cardL', 'mapL', 'aboutL'].forEach(id => $(id).addEventListener('pointerdown', e => { if (e.target === $(id)) closeL(); }));
$('b-pocket').onclick = () => { buildGrid(); openL('pocket'); };
$('b-map').onclick = () => openL('mapL');
$('b-act').onclick = () => act();
$('b-about').onclick = () => openL('aboutL');
$('b-lang').onclick = $('b-lang2').onclick = () => { save.lang = L() === 'en' ? 'ko' : 'en'; persist(); applyLang(); };
$('b-snd').onclick = () => { save.mute = !save.mute; persist(); $('b-snd').style.opacity = save.mute ? .4 : 1; unlockAudio(); };
$('b-home').onclick = () => { setMode('hero'); };
function drawMap() {
  const c = $('mapc'), x = c.getContext('2d'), W = c.width, H = c.height;
  x.fillStyle = '#171226'; x.fillRect(0, 0, W, H);
  const sx = lon => ((((lon + 180) % 360) + 360) % 360) / 360 * W, sy = lat => (90 - lat) / 180 * H;
  { const sl = (clockH() - 12) * 15; for (let i = 0; i < 90; i++) { const lon = i / 90 * 360 - 180; let dl = Math.abs(((lon - sl + 540) % 360) - 180); const a = Math.max(0, Math.min(.62, (dl - 60) / 60 * .62)); x.fillStyle = `rgba(0,0,0,${a})`; x.fillRect(i * W / 90, 0, W / 90 + 1, H); } }
  x.strokeStyle = '#3a3050'; x.lineWidth = 1; for (let i = 1; i < 12; i++) { x.beginPath(); x.moveTo(i * W / 12, 0); x.lineTo(i * W / 12, H); x.stroke(); } for (let i = 1; i < 6; i++) { x.beginPath(); x.moveTo(0, i * H / 6); x.lineTo(W, i * H / 6); x.stroke(); }
  x.font = '13px Miraero, monospace'; x.textBaseline = 'middle';
  PLACES.forEach(p => {
    if (p.moving) return; const v = save.visited.includes(p.id), px = sx(p.lon), py = sy(p.lat);
    x.beginPath(); x.arc(px, py, v ? 6 : 5, 0, 7); if (v) { x.fillStyle = '#F2EDE4'; x.fill(); } else { x.strokeStyle = '#B7AEE0'; x.lineWidth = 2; x.stroke(); }
    x.fillStyle = v ? '#F2EDE4' : '#B7AEE0'; x.fillText(p[L()][0], Math.min(px + 9, W - 130), py);
  });
  // sun
  const sunLon = (clockH() - 12) * 15; x.fillStyle = '#FF3B4E'; x.beginPath(); x.arc(sx(sunLon), sy(20), 5, 0, 7); x.fill();
  // player
  const pd = ppos.clone().normalize(); const lat = Math.asin(pd.y) * 180 / Math.PI, lon = Math.atan2(pd.z, pd.x) * 180 / Math.PI;
  x.fillStyle = '#FF3B4E'; x.strokeStyle = '#F2EDE4'; x.lineWidth = 2; x.beginPath(); x.arc(sx(lon), sy(lat), 7, 0, 7); x.fill(); x.stroke();
  x.fillStyle = '#B7AEE0'; x.fillText(L() === 'en' ? 'you' : '나', sx(lon) + 10, sy(lat) - 12);
}
$('top').addEventListener('click', () => unlockAudio());

/* ---------- input ---------- */
const keys = {};
window.addEventListener('keydown', e => {
  if (e.code === 'KeyC' && mode === 'play') setPaint(!paintOn);
  if (e.repeat && ['Space'].includes(e.code)) return;
  keys[e.code] = true; unlockAudio();
  if (e.code === 'KeyM') { $('mapL').classList.contains('hide') ? openL('mapL') : closeL(); }
  if (e.code === 'KeyP') { $('pocket').classList.contains('hide') ? (buildGrid(), openL('pocket')) : closeL(); }
  if (e.code === 'Space' || e.code === 'KeyE') act();
  if (e.code === 'Escape') closeL();
  if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space'].includes(e.code) && mode !== 'hero') e.preventDefault();
});
window.addEventListener('keyup', e => keys[e.code] = false);
window.addEventListener('blur', () => { for (const k in keys) keys[k] = false; });
const stick = $('stick'), knob = stick.querySelector('i'); let stickId = null;
function stickMove(e) {
  const r = stick.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
  let dx = (e.clientX - cx) / (r.width / 2), dy = (e.clientY - cy) / (r.height / 2); const l = Math.hypot(dx, dy); if (l > 1) { dx /= l; dy /= l; }
  input.x = dx; input.y = dy; knob.style.transform = `translate(${dx * 38}px,${dy * 38}px)`;
}
stick.addEventListener('pointerdown', e => { stickId = e.pointerId; stick.setPointerCapture(e.pointerId); stickMove(e); unlockAudio(); });
stick.addEventListener('pointermove', e => { if (e.pointerId === stickId) stickMove(e); });
const stickEnd = e => { if (e.pointerId === stickId) { stickId = null; input.x = input.y = 0; knob.style.transform = ''; } };
stick.addEventListener('pointerup', stickEnd); stick.addEventListener('pointercancel', stickEnd);

/* ---------- mode / camera ---------- */
let mode = 'hero', paused = false, flyT = 0, heroA = 0;
const camPos = new THREE.Vector3(), camQ = new THREE.Quaternion();
function setMode(m) {
  mode = m;
  $('hero').classList.toggle('hide', m !== 'hero'); $('hud').classList.toggle('hide', m === 'hero');
  if (m === 'fly') { flyT = 0; }
  closeL();
}
$('b-start').onclick = () => { unlockAudio(); setMode('fly'); setTimeout(() => toast(T.controls, 4500), 1800); };
const camOff = { x: 0, y: 7, z: 10.5, pitch: -0.45, flip: false };
function followCam(outPos, outQ, q) {
  outPos.set(camOff.x, R + camOff.y, camOff.z).applyQuaternion(q);
  outQ.copy(q).multiply(new THREE.Quaternion().setFromAxisAngle(X, camOff.pitch)); if (camOff.flip) outQ.multiply(new THREE.Quaternion().setFromAxisAngle(Y, Math.PI));
}
function heroCam(outPos, outQ, t) {
  const a = -.9 + t * .06, d = 70;
  outPos.set(Math.cos(a) * d, 22, Math.sin(a) * d);
  const m = new THREE.Matrix4().lookAt(outPos, new THREE.Vector3(0, 21, 0), Y); outQ.setFromRotationMatrix(m);
}


/* ---------- life: idle poses, hidden spots, small things falling ---------- */
const zs = [0, 1, 2].map(i => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); x.fillStyle = '#F2EDE4'; x.font = '44px Miraero, monospace'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('z', 32, 34); const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false })); sp.scale.setScalar(.6 - i * .1); sp.visible = false; cat.add(sp); return sp; });
const ang = (a, b) => Math.acos(Math.min(1, a.dot(b))) * R;
const SECRETS = [
  { id: 'key', dwell: 1.5, r: 2.8, at: () => P.forest.keyDir,
    en: ['The key that fit', 'One of these keys fits the cat house door. The cat tried it once, then hung it back up.'], ko: ['맞는 열쇠', '이 열쇠들 중 하나가 고양이 집 문에 맞는다. 고양이는 한 번 꽂아 보고 도로 걸어 두었다.'] },
  { id: 'sock', dwell: 3, r: 2.2, at: () => P.sock.dir,
    en: ['Sock Hill, a Tuesday', 'There is nothing to see from up here. The cat looks anyway.'], ko: ['양말 언덕, 화요일', '여기서는 볼 게 없다. 고양이는 그래도 본다.'] },
  { id: 'ladder', manual: true,
    en: ['The ladder stops', 'Three meters up there is nothing else. The cat sits for a while and comes back down.'], ko: ['사다리는 여기까지', '3미터 위에는 아무것도 없다. 고양이는 잠깐 앉아 있다가 내려온다.'] },
  { id: 'night', dwell: 7, r: 5, at: () => P.night.dir,
    en: ['Once a year', 'The cat comes here alone. It looks up for a long time and goes home looking the same.'], ko: ['일 년에 한 번', '고양이는 여기 혼자 온다. 한참 올려다보다가 똑같은 얼굴로 집에 간다.'] },
  { id: 'dent', dwell: 3, r: 2.4, at: () => P.dent.dir, fall: true,
    en: ['The Dent', 'Filled in a few times and it keeps coming back. Something is on its way down.'], ko: ['움푹', '몇 번 메웠는데 자꾸 다시 생긴다. 뭔가 떨어질 것 같다.'] },
  { id: 'bell', manual: true,
    en: ['The echo', 'Each time it comes back a little lower. The fourth one is below what you can hear.'], ko: ['메아리', '울릴 때마다 조금씩 낮아진다. 네 번째는 들리는 소리보다 낮다.'] },
  { id: 'puddle', dwell: 3, r: 2.6, at: () => P.puddle.dir,
    en: ['The One Puddle', 'The cat drinks from it. It has never gone down.'], ko: ['하나뿐인 웅덩이', '고양이가 여기서 물을 마신다. 줄어든 적은 없다.'] },
  { id: 'house', dwell: 3.5, r: 5.6, at: () => P.house.dir,
    en: ['The doorstep', 'One thing gets left here every night. In the morning the cat acts like it has never seen it.'], ko: ['문 앞', '매일 밤 뭔가 하나가 놓인다. 아침이면 고양이는 처음 보는 척한다.'] },
  { id: 'light', manual: true,
    en: ['Noon on request', 'The reel turns for a moment and the whole planet gets afternoon.'], ko: ['부탁하면 한낮', '릴이 잠깐 돌고 행성 전체가 오후가 된다.'] },
  { id: 'rock', dwell: 5, r: 4.6, at: () => P.rock.dir,
    en: ['The loaf', 'The cat sleeps on the Warm Rock in the same shape every time, even when the rock is cold.'], ko: ['식빵', '고양이는 바위가 식어도 매번 같은 식빵 모양으로 잔다.'] },
];
SECRETS.forEach(s => s.t = 0);
function unlock(id) {
  const s = SECRETS.find(x => x.id === id); if (!s || save.secrets.includes(id)) return;
  save.secrets.push(id); persist(); updateCounts(); hopT = .001; sfx.secret();
  toast(`<small>${T.moment}</small>${s[L()][0]}<small>${s[L()][1]}</small>`, 7500);
  if (s.fall) setTimeout(() => spawnFall(ppos.clone().normalize()), 1800);
  if (id === 'night') for (let i = 0; i < 3; i++) setTimeout(() => burst(ppos.clone().normalize().multiplyScalar(R + 14 + i * 2)), 400 + i * 700);
}
const SMALL = [
  { id: 'button', en: ['A button', 'One button. It does not match the others.'], ko: ['단추', '단추 하나. 다른 것들과 안 맞는다.'], geo: () => new THREE.CylinderGeometry(.4, .4, .12, 12), col: CREAM },
  { id: 'spoon', en: ['A spoon', 'Just a spoon. The cat likes it.'], ko: ['숟가락', '그냥 숟가락이다. 고양이가 좋아한다.'], geo: () => new THREE.CapsuleGeometry(.12, .9, 3, 6), col: 0xd8d2c4 },
  { id: 'stamp', en: ['Half a stamp', 'The other half has never been found.'], ko: ['반쪽 우표', '나머지 반쪽은 아직 못 찾았다.'], geo: () => new THREE.BoxGeometry(.7, .06, .5), col: LILAC },
  { id: 'sock', en: ['One sock', 'The pair is somewhere else.'], ko: ['양말 한 짝', '짝은 다른 데 있다.'], geo: () => new THREE.CapsuleGeometry(.25, .8, 3, 6), col: 0x8a8795 },
  { id: 'key', en: ['A key', 'A great many keys here, and one lock.'], ko: ['열쇠', '열쇠는 아주 많은데 자물쇠는 하나뿐이다.'], geo: () => new THREE.BoxGeometry(.18, .06, .9), col: CREAM },
];
const smalls = [];
const dusk1 = new THREE.Color(0xFF9A6A);
function spawnFall(near) {
  if (smalls.length >= 3) return;
  const d = offsetDir(near, rand() * 6.28, 7 + rand() * 7), def = SMALL[Math.floor(rand() * SMALL.length)];
  const mesh = mk(def.geo(), def.col, null, 0, 0, 0, true); world.add(mesh);
  smalls.push({ mesh, d, def, y: 28, vy: 0, landed: false, q: new THREE.Quaternion().setFromAxisAngle(Y, rand() * 6) });
  toast(`<small>${T.falling}</small>`, 2400);
}
let climbHold = false;
/* ---------- cozy layer: neighbours, fishing, critters, garden ---------- */
function forwardDir(dist) { const a = dist / R; return new THREE.Vector3(0, Math.cos(a), -Math.sin(a)).applyQuaternion(pq).normalize(); }
const bubble = $('bubble'); let bubbleT = 0, bubbleGet = null;
function say(name, text, getPos) { bubble.innerHTML = `<small>${name}</small>${text}`; bubble.classList.add('on'); bubbleT = 5; bubbleGet = getPos; }
const NPC = {};
{
  const bun = new THREE.Group(); placeOn(bun, P.sock.dir, 0, 2.2); world.add(bun);
  const body = mk(new THREE.IcosahedronGeometry(.6, 1), LILAC, bun, 0, .6, 0);
  [-.2, .2].forEach(x => mk(new THREE.SphereGeometry(.07, 6, 5), basic(INK), body, x, .1, -.55, false));
  NPC.bunny = { id: 'bunny', pos: () => bun.localToWorld(new THREE.Vector3(0, .8, 0)) };
  NPC.sorter = { id: 'sorter', pos: () => P.station.sorter.localToWorld(new THREE.Vector3(0, 1.2, 0)) };
  NPC.lamp = { id: 'lamp', pos: () => P.house.g.localToWorld(new THREE.Vector3(2.4, .9, -3.2)) };
  anim.push(t => { body.position.y = .6 + Math.sin(t * 1.5) * .04; body.scale.y = 1 + Math.sin(t * 1.5) * .04; });
}
function nearNpc() { let best = null, bd = 5.2; for (const k in NPC) { const d = NPC[k].pos().distanceTo(ppos); if (d < bd) { bd = d; best = NPC[k]; } } return best; }
const lastLine = {};
function giveProduct(id, who) {
  if (!save.found.includes(id)) save.found.push(id); persist(); updateCounts(); sfx.pick(); hopT = .001;
  const pr = PBY[id]; setTimeout(() => toast(`<small>${T.hereFor}</small>${pr[L()][0]}<small>${pr[L()][1]}</small>`, 5200), 1800);
}
function talk(n) {
  const h = clockH(), ph = phaseOf(h), cat = rainOn ? 'rain' : (ph === 'night' || ph === 'dawn' ? 'night' : 'day'), RS = RES[n.id], name = RS[L()];
  const keys = Object.keys(save.small).filter(k => save.small[k] > 0); let text;
  if (keys.length) {
    const k = pickRandom(keys); save.small[k]--; save.friends[n.id] = (save.friends[n.id] || 0) + 1; text = pickRandom(RS.thanks[L()]);
    toast(`<small>${T.give}: ${SMALLINFO[k][L()]}</small>`, 2200); sfx.place();
    if (save.friends[n.id] % 3 === 0) { const left = unownedIds(); if (left.length) giveProduct(pickRandom(left), n.id); }
  } else {
    const arr = RS.lines[L()][cat]; let line, tries = 0; do { line = pickRandom(arr); tries++; } while (line === lastLine[n.id] && tries < 6 && arr.length > 1);
    lastLine[n.id] = line; text = line;
  }
  persist(); hopT = .001; say(name, text, n.pos);
}
// fishing
let fishing = null;
const bobber = new THREE.Group(); bobber.visible = false; world.add(bobber);
mk(new THREE.SphereGeometry(.24, 8, 6), CREAM, bobber, 0, .1, 0, true); mk(new THREE.SphereGeometry(.13, 6, 5), basic(RED), bobber, 0, .3, 0, false);
const bangSpr = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); x.fillStyle = '#FF3B4E'; x.font = 'bold 54px Miraero, monospace'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('!', 32, 34); const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthTest: false })); s.scale.setScalar(.9); s.position.set(0, 3.1, 0); s.visible = false; cat.add(s); return s; })();
function waterAt(dir) { if (ang(dir, P.sea.dir) < 16) return 'sea'; if (ang(dir, P.puddle.dir) < 3.8) return 'puddle'; return null; }
function castLine(dir) { fishing = { phase: 'wait', t: 2.5 + Math.random() * 5.5, bt: 0, where: waterAt(dir), sp: null, d: forwardDir(3), o: dir.clone() }; bobber.visible = true; hopT = .001; tone(520, 0, .15, 'triangle', .08); tone(380, .1, .25, 'sine', .06); }
function pickFish(where) {
  const night = phaseOf(clockH()) === 'night', pool = FISH.filter(f => f.where === where && (!f.night || night)); let tot = pool.reduce((a, f) => a + f.w, 0), r = Math.random() * tot;
  for (const f of pool) { r -= f.w; if (r <= 0) return f; } return pool[0];
}
function endFishing() { fishing = null; bobber.visible = false; bangSpr.visible = false; }
function reelIn() {
  const f = fishing.sp; endFishing(); if (!f) return;
  save.book[f.id] = (save.book[f.id] || 0) + 1; persist(); hopT = .001; sfx.pick();
  toast(`<small>${T.putBack}</small>${f[L()][0]}<small>${f[L()][1]}</small>`, 5200);
}
// critters
const crits = []; let critT = 0;
const CHOME = { tape_snail: () => P.forest.dir, reel_moth: () => P.lighthouse.dir }, CHR = { tape_snail: 11, reel_moth: 14 };
function makeCrit(type) {
  const g = new THREE.Group();
  if (type === 'tape_snail') { const b = mk(new THREE.SphereGeometry(.3, 8, 6), CREAM, g, 0, .2, 0, true); b.scale.set(1.5, .7, 1); mk(new THREE.CylinderGeometry(.26, .26, .26, 10).rotateZ(Math.PI / 2), LILAC, g, 0, .45, .08, true); }
  else if (type === 'reel_moth') { mk(new THREE.CapsuleGeometry(.07, .25, 3, 6), INK, g, 0, 0, 0, false).rotation.x = Math.PI / 2; g.userData.w = [-1, 1].map(s => { const w = new THREE.Mesh(new THREE.CircleGeometry(.3, 6), basic(0xFF5566, { side: THREE.DoubleSide })); w.rotation.x = Math.PI / 2; const wg = new THREE.Group(); wg.add(w); w.position.x = s * .2; g.add(wg); wg.userData.s = s; return wg; }); }
  else { const b = mk(new THREE.CapsuleGeometry(.14, .3, 3, 6), 0x8c889a, g, 0, .2, 0, false); b.rotation.x = Math.PI / 2; [-.08, .08].forEach(x => mk(new THREE.ConeGeometry(.07, .14, 4), 0x8c889a, g, x, .36, -.14, false)); }
  world.add(g); return g;
}
function orient(o, d, v, lift) {
  const up = d, f = v, right = new THREE.Vector3().crossVectors(f, up).normalize();
  o.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(right, up, f.clone().negate())); o.position.copy(d).multiplyScalar(R + lift);
}
function spawnCrit(type) {
  let d; const home = CHOME[type] && CHOME[type]();
  d = home ? offsetDir(home, Math.random() * 6.28, 3 + Math.random() * (CHR[type] - 3)) : offsetDir(ppos.clone().normalize(), Math.random() * 6.28, 6 + Math.random() * 6);
  const v = new THREE.Vector3().crossVectors(d, new THREE.Vector3(Math.random() - .5, Math.random() - .5, Math.random() - .5)).normalize();
  crits.push({ type, d, v, g: makeCrit(type), ph: Math.random() * 6, vis: true });
}
function critWant() { const h = clockH(); return { tape_snail: h >= 7 && h < 18.5 && !rainOn ? 5 : 0, reel_moth: (h >= 17.5 || h < 6.5) ? 5 : 0, static_mouse: rainOn ? 3 : 0 }; }
const critPos = c => c.g.position;
function updateCrits(dt, t, dir) {
  critT -= dt;
  if (critT <= 0) {
    critT = 1.2; const want = critWant();
    for (const type in want) { const have = crits.filter(c => c.type === type); if (have.length < want[type]) spawnCrit(type); else if (have.length > want[type]) { const c = have[0]; world.remove(c.g); crits.splice(crits.indexOf(c), 1); } }
  }
  const q = new THREE.Quaternion(), ax = new THREE.Vector3();
  crits.forEach(c => {
    const sp = c.type === 'tape_snail' ? .25 : c.type === 'reel_moth' ? 1.1 : 2.2;
    ax.crossVectors(c.d, c.v).normalize(); q.setFromAxisAngle(ax, sp * dt / R); c.d.applyQuaternion(q); c.v.applyQuaternion(q);
    q.setFromAxisAngle(c.d, (Math.random() - .5) * dt * 4); c.v.applyQuaternion(q);
    const home = CHOME[c.type] && CHOME[c.type]();
    if (home && ang(c.d, home) > CHR[c.type]) { const tt = home.clone().sub(c.d.clone().multiplyScalar(home.dot(c.d))).normalize(); c.v.lerp(tt, dt * 2).normalize(); }
    c.v.sub(c.d.clone().multiplyScalar(c.v.dot(c.d))).normalize();
    const lift = heightAt(c.d) + (c.type === 'reel_moth' ? 1.6 + Math.sin(t * 2 + c.ph) * .6 : 0);
    orient(c.g, c.d, c.v, lift);
    if (c.type === 'static_mouse') { c.vis = Math.sin(t * 7 + c.ph) > -.4; c.g.visible = c.vis; }
    if (c.g.userData.w) c.g.userData.w.forEach(w => w.rotation.z = w.userData.s * Math.sin(t * 28 + c.ph) * .8);
  });
}
function critNear() { let best = null, bd = 2.4; crits.forEach(c => { if (!c.vis) return; const d = c.g.position.distanceTo(ppos); if (d < bd) { bd = d; best = c; } }); return best; }
function lookCrit(c) {
  const info = CRITTERS.find(x => x.id === c.type); save.book[c.type] = (save.book[c.type] || 0) + 1; persist(); hopT = .001; sfx.pick();
  world.remove(c.g); crits.splice(crits.indexOf(c), 1); critT = 6;
  toast(`<small>${T.putBack}</small>${info[L()][0]}<small>${info[L()][1]}</small>`, 5200);
}
// garden
const patches = [], growK = parseFloat(qs.get('grow') || '1');
{
  const dk = mat(0x4a4268), stemM = mat(0x6d8a6a), cm = mat(CREAM), lm = mat(LILAC);
  for (let i = 0; i < 6; i++) {
    const d = offsetDir(P.house.dir, 2.3 + i * .5, 8.4), g = groupAt(d, i); 
    mk(new THREE.CylinderGeometry(1, 1.1, .12, 14), dk, g, 0, .05, 0, false);
    const stem = new THREE.Mesh(new THREE.CylinderGeometry(.05, .07, 1, 5), mat(0x5d7f66)); g.add(stem);
    const head = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 0), cm); g.add(head);
    const eye = new THREE.Mesh(new THREE.SphereGeometry(.18, 6, 5), cm); eye.position.set(0, 0, -.5); head.add(eye);
    patches.push({ d, g, stem, head, eye, cm, lm });
  }
}
const stageOf = s => { if (!s) return 0; const age = (Date.now() - s.t) * growK / 60000; return age < 2 ? 1 : age < 10 ? 2 : 3; };
function updateGarden(t) {
  patches.forEach((p, i) => {
    const st = stageOf(save.garden[i]); p.stem.visible = st > 0; p.head.visible = st > 0;
    if (st > 0) { const h = [0, .5, .9, 1.3][st]; p.stem.scale.y = h; p.stem.position.y = h / 2 + .1; p.head.position.y = h + .15; p.head.scale.setScalar([0, .16, .28, .55][st]); p.head.material = st === 3 ? p.lm : p.cm; p.eye.visible = st === 3; p.g.rotation.z = Math.sin(t * 1.4 + i) * .03; }
  });
}
function tendPatch(i) {
  const st = stageOf(save.garden[i]);
  if (st === 0) { save.garden[i] = { t: Date.now() }; persist(); hopT = .001; sfx.place(); toast(`<small>${T.planted}</small>`, 2600); }
  else if (st < 3) toast(`<small>${T.growing}</small>`, 2000);
  else { save.garden[i] = null; save.small.flower = (save.small.flower || 0) + 1; persist(); hopT = .001; sfx.pick(); toast(`<small>${T.smallFound}</small>${SMALLINFO.flower[L()]}`, 3200); }
  updateGarden(moonT);
}
// things put down
function putDown(id) {
  if (!save.found.includes(id) || save.placed.some(o => o.id === id)) return;
  const d = forwardDir(2.6); save.placed.push({ id, d: r3(d) }); addPlaced(id, d); persist(); closeL(); toast(`<small>${T.putDownMsg}</small>`, 1800); sfx.place(); hopT = .001;
}
function takeBack(id) {
  const i = placedObjs.findIndex(o => o.id === id); if (i >= 0) { world.remove(placedObjs[i].g); placedObjs.splice(i, 1); }
  save.placed = save.placed.filter(o => o.id !== id); persist();
}
function playInstrument(o) {
  const sc = [392, 440, 523, 587, 659, 784]; hopT = .001;
  for (let i = 0; i < 5; i++) tone(sc[Math.floor(Math.random() * sc.length)], i * .2, .5, 'triangle', .1);
  burst(o.g.position.clone().multiplyScalar(1 + 2.4 / R));
}
function windReel() {
  const dir = ppos.clone().normalize(); hopT = .001; windT = 1.8; sfx.wind();
  if (ang(dir, P.lighthouse.dir) < 8) { noon = 7; windT = 3.2; setTimeout(() => unlock('light'), 1500); } else noon = Math.max(noon, 2.5);
}
function ctxNow() {
  const dir = ppos.clone().normalize();
  if (paintOn) return { label: 'aPaint', run: () => dab(dir, 4.6, true) };
  if (fishing) return fishing.phase === 'bite' ? { label: 'aReel', run: reelIn } : { label: 'aWait', run: () => { endFishing(); toast(`<small>${T.wound}</small>`, 1800); } };
  const n = nearNpc(); if (n) return { label: 'aTalk', run: () => talk(n) };
  let po = null, pd = 2.1; placedObjs.forEach(o => { const d = ang(dir, o.d); if (d < pd) { pd = d; po = o; } });
  if (po) return po.p.k === 'i' ? { label: 'aPlay', run: () => playInstrument(po) } : { label: 'aPick', run: () => { takeBack(po.id); toast(`<small>${T.pickedUp}</small>`, 1600); sfx.pick(); hopT = .001; } };
  if (ang(dir, P.ladder.dir) < 3.4) return { label: 'aClimb', run: () => { locked = true; climbT = 0; climbHold = false; sfx.wind(); } };
  const c = critNear(); if (c) return { label: 'aLook', run: () => lookCrit(c) };
  for (let i = 0; i < patches.length; i++) if (ang(dir, patches[i].d) < 1.9) { const st = stageOf(save.garden[i]); return { label: st === 0 ? 'aPlant' : st === 3 ? 'aHarvest' : 'aCheck', run: () => tendPatch(i) }; }
  if (waterAt(dir)) return { label: 'aCast', run: () => castLine(dir) };
  return { label: 'aWind', run: windReel };
}

/* painting: chill colouring of the planet, saved on this device */
const PAL = ['#e8402a', '#b9a3ff', '#f3ead8', '#f2c14e', '#7fb0e0', '#8fd0a0', '#1a1a1a', null];
let paintOn = false, palIdx = 0, lastDab = null;
const _pc = new THREE.Color();
function paintVerts(d, r, ci) {
  const g = window.__pgeo, pos = g.attributes.position, col = g.attributes.color, cs = Math.cos(r / R);
  if (ci !== null) _pc.set(PAL[ci]);
  for (let i = 0; i < pos.count; i++) {
    const dot = (pos.getX(i) * d.x + pos.getY(i) * d.y + pos.getZ(i) * d.z) / R;
    if (dot < cs) continue;
    if (ci === null) col.setXYZ(i, window.__pbase[i * 3], window.__pbase[i * 3 + 1], window.__pbase[i * 3 + 2]);
    else col.setXYZ(i, _pc.r, _pc.g, _pc.b);
  }
  col.needsUpdate = true;
}
function dab(dir, r, sound) {
  const d = dir.clone().normalize(), ci = palIdx >= PAL.length - 1 ? null : palIdx;
  paintVerts(d, r, ci);
  save.paint.push([+d.x.toFixed(3), +d.y.toFixed(3), +d.z.toFixed(3), r, ci === null ? -1 : ci]);
  if (save.paint.length > 900) save.paint.splice(0, save.paint.length - 900);
  persist(); lastDab = d;
  if (sound) { sfx.place(); hopT = .001; }
}
function replayPaint() {
  window.__pgeo.attributes.color.array.set(window.__pbase);
  save.paint.forEach(p => paintVerts(new THREE.Vector3(p[0], p[1], p[2]), p[3], p[4] < 0 ? null : p[4]));
}
replayPaint();
function buildPal() {
  const el = $('pal'); el.innerHTML = '';
  PAL.forEach((c, i) => { const b = document.createElement('button'); b.className = i === palIdx ? 'on' : ''; b.style.background = c || '#fff'; if (!c) b.textContent = '×'; b.onclick = () => { palIdx = i; buildPal(); }; el.appendChild(b); });
}
function setPaint(v) { paintOn = v; $('pal').classList.toggle('hide', !v); $('b-paint').style.opacity = v ? 1 : .6; if (v) buildPal(); lastDab = null; if (v) toast(`<small>${T.paintHint}</small>`, 3600); }
$('b-paint').onclick = () => setPaint(!paintOn);
function paintTrail() { if (!paintOn) return; const d = ppos.clone().normalize(); if (!lastDab || ang(d, lastDab) > 1.6) dab(d, 3.4, false); }
function act() { if (mode !== 'play' || paused || locked) return; unlockAudio(); ctxNow().run(); }
let clockT = 0, dayT = 30, doorWait = 2;
function cozy(dt, t, dir, moving) {
  if (mode === 'play' && !paused && !locked) { const c = ctxNow(); if (c.label !== lastLabel) { lastLabel = c.label; $('b-act').textContent = T[c.label]; } }
  if (moving) paintTrail();
  clockT -= dt; if (clockT <= 0) { clockT = 15; updateCounts(); }
  dayT -= dt; if (dayT <= 0) { dayT = 60; checkDay(); }
  if (pendingDoorToast && mode === 'play') { doorWait -= dt; if (doorWait <= 0) { pendingDoorToast = false; toast(`<small>${T.doorstep}</small>`, 3600); } }
  // fishing
  if (fishing) {
    if (moving || ang(dir, fishing.o) > 1.2) { endFishing(); toast(`<small>${T.wound}</small>`, 1600); }
    else {
      bobber.position.copy(fishing.d).multiplyScalar(R + heightAt(fishing.d) + .05 + Math.sin(t * 2) * .04 - (fishing.phase === 'bite' ? .12 + Math.abs(Math.sin(t * 18)) * .1 : 0));
      if (fishing.phase === 'wait') { fishing.t -= dt; if (fishing.t <= 0) { fishing.phase = 'bite'; fishing.bt = 1.9; fishing.sp = pickFish(fishing.where); bangSpr.visible = true; tone(880, 0, .12, 'square', .06); tone(1100, .1, .15, 'square', .06); } }
      else { fishing.bt -= dt; if (fishing.bt <= 0) { endFishing(); toast(`<small>${T.gotAway}</small>`, 2000); } }
    }
  }
  updateCrits(dt, t, dir);
  if (Math.floor(t * 2) !== Math.floor((t - dt) * 2)) updateGarden(t);
  // bubble
  if (bubbleT > 0) {
    bubbleT -= dt; const v = bubbleGet ? bubbleGet().clone().project(camera) : null;
    if (v && v.z < 1) { bubble.style.left = ((v.x + 1) / 2 * innerWidth) + 'px'; bubble.style.top = ((1 - v.y) / 2 * innerHeight - 8) + 'px'; }
    if (bubbleT <= 0 || (moving && bubbleT < 3.4)) { bubble.classList.remove('on'); bubbleT = 0; }
  }
}
function life(dt, t, dir) {
  const h = clockH(); SUN.copy(dirFrom(20, (h - 12) * 15)); sunLight.position.copy(SUN).multiplyScalar(100); rainOn = isRain(h);
  { const e = dir.dot(SUN), k = 1 - THREE.MathUtils.smoothstep(e, 0, .4); sunLight.color.setHex(0xFFF0D8).lerp(dusk1, k * .85); }
  const moving = Math.abs(speedNow) > .4 || Math.abs(input.x) > .1 || keys.ArrowLeft || keys.ArrowRight || keys.KeyA || keys.KeyD;
  if (moving || locked) idleT = 0; else idleT += dt;
  const rockNear = ang(dir, P.rock.dir) < 5;
  sitK += ((idleT > 4 ? 1 : 0) - sitK) * Math.min(1, dt * 3);
  sleepK += (((idleT > 14 || (rockNear && idleT > 3)) ? 1 : 0) - sleepK) * Math.min(1, dt * 2);
  cat.scale.set(1 + .05 * sitK + .08 * sleepK, 1 - .1 * sitK - .12 * sleepK, 1 + .05 * sitK + .08 * sleepK);
  blinkT -= dt; const bl = blinkT < 0 && blinkT > -.14 ? .1 : 1; if (blinkT < -.14) blinkT = 2.5 + rand() * 3;
  catEyes.forEach(e => e.scale.y = 1.1 * Math.max(.08, Math.min(bl, 1 - sleepK)));
  zs.forEach((z, i) => { z.visible = sleepK > .5; const k = ((t * .4 + i / 3) % 1); z.position.set(.5 + k * .5, 2.2 + k * 1.2, 0); z.material.opacity = 1 - k; });
  // hop
  if (hopT > 0) { hopT += dt / .5; if (hopT >= 1) hopT = 0; }
  let y = hopT > 0 ? Math.sin(Math.PI * hopT) * .9 : 0;
  // climb
  if (climbT >= 0) {
    climbT += dt; const H = 4.6;
    let k = climbT < 1.8 ? climbT / 1.8 : climbT < 4.4 ? 1 : 1 - (climbT - 4.4) / .8;
    k = Math.max(0, Math.min(1, k)); y += H * (k * k * (3 - 2 * k)); sitK = climbT > 1.9 && climbT < 4.4 ? 1 : sitK;
    if (climbT > 2 && !climbHold) { climbHold = true; unlock('ladder'); }
    if (climbT > 5.2) { climbT = -1; locked = false; hopT = .001; }
  }
  extraY = y;
  // wind / noon
  if (windT > 0) windT -= dt;
  if (noon > 0) noon = Math.max(0, noon - dt);
  const nk = Math.min(1, noon);
  sunLight.intensity = 3.4 + nk * 3; hemi.intensity = .5 + nk * .6;
  cozy(dt, t, dir, moving);
  // dwell spots
  if (mode === 'play') SECRETS.forEach(s => {
    if (s.manual || save.secrets.includes(s.id)) return;
    if (!moving && ang(dir, s.at()) < s.r) { s.t += dt; if (s.t >= s.dwell) unlock(s.id); } else s.t = 0;
  });
  // falling small things
  if (mode === 'play' && !paused) { fallT -= dt; if (fallT <= 0) { fallT = 40 + rand() * 40; spawnFall(dir); } }
  for (let i = smalls.length - 1; i >= 0; i--) {
    const s = smalls[i];
    if (!s.landed) { s.vy += 26 * dt; s.y -= s.vy * dt; if (s.y <= .4) { s.y = .4; s.landed = true; burst(s.d.clone().multiplyScalar(R + 1)); tone(130, 0, .25, 'sine', .2); } }
    placeOn(s.mesh, s.d, 0, heightAt(s.d) + s.y); s.mesh.quaternion.multiply(s.q);
    if (s.landed && ang(dir, s.d) < 1.9 && mode === 'play') {
      world.remove(s.mesh); smalls.splice(i, 1); save.small[s.def.id] = (save.small[s.def.id] || 0) + 1; persist(); hopT = .001; sfx.pick();
      toast(`<small>${T.smallFound}</small>${s.def[L()][0]}<small>${s.def[L()][1]}</small>`, 4200);
    }
  }
}

/* ---------- update ---------- */
const tmp = new THREE.Vector3(), tmp2 = new THREE.Vector3(), qtmp = new THREE.Quaternion();
function step(dt, t) {
  // movement
  if (mode === 'play' && !paused && !locked) {
    let tx = input.x, ty = -input.y;
    if (keys.ArrowLeft || keys.KeyA) tx -= 1; if (keys.ArrowRight || keys.KeyD) tx += 1;
    if (keys.ArrowUp || keys.KeyW) ty += 1; if (keys.ArrowDown || keys.KeyS) ty -= 1;
    tx = Math.max(-1, Math.min(1, tx)); ty = Math.max(-1, Math.min(1, ty));
    const run = keys.ShiftLeft || keys.ShiftRight ? 1.7 : 1;
    const dirNow = tmp.copy(ppos).normalize();
    const sp = (ty > 0 ? 7.5 : 4) * ty * run * slowAt(dirNow);
    speedNow += (sp - speedNow) * Math.min(1, dt * 8);
    pq.multiply(qtmp.setFromAxisAngle(Y, -tx * 2.1 * dt * (ty < -.1 ? -1 : 1)));
    const ang = speedNow * dt / R;
    pq.multiply(qtmp.setFromAxisAngle(X, -ang)); pq.normalize();
    const before = ppos.clone();
    ppos.set(0, R, 0).applyQuaternion(pq);
    for (const c of colliders) {
      const d = tmp2.copy(ppos).sub(c.p); const l = d.length();
      if (l < c.r) {
        const old = ppos.clone().normalize();
        ppos.copy(c.p).add(d.multiplyScalar(c.r / Math.max(l, .001))).normalize().multiplyScalar(R);
        pq.premultiply(qtmp.setFromUnitVectors(old, ppos.clone().normalize()));
      }
    }
    walkT += Math.abs(speedNow) * dt * 1.6;
  } else speedNow += (0 - speedNow) * Math.min(1, dt * 8);

  const dir = ppos.clone().normalize();
  const hgt = heightAt(dir);
  player.position.copy(ppos); player.quaternion.copy(pq);
  life(dt, t, dir);
  catInner.position.y = hgt + Math.abs(Math.sin(walkT)) * .12 * Math.min(1, Math.abs(speedNow)) + extraY;
  cat.rotation.z = Math.sin(walkT) * .06 * Math.min(1, Math.abs(speedNow) / 4);
  const sw = Math.sin(walkT) * .7 * Math.min(1, Math.abs(speedNow) / 3);
  legL.rotation.x = sw; legR.rotation.x = -sw;
  // tail + reel
  const moving = Math.min(1, Math.abs(speedNow) / 4);
  const ts = tailBase.s, n = tailBits.length;
  tailBits.forEach((b, i) => {
    const f = i / (n - 1), p = tailBase[i];
    b.position.set(p[0] * ts + Math.sin(t * 2 - f * 3) * .05 * f * (1 + moving), (p[1] + 1.55) * ts, .1 * ts + Math.sin(t * 2.2 - f * 3) * .12 * f);
  });
  reelG.position.set(1.8 * ts + 0.04, 2.55 * ts, .1 * ts + Math.sin(t * 2.2 - 3) * .12); reelG.rotation.y = 0; reelG.scale.setScalar(.7); reelG.children[0].rotation.z += dt * (1 + moving * 6 + (windT > 0 ? 28 : 0)); glowSpr.scale.setScalar(1.1 + Math.min(1, windT) * 1.6 + noon * .15);
  // bunnies: follow trail
  if (!trail.length || trail[0].distanceTo(dir) * R > .45) { trail.unshift(dir.clone()); if (trail.length > 60) trail.pop(); }
  bunnies.forEach((b, i) => {
    const d = trail[Math.min(trail.length - 1, 2 + i * 2)] || dir;
    tmp2.copy(d).multiplyScalar(R + .32 + heightAt(d) + Math.abs(Math.sin(t * 6 + i)) * .12 * moving);
    b.position.lerp(tmp2, Math.min(1, dt * 10)); b.rotation.y += dt;
  });
  // rain at dusk
  rainK += ((rainOn ? 1 : 0) - rainK) * Math.min(1, dt * .5);
  const dusk = rainK; rain.material.opacity = dusk * .85;
  if (dusk > .02) { const a = rain.geometry.attributes.position; for (let i = 0; i < rainN; i++) { let y = a.getY(i) - dt * 5; if (y < 0) y += 12; a.setY(i, y); } a.needsUpdate = true; rain.position.y = R * 0; }
  // places
  moonT = t; updateMoon(t);
  PLACES.forEach(p => {
    const d = Math.acos(Math.min(1, dir.dot(p.dir))) * R;
    p.near = d < p.r; p.near2 = d < p.r + 30;
    if (mode === 'play' && p.near && !save.visited.includes(p.id)) {
      save.visited.push(p.id); persist(); updateCounts(); sfx.place();
      toast(`<small>${T.newPlace}</small>${p[L()][0]}<small>${p[L()][1]}</small>`, 6000);
    }
  });
  // bell post
  if (!bellPost.userData.cd) bellPost.userData.cd = 0; bellPost.userData.cd -= dt;
  const db = Math.acos(Math.min(1, dir.dot(P.bell.dir))) * R;
  if (db < 3 && bellPost.userData.cd <= 0 && mode === 'play') { bellPost.userData.cd = 4; bellPost.userData.sw = 1; sfx.bell(); bellRings++; if (bellRings === 4) unlock('bell'); }
  bellPost.userData.sw = (bellPost.userData.sw || 0) * Math.pow(.4, dt); bellPost.rotation.z = Math.sin(t * 14) * .5 * bellPost.userData.sw;
  // things on the ground
  ground.forEach(it => { it.sp.position.y = 2.2 + Math.sin(t * 1.6 + it.ph) * .25; });
  for (let i = ground.length - 1; i >= 0; i--) { const it = ground[i]; if (mode === 'play' && it.d.dot(dir) > Math.cos(2.0 / R)) collect(it); }
  anim.forEach(f => f(t, dt));
  // sea slow-walk dip handled by heightAt; camera
  const k = 1 - Math.exp(-dt * 7);
  cq.slerp(pq, k);
  if (mode === 'hero') { heroCam(camPos, camQ, t); }
  else if (mode === 'fly') {
    flyT += dt / 2.2; const e = flyT * flyT * (3 - 2 * flyT);
    const a = new THREE.Vector3(), aq = new THREE.Quaternion(), b = new THREE.Vector3(), bq = new THREE.Quaternion();
    heroCam(a, aq, t); followCam(b, bq, cq); camPos.copy(a).lerp(b, e); camQ.copy(aq).slerp(bq, e);
    if (flyT >= 1) mode = 'play';
  } else followCam(camPos, camQ, cq);
  camera.position.copy(camPos); camera.quaternion.copy(camQ);
}
let moonT = 0, rainK = 0, rainOn = false;
function collect(it) {
  const i = ground.indexOf(it); if (i < 0) return; ground.splice(i, 1); world.remove(it.g);
  hopT = .001; if (!save.found.includes(it.id)) save.found.push(it.id); saveGround(); updateCounts(); sfx.pick();
  toast(`<small>${T.foundIt}</small>${it.p[L()][0]}<small>${it.p[L()][1]}</small>`, 4800);
  burst(it.g.position.clone().multiplyScalar(1 + 2.3 / R));
  if (save.found.length === PRODUCTS.length) setTimeout(() => { sfx.all(); toast(T.all, 8000); }, 2500);
}
const bursts = [];
function burst(p) {
  const n = 18, a = new Float32Array(n * 3), vel = []; for (let i = 0; i < n; i++) { a.set([p.x, p.y, p.z], i * 3); vel.push(new THREE.Vector3(rand() - .5, rand() - .2, rand() - .5).multiplyScalar(6)); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(a, 3));
  const pts = new THREE.Points(g, PM({ color: 0xFFE9B0, size: 8, sizeAttenuation: false, transparent: true })); scene.add(pts); bursts.push({ pts, vel, life: 1 });
}
function updateBursts(dt) {
  for (let i = bursts.length - 1; i >= 0; i--) {
    const b = bursts[i]; b.life -= dt * 1.2; const a = b.pts.geometry.attributes.position;
    for (let k = 0; k < b.vel.length; k++) a.setXYZ(k, a.getX(k) + b.vel[k].x * dt, a.getY(k) + b.vel[k].y * dt, a.getZ(k) + b.vel[k].z * dt);
    a.needsUpdate = true; b.pts.material.opacity = Math.max(0, b.life);
    if (b.life <= 0) { scene.remove(b.pts); b.pts.geometry.dispose(); bursts.splice(i, 1); }
  }
}

/* ---------- loop ---------- */
let last = performance.now(), tAcc = 0, fpsAcc = 0, fpsN = 0;
function frame(now) {
  requestAnimationFrame(frame);
  let dt = Math.min(.05, (now - last) / 1000); last = now; tAcc += dt;
  step(dt, tAcc); updateBursts(dt);
  renderer.render(scene, camera);
  fpsAcc += dt; fpsN++;
  if (fpsN >= 90) { const avg = fpsAcc / fpsN; if (avg > .03 && pr > 1) { pr = Math.max(1, pr - .25); renderer.setPixelRatio(pr); resize(); } fpsAcc = 0; fpsN = 0; }
}
applyLang(); $('b-paint').textContent = T.paint; $('b-snd').style.opacity = save.mute ? .4 : 1;
if (!loadTotal) $('b-start').disabled = false;
requestAnimationFrame(frame);

window.__pp = {
  get mode() { return mode; }, save, items, P, PLACES, PRODUCTS, colliders,
  teleport(dir) { setPlayer(dir, P.lighthouse.dir); cq.copy(pq); trail.length = 0; },
  tpPlace(id) { const d = P[id].dir.clone(); setPlayer(offsetDir(d, 1, 4), d); cq.copy(pq); },
  tpAt(id, dist) { const d = P[id].dir.clone(); setPlayer(offsetDir(d, 1, dist), d); cq.copy(pq); },
  tpGarden(i) { const d = patches[i].d; setPlayer(offsetDir(d, 1, .5), P.house.dir); cq.copy(pq); },
  give(id) { if (!save.found.includes(id)) save.found.push(id); },
  setMode, camOff, info: () => JSON.stringify(renderer.info.render), input, keys, get pos() { return ppos.clone(); }, fps: () => 1 / Math.max(1e-3, fpsAcc / Math.max(1, fpsN)),
};
