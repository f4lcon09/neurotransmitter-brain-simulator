// 3D brain without libraries (WebGL 2). Every region is a real piece, cut along its border, with thickness,
// so a part can be seen alone. Two looks: soft tissue in the dark theme, engraved paper in the light one.
// Three colors only: plain tissue (or paper), one above the mean, one below.
const HUES = {dark: [[.96,.50,.20], [.22,.56,.86]], light: [[.80,.22,.13], [.16,.36,.68]]};
// A point shows the signal of its region a little late: the further from the middle of the region, the later. So the wave runs. The path is drawing, the signal is not.
const LATE = 16, REACH = .16, PACE = 3; // moments kept, seconds they cover, brain half-lengths per second
const HOME = {dark: [Math.PI * .8, .22], light: [Math.PI, .1]};
const SIDES = {left: [Math.PI, .05], right: [0, .05], top: [-Math.PI / 2, 1.45], front: [Math.PI / 2, .05], back: [-Math.PI / 2, .05], inside: [-Math.PI / 2, .05]};
const LEFT_WALL = 0, RIGHT_WALL = 101, SLOTS = 102, STRIDE = 24; // the inner walls are not simulated; regions go from 1 to 100
let MESH = null;
const dot = (a, b) => a[0]*b[0] + a[1]*b[1] + a[2]*b[2], near = (from, to) => from + Math.atan2(Math.sin(to - from), Math.cos(to - from));

async function unpack(response) {
  const raw = await response.arrayBuffer(), b = new Uint8Array(raw, 0, 2); if (b[0] !== 31 || b[1] !== 139) return raw; // some servers already unpack it
  return new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
}

// One vertex: position + side (int16), normal (int8), [region, distance to the border, kind, openness], three regions, their shares.
// kind: 0 outer surface, 1 inner surface, 2 to 3 side wall from outside to inside.
function writer(count) {
  const data = new ArrayBuffer(count * STRIDE), i = new Int16Array(data), b = new Int8Array(data), u = new Uint8Array(data);
  return {data, put(o, p, at, side, n, nat, region, edge, kind, open, regions, shares) { const j = o * 12, k = o * STRIDE; for (let a = 0; a < 3; a++) { i[j+a] = p[at+a] * 32767; b[k+8+a] = n[nat+a] * 127; u[k+16+a] = regions[a]; u[k+20+a] = shares[a] } i[j+3] = side; u[k+12] = region; u[k+13] = edge; u[k+14] = kind; u[k+15] = open } };
}
const unit = (a, at, sign = 1) => { const l = Math.hypot(a[at], a[at+1], a[at+2]) * sign || 1; for (let k = 0; k < 3; k++) a[at+k] /= l };

// Reads the file of cortex.py and cuts every triangle that crosses a border, so each region has its own triangles and walls.
function readMesh(buffer) {
  const head = new DataView(buffer), nv = head.getUint32(0, true), nf = head.getUint32(4, true), deep = 8 / 127 / head.getFloat32(8, true), n = nv * 2; let start = 12;
  const take = (T, len) => { const a = new T(buffer, start, len); start += a.byteLength; return a };
  const P = take(Int16Array, n*3), D = take(Int8Array, n*3), N = take(Int8Array, n*3), A = take(Uint8Array, n), R = take(Uint8Array, n*3).slice(), S = take(Uint8Array, n*3), F = take(Uint16Array, nf*3);
  for (let k = 0; k < 3; k++) for (let v = nv; v < n; v++) if (!R[k*n+v]) R[k*n+v] = RIGHT_WALL;
  const share = (v, r) => { for (let k = 0; k < 3; k++) if (R[k*n+v] === r) return S[k*n+v]; return 0 };
  const point = v => [...[0,1,2].map(k => P[k*n+v] / 32767), ...[0,1,2].map(k => P[k*n+v] / 32767 + D[k*n+v] * deep), ...[0,1,2].map(k => N[k*n+v] / 127), A[v], ...[0,1,2].map(k => R[k*n+v]), ...[0,1,2].map(k => S[k*n+v])];
  const blend = (list, w) => { const out = new Array(16).fill(0), sum = new Map(); list.forEach((a, i) => { for (let k = 0; k < 10; k++) out[k] += a[k] * w[i]; for (let k = 0; k < 3; k++) sum.set(a[10+k], (sum.get(a[10+k]) || 0) + a[13+k] * w[i]) }); [...sum].sort((a, b) => b[1] - a[1]).slice(0, 3).forEach(([r, s], k) => { out[10+k] = r; out[13+k] = s }); return out };
  const cuts = [], edges = new Map(), ids = new Map(), tris = Array.from({length: SLOTS}, () => []), rims = Array.from({length: SLOTS}, () => []);
  const at = (cut, r) => { const key = cut * 128 + r; let i = ids.get(key); if (i === undefined) ids.set(key, i = n + ids.size); return i };
  const cross = (a, b) => { const key = Math.min(a, b) * n + Math.max(a, b); let e = edges.get(key); if (e === undefined) { const x = R[a], y = R[b], f = share(a, x) - share(a, y), g = share(b, y) - share(b, x), t = Math.min(.98, Math.max(.02, f / (f + g || 1))); e = cuts.push(blend([point(a), point(b)], [1 - t, t])) - 1; edges.set(key, e) } return e };
  for (let h = 0; h < 2; h++) for (let t = 0; t < nf; t++) {
    let a = F[t] + h*nv, b = F[nf+t] + h*nv, c = F[2*nf+t] + h*nv; const x = R[a], y = R[b], z = R[c];
    if (x === y && y === z) { tris[x].push(a, b, c); continue }
    if (x !== y && y !== z && z !== x) { const p = cross(a, b), q = cross(b, c), s = cross(c, a), g = cuts.push(blend([cuts[p], cuts[q], cuts[s]], [1/3, 1/3, 1/3])) - 1; for (const [v, l, m] of [[a, p, s], [b, q, p], [c, s, q]]) { const r = R[v], [i, j, k] = [at(l, r), at(g, r), at(m, r)]; tris[r].push(v, i, j, v, j, k); rims[r].push(i, j, j, k) } continue }
    if (x === y) [a, b, c] = [c, a, b]; else if (x === z) [a, b, c] = [b, c, a];
    const r = R[a], o = R[b], p = cross(a, b), q = cross(a, c), i = at(p, r), j = at(q, r), k = at(p, o), l = at(q, o); tris[r].push(a, i, j); tris[o].push(k, b, c, k, c, l); rims[r].push(i, j); rims[o].push(l, k);
  }
  // Half of each region: near the middle, the position alone can mislead.
  const left = new Set(R.subarray(0, nv)), total = n + ids.size, g = {out: new Float32Array(total*3), outN: new Float32Array(total*3), inn: new Float32Array(total*3), innN: new Float32Array(total*3), open: new Uint8Array(total), side: new Int8Array(total)}, skin = writer(total);
  const add = (i, v, r, edge) => { for (let k = 0; k < 3; k++) { g.out[3*i+k] = v[k]; g.inn[3*i+k] = v[3+k]; g.outN[3*i+k] = v[6+k] } g.open[i] = v[9]; g.side[i] = left.has(r) ? -1 : 1; skin.put(i, v, 0, g.side[i], v, 6, r, edge, 0, v[9], v.slice(10, 13), v.slice(13)) };
  for (let v = 0; v < n; v++) add(v, point(v), R[v], S[v] - S[n+v]); for (const [key, i] of ids) add(i, cuts[Math.floor(key / 128)], key % 128, 0);
  for (const t of tris) for (let i = 0; i < t.length; i += 3) { const [a, b, c] = [t[i]*3, t[i+1]*3, t[i+2]*3], w = g.inn, ux = w[b]-w[a], uy = w[b+1]-w[a+1], uz = w[b+2]-w[a+2], vx = w[c]-w[a], vy = w[c+1]-w[a+1], vz = w[c+2]-w[a+2], x = uy*vz-uz*vy, y = uz*vx-ux*vz, z = ux*vy-uy*vx; for (const j of [a, b, c]) { g.innN[j] -= x; g.innN[j+1] -= y; g.innN[j+2] -= z } }
  for (let i = 0; i < total; i++) unit(g.innN, 3*i);
  const index = [], from = [0], parts = [];
  for (const t of tris) {
    for (const i of t) index.push(i); from.push(index.length); const c = [0,0,0], f = [0,0,0];
    for (const i of t) for (let k = 0; k < 3; k++) { c[k] += g.out[3*i+k]; f[k] += g.outN[3*i+k] * (g.open[i] / 255) ** 3 } // the exposed crowns decide the best side, not the walls hidden in folds
    parts.push({center: c.map(x => x / t.length), face: f, count: t.length});
  }
  const xs = parts.slice(1, 101).map(p => p.center[0]).filter(x => x > 0);
  MESH = {skin: skin.data, index: new Uint32Array(index), from, tris, rims, parts, g, center: (Math.min(...xs) + Math.max(...xs)) / 2, count: index.length / 3, body: null, made: new Map()};
}

// Underside and walls of a set of triangles. Points keep their number; walls get their own.
function shell(g, tris, rims, region, w, first, index) {
  let o = first; const none = [region, region, region], full = [255, 0, 0], n = new Map(), step = [];
  for (const i of tris) index.push(i);
  for (let e = 0; e < rims.length; e += 2) { const a = rims[e]*3, b = rims[e+1]*3, d = [0,1,2].map(k => g.out[b+k] - g.out[a+k]), t = [0,1,2].map(k => g.inn[a+k] - g.out[a+k]), m = [d[2]*t[1]-d[1]*t[2], d[0]*t[2]-d[2]*t[0], d[1]*t[0]-d[0]*t[1]]; for (const i of [a, b]) { const s = n.get(i) || [0,0,0]; for (let k = 0; k < 3; k++) s[k] += m[k]; n.set(i, s) } }
  const ids = new Map(); for (const [i, m] of n) { unit(m, 0); ids.set(i, o); w.put(o++, g.out, i, g.side[i/3], m, 0, region, 0, 2, 230, none, full); w.put(o++, g.inn, i, g.side[i/3], m, 0, region, 0, 3, 230, none, full) }
  for (let e = 0; e < rims.length; e += 2) { const a = ids.get(rims[e]*3), b = ids.get(rims[e+1]*3); index.push(a, b, a+1, a+1, b, b+1) } return o;
}
function body() { // for a network or a hemisphere; made the first time it is needed
  if (MESH.body) return MESH.body; const {g, tris, rims} = MESH, total = g.open.length, w = writer(total + rims.reduce((s, r) => s + r.length * 2, 0)), index = [], from = [0]; let o = total;
  tris.forEach((t, r) => { for (const i of new Set(t)) w.put(i, g.inn, 3*i, g.side[i], g.innN, 3*i, r, 0, 1, 230, [r, r, r], [255, 0, 0]); o = shell(g, t, rims[r], r, w, o, index); from.push(index.length) });
  return MESH.body = {data: w.data, index: new Uint32Array(index), from};
}
// One region alone fills the screen, so its outline needs more points: two rounds of midpoints pulled towards the curved surface.
function closeUp(region) {
  if (MESH.made.has(region)) return MESH.made.get(region);
  const {g: G, tris, rims} = MESH, ids = new Map(), g = {out: [], outN: [], inn: [], innN: [], open: [], side: []}, id = i => { let j = ids.get(i); if (j === undefined) { ids.set(i, j = ids.size); for (let k = 0; k < 3; k++) for (const x of ["out", "outN", "inn", "innN"]) g[x].push(G[x][3*i+k]); g.open.push(G.open[i]); g.side.push(G.side[i]) } return j };
  let t = tris[region].map(id), rim = rims[region].map(id);
  for (let round = 0; round < 2; round++) {
    const mids = new Map(), middle = (a, b) => { const key = Math.min(a, b) * 1e6 + Math.max(a, b); let m = mids.get(key); if (m !== undefined) return m; m = g.open.length; mids.set(key, m);
      for (const [p, n] of [[g.out, g.outN], [g.inn, g.innN]]) { const half = [0,1,2].map(k => (p[3*b+k] - p[3*a+k]) / 2), da = half.reduce((s, x, k) => s + x * n[3*a+k], 0), db = -half.reduce((s, x, k) => s + x * n[3*b+k], 0); for (let k = 0; k < 3; k++) p.push(p[3*a+k] + half[k] - .375 * (da * n[3*a+k] + db * n[3*b+k])); const s = [0,1,2].map(k => n[3*a+k] + n[3*b+k]); unit(s, 0); n.push(...s) }
      g.open.push((g.open[a] + g.open[b]) / 2); g.side.push(g.side[a]); return m };
    const next = []; for (let i = 0; i < t.length; i += 3) { const [a, b, c] = [t[i], t[i+1], t[i+2]], x = middle(a, b), y = middle(b, c), z = middle(c, a); next.push(a, x, z, x, b, y, z, y, c, x, y, z) } t = next;
    const edge = []; for (let i = 0; i < rim.length; i += 2) { const m = middle(rim[i], rim[i+1]); edge.push(rim[i], m, m, rim[i+1]) } rim = edge;
  }
  const n = g.open.length, w = writer(n * 2 + rim.length * 2), index = [...t], own = [region, region, region], full = [255, 0, 0]; // only its own signal gives it color
  for (let i = 0; i < n; i++) { w.put(i, g.out, 3*i, g.side[i], g.outN, 3*i, region, 255, 0, g.open[i], own, full); w.put(n + i, g.inn, 3*i, g.side[i], g.innN, 3*i, region, 0, 1, 230, own, full) }
  shell(g, t.map(i => i), rim, region, w, n * 2, index); for (let i = t.length; i < 2 * t.length; i++) index[i] += n;
  const made = {data: w.data, index: new Uint32Array(index)}; if (MESH.made.size > 7) MESH.made.delete(MESH.made.keys().next().value); MESH.made.set(region, made); return made;
}

const VERTEX = `#version 300 es
precision highp float;in vec4 p,id;in vec3 n,rs,ws;uniform highp sampler2D t;uniform vec3 X,Y,E,C;uniform vec2 s;uniform float open,mid;
out vec3 v,q0;out float sig,sky,edge,full;flat out float r,kind;
vec2 late(int k,vec3 q){vec4 a=texelFetch(t,ivec2(k,0),0);float d=min(distance(q,a.xyz)*${((LATE - 1) / REACH / PACE).toFixed(3)},${LATE - 1}.),i=min(floor(d),${LATE - 2}.);return vec2(mix(texelFetch(t,ivec2(k,int(i)+1),0).x,texelFetch(t,ivec2(k,int(i)+2),0).x,d-i),a.w);}
void main(){float h=p.w>0.?1.:-1.,a=h*open*1.5708,c=cos(a),d=sin(a);mat2 R=mat2(c,d,-d,c);vec3 q=p.xyz/32767.,m=n;q0=q;q.x-=h*mid;q.xy=R*q.xy;m.xy=R*m.xy;q.x+=h*mix(mid,1.04,open);
r=id.x;edge=id.y/255.;kind=id.z;sky=id.w/127.5;vec3 w=ws/(ws.x+ws.y+ws.z+1e-5);ivec3 k=ivec3(rs);
vec2 u=late(k.x,q0)*w.x+late(k.y,q0)*w.y+late(k.z,q0)*w.z;sig=u.x;full=u.y;
v=vec3(dot(m,X),dot(m,Y),dot(m,E));q-=C;gl_Position=vec4(dot(q,X)*s.x,dot(q,Y)*s.y,-dot(q,E)*.3,1.);}`;
const FRAGMENT = `#version 300 es
precision highp float;in vec3 v,q0;in float sig,sky,edge,full;flat in float r,kind;uniform float ink,px,pick,sel,over,glass,fade,lift,dense;uniform vec3 mark,spot,warm,cool;out vec4 o;
float hash(vec3 p){p=fract(p*.3183+.1)*17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float noise(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);vec2 e=vec2(0.,1.);return mix(mix(mix(hash(i),hash(i+e.yxx),f.x),mix(hash(i+e.xyx),hash(i+e.yyx),f.x),f.y),mix(mix(hash(i+e.xxy),hash(i+e.yxy),f.x),mix(hash(i+e.xyy),hash(i+e.yyy),f.x),f.y),f.z);}
void main(){if(pick>.5){o=vec4(r/255.,0.,0.,1.);return;}
vec3 n=normalize(v);if(kind>.5&&n.z<0.)n=-n;float z=max(n.z,0.);
if(glass>1.5){o=vec4(spot*(.6+.4*z),1.);return;}if(glass>.5){o=vec4(mark,1.)*(pow(1.-z,2.2)*.5+.035)*fade;return;}
vec3 L=normalize(vec3(-.5,.62,.6)),H=normalize(L+vec3(0.,0.,1.)),c;float l=max((dot(n,L)+.25)/1.25,0.),cave=mix(smoothstep(.12,.72,sky),.55+.45*smoothstep(.1,.6,sky),lift),grain=noise(q0*95.)*.6+noise(q0*210.)*.4;
float near=edge/max(fwidth(edge),1e-5)/px,hover=float(abs(r-over)<.5&&over>.5),a=(sig>0.?smoothstep(.42,.92,sig):smoothstep(.5,1.,-sig)*.6)*full,spec=max(dot(n,H),0.),depth=smoothstep(.55,1.,kind-2.);vec3 hue=sig>0.?warm:cool;
if(ink<.5){
if(kind>.5){vec3 b=kind<1.5?vec3(.62,.54,.47):mix(vec3(.70,.60,.52),hue*.7,a*(1.-depth));c=b*(.25+.8*l)*(.92+.16*grain);}
else{ // light and shadow show only the shape, color only the signal: the color is painted on, and only the crest of the wave glows a little
vec3 skin=mix(vec3(.36,.215,.19),vec3(.80,.69,.62),cave)*(.96+.08*grain);skin=mix(skin,hue*mix(.42,1.,cave),a*.86);
c=skin*(.16+.92*l)*mix(.30,1.08,cave)*mix(.5,1.,smoothstep(.0,.5,z));c+=pow(spec,14.)*.035*cave+(sig>0.?warm*a*a*.22*mix(.3,1.,cave):vec3(0.));c=mix(vec3(dot(c,vec3(.3,.59,.11)))*vec3(.42,.5,.52),c,full);}
c=mix(c,c*1.22+.05,hover);
}else{
vec3 dark=vec3(.08,.137,.23),paper=vec3(.955,.935,.89);float tone=clamp((.58-l)*1.2,0.,1.)+(1.-cave)*.62,y=(q0.y*88.+q0.z*18.)*dense,f=abs(fract(y)-.5)/fwidth(y)/px;
if(kind>.5){c=kind<1.5?paper*.97:mix(paper,hue,a*(.65-.6*depth));c=mix(c*(.75+.3*l),dark,(1.-smoothstep(tone*1.2-.3,tone*1.2+.5,f))*.5);}
else{c=mix(paper,hue,a*.85)*(.70+.36*l)*mix(.62,1.03,cave)*(.97+.06*grain);c=mix(c,dark,(1.-smoothstep(tone*1.35-.4,tone*1.35+.4,f))*smoothstep(.06,.3,tone)*.6);c=mix(mix(c,vec3(.86,.89,.92),.62),c,full);}
c=mix(c,dark,(1.-smoothstep(.10,.28,n.z))*.85*mix(.45,1.,full));c=mix(c,c*1.06+.05,hover);}
if(kind<.5&&((over>.5&&abs(r-over)<.5)||(sel>.5&&abs(r-sel)<.5)))c=mix(c,mark,1.-smoothstep(1.4,2.4,near));
o=vec4(c,1.);}`;
const LINE = [`#version 300 es
in vec4 p;out float t;void main(){t=p.w;gl_Position=vec4(p.xyz,1.);}`, `#version 300 es
precision highp float;in float t;uniform vec3 mark;out vec4 o;void main(){o=vec4(mark,1.);}`];

// Where the brain is turned and what it is looking at. Brains side by side share one, so they move together.
class View {
  constructor() { this.set = null; this.reset() }
  reset() { const [y, p] = HOME[document.documentElement.dataset.theme]; Object.assign(this, {yaw: y, pitch: p, open: 0, zoom: 1, x: 0, y: 0, z: 0, span: 1, tall: 1.24, rest: 1, goal: null, spin: [0, 0], turned: false}) }
  copy(v) { for (const k of ["yaw", "pitch", "open", "zoom", "x", "y", "z", "span", "tall", "rest", "turned"]) this[k] = v[k] }
  aim(goal) { this.turned = true; this.spin = [0, 0]; if (goal.yaw !== undefined) goal.yaw = near(this.yaw, goal.yaw); this.goal = {...this.goal, ...goal} }
  go(name) { const [yaw, pitch] = SIDES[name]; this.aim({yaw, pitch, open: name === "inside" ? 1 : 0}) }
  // Turns until this spot faces the viewer; spots between the two halves need the brain open.
  face([x, y, z]) { if (Math.abs(x) < .13) return this.go("inside"); this.aim({yaw: Math.atan2(y, x * 2.2), pitch: Math.max(-.9, Math.min(1.2, Math.atan2(z, Math.hypot(x * 2.2, y)))), open: 0}) }
  // Takes a set of regions out of the brain and turns it to its best side; null puts it back.
  look(set) {
    if (!set) { if (this.set) this.aim({x: 0, y: 0, z: 0, span: 1, tall: 1.24, rest: 1, zoom: 1}); this.set = null; return }
    const c = [0,0,0], f = [0,0,0], {g, parts, tris} = MESH; let n = 0, R = 0; for (const r of set) { const p = parts[r]; n += p.count; for (let k = 0; k < 3; k++) { c[k] += p.center[k] * p.count; f[k] += p.face[k] } } for (let k = 0; k < 3; k++) c[k] /= n;
    for (const r of set) for (const i of tris[r]) R = Math.max(R, Math.hypot(g.out[3*i] - c[0], g.out[3*i+1] - c[1], g.out[3*i+2] - c[2]));
    const l = Math.hypot(...f); if (l / n < .02) { f[0] = -1; f[1] = 0; f[2] = .1 } const flat = Math.hypot(f[0], f[1]); this.set = set;
    this.aim({x: c[0], y: c[1], z: c[2], span: R, tall: 1, rest: 0, zoom: 1, open: 0, yaw: flat / Math.hypot(...f) < .2 ? Math.PI : Math.atan2(f[1], f[0]), pitch: Math.max(-1.2, Math.min(1.2, Math.atan2(f[2], flat)))});
  }
  size(k) { this.goal = {...this.goal, zoom: Math.min(4, Math.max(.7, (this.goal?.zoom || this.zoom) * k))} }
  // Moves a little towards the goal; true while something is still moving.
  move(dt, jump) {
    if (this.goal) { const k = jump ? 1 : 1 - Math.exp(-dt * 6); let left = 0; for (const n in this.goal) { this[n] += (this.goal[n] - this[n]) * k; left += Math.abs(this.goal[n] - this[n]) } if (left < .004) { Object.assign(this, this.goal); this.goal = null } return true }
    if (Math.hypot(...this.spin) > .02 && !jump) { this.turn(this.spin[0] * dt, this.spin[1] * dt); const k = Math.exp(-dt * 3.5); this.spin = this.spin.map(x => x * k); return true } return false;
  }
  turn(a, b) { this.turned = true; this.yaw -= a; this.pitch = Math.min(1.5, Math.max(-1.5, this.pitch + b)); if (this.goal) { delete this.goal.yaw; delete this.goal.pitch } }
  axes() { const cy = Math.cos(this.yaw), sy = Math.sin(this.yaw), cp = Math.cos(this.pitch), sp = Math.sin(this.pitch); return [[-sy, cy, 0], [-sp*cy, -sp*sy, cp], [cp*cy, cp*sy, sp]] }
}

class Brain {
  // on: {pick(region or 0), hover(region or 0, brain, x, y), wake()}
  constructor(box, view, on) {
    this.box = box; this.view = view; this.on = on; this.map = box.querySelector(".map"); const c = this.canvas = document.createElement("canvas"); c.tabIndex = 0; c.setAttribute("role", "img"); box.prepend(c); this.values = null; this.state = {sel: 0, over: 0, full: null, links: []};
    const gl = this.gl = c.getContext("webgl2", {antialias: true}); if (!gl) { box.hidden = true; return }
    const program = (a, b) => { const g = gl.createProgram(); for (const [k, x] of [[gl.VERTEX_SHADER, a], [gl.FRAGMENT_SHADER, b]]) { const h = gl.createShader(k); gl.shaderSource(h, x); gl.compileShader(h); gl.attachShader(g, h) } gl.linkProgram(g); if (!gl.getProgramParameter(g, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(g) + gl.getAttachedShaders(g).map(h => gl.getShaderInfoLog(h)).join("") || "WebGL"); return g };
    try { this.main = program(VERTEX, FRAGMENT); this.line = program(...LINE) } catch (e) { console.error(e); this.gl = null; box.hidden = true; return }
    this.skin = this.load(MESH.skin, MESH.index); this.shell = this.close = null;
    this.thin = gl.createVertexArray(); gl.bindVertexArray(this.thin); this.arcs = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.arcs); { const i = gl.getAttribLocation(this.line, "p"); gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 4, gl.FLOAT, false, 16, 0) }
    this.colors = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, this.colors); for (const k of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, k, gl.NEAREST);
    // One pixel is enough to ask which region is under the pointer.
    this.spot = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, this.spot); for (const [kind, format] of [[gl.COLOR_ATTACHMENT0, gl.RGBA8], [gl.DEPTH_ATTACHMENT, gl.DEPTH_COMPONENT16]]) { const b = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, b); gl.renderbufferStorage(gl.RENDERBUFFER, format, 1, 1); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, kind, gl.RENDERBUFFER, b) } gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    this.at = Object.fromEntries(["X", "Y", "E", "C", "s", "ink", "px", "open", "mid", "pick", "sel", "over", "mark", "spot", "warm", "cool", "glass", "fade", "lift", "dense"].map(n => [n, gl.getUniformLocation(this.main, n)])); this.lineMark = gl.getUniformLocation(this.line, "mark"); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL);
    this.input(); new ResizeObserver(() => this.draw()).observe(box);
  }
  input() {
    const c = this.canvas, view = this.view, on = this.on, down = new Map(); let far = 0, gap = 0; const spot = e => { const b = c.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top] };
    c.onpointerdown = e => { down.set(e.pointerId, [e.clientX, e.clientY, e.timeStamp]); if (down.size === 1) far = 0; gap = 0; view.spin = [0, 0]; c.setPointerCapture(e.pointerId) };
    c.onpointercancel = e => down.delete(e.pointerId);
    c.onpointerup = e => { const p = down.get(e.pointerId), one = down.size === 1; down.delete(e.pointerId); if (p && one && far < 6) on.pick(this.find(...spot(e))); else if (p && e.timeStamp - p[2] > 80) view.spin = [0, 0]; on.wake() };
    c.onpointermove = e => {
      const p = down.get(e.pointerId); if (!p) { const [x, y] = spot(e); on.hover(this.find(x, y), this, x, y); return }
      const dx = e.clientX - p[0], dy = e.pointerType === "touch" && !view.set ? 0 : e.clientY - p[1], dt = Math.max(e.timeStamp - p[2], 8) / 1000; far += Math.hypot(dx, dy); if (far >= 6 || down.size > 1) down.set(e.pointerId, [e.clientX, e.clientY, e.timeStamp]);
      if (down.size > 1) { far = 9; const [a, b] = [...down.values()], g = Math.hypot(a[0] - b[0], a[1] - b[1]); if (gap && g) view.size(g / gap); gap = g; on.wake(); return }
      if (far < 6) return; on.hover(0, this); view.turn(dx * .008, dy * .008); view.spin = [dx * .008 / dt, dy * .008 / dt].map(v => Math.max(-6, Math.min(6, v))); on.wake() };
    c.onpointerleave = () => { if (!down.size) on.hover(0, this) };
    c.onkeydown = e => { const k = {ArrowLeft: [-.12, 0], ArrowRight: [.12, 0], ArrowUp: [0, -.12], ArrowDown: [0, .12]}[e.key]; if (k) view.turn(...k); else if (e.key === "+" || e.key === "=") view.size(1.2); else if (e.key === "-") view.size(1 / 1.2); else return; e.preventDefault(); on.wake() };
  }
  load(data, index, old) {
    const gl = this.gl, m = old || {vao: gl.createVertexArray(), data: gl.createBuffer(), index: gl.createBuffer()}; gl.bindVertexArray(m.vao); gl.bindBuffer(gl.ARRAY_BUFFER, m.data); gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, m.index); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, index, gl.STATIC_DRAW); m.count = index.length;
    for (const [name, size, kind, norm, at] of [["p", 4, gl.SHORT, false, 0], ["n", 3, gl.BYTE, true, 8], ["id", 4, gl.UNSIGNED_BYTE, false, 12], ["rs", 3, gl.UNSIGNED_BYTE, false, 16], ["ws", 3, gl.UNSIGNED_BYTE, true, 20]]) { const i = gl.getAttribLocation(this.main, name); gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, size, kind, norm, STRIDE, at) } gl.bindVertexArray(null); return m;
  }
  range(mesh, from, list) { const gl = this.gl; gl.bindVertexArray(mesh.vao); for (const r of list) if (from[r+1] > from[r]) gl.drawElements(gl.TRIANGLES, from[r+1] - from[r], gl.UNSIGNED_INT, from[r] * 4) }
  whole(mesh) { const gl = this.gl; gl.bindVertexArray(mesh.vao); gl.drawElements(gl.TRIANGLES, mesh.count, gl.UNSIGNED_INT, 0) }
  get theme() { return document.documentElement.dataset.theme }
  tall(most) { return most - (most - 1) * Math.sin(this.view.pitch) ** 2 } // seen from above or below, its length needs the height
  scale(w, h) { const v = this.view; return .475 * Math.min(w, h * this.tall(v.tall)) * (1 - .52 * v.open) * v.zoom / v.span }
  // Same move as the vertex shader: opening turns each half so that its inner side faces the viewer.
  shift([x, y, z]) { const h = x < 0 ? -1 : 1, v = this.view, o = v.open, a = h * o * 1.5708, c = Math.cos(a), s = Math.sin(a), q = x - h * MESH.center; return [c*q - s*y + h * (MESH.center * (1 - o) + 1.04 * o) - v.x, s*q + c*y - v.y, z - v.z] }
  place(p) { const [X, Y, E] = this.view.axes(), q = this.shift(p), w = this.box.clientWidth, h = this.box.clientHeight, s = this.scale(w, h); return [w/2 + dot(X, q)*s, h/2 - dot(Y, q)*s, dot(E, q)] }
  setup(w, h, s = this.scale(w, h), v = this.view) { const gl = this.gl, [X, Y, E] = this.view.axes(), at = this.at; gl.useProgram(this.main); gl.uniform3fv(at.X, X); gl.uniform3fv(at.Y, Y); gl.uniform3fv(at.E, E); gl.uniform3f(at.C, v.x, v.y, v.z); gl.uniform2f(at.s, 2*s/w, 2*s/h); gl.uniform1f(at.open, v.open); gl.uniform1f(at.mid, MESH.center); gl.uniform1f(at.pick, 0); gl.uniform1f(at.glass, 0) }
  find(x, y) {
    const gl = this.gl, w = this.canvas.clientWidth, h = this.canvas.clientHeight; if (!gl || !w || this.view.set) return 0; const out = new Uint8Array(4);
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.spot); gl.viewport(-Math.floor(x), -Math.floor(h - y), w, h); gl.disable(gl.BLEND); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); this.setup(w, h); gl.uniform1f(this.at.pick, 1); this.whole(this.skin);
    gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, out); gl.bindFramebuffer(gl.FRAMEBUFFER, null); return out[0] === RIGHT_WALL ? 0 : out[0];
  }
  draw(values = this.values) {
    this.values = values; const gl = this.gl, c = this.canvas; if (!gl || !values || !c.clientWidth) return; const {sel, over, full, links} = this.state, v = this.view, set = v.set, light = this.theme === "light", at = this.at;
    const dpr = Math.min(devicePixelRatio || 1, 2), w = Math.round(c.clientWidth * dpr), h = Math.round(c.clientHeight * dpr); if (c.width !== w || c.height !== h) { c.width = w; c.height = h } c.style.touchAction = set ? "none" : "";
    const [warm, cool] = HUES[this.theme], px = new Float32Array(SLOTS * (LATE + 1) * 4);
    for (let r = 0; r < SLOTS; r++) { const real = r > LEFT_WALL && r < RIGHT_WALL; if (real) px.set(MESH.spots[r-1], r * 4); px[r*4+3] = !full || full.has(r) ? 1 : 0; if (real) for (let k = 0; k < LATE; k++) px[(SLOTS * (k + 1) + r) * 4] = Math.max(-1, Math.min(1, values[k * 100 + r - 1])) }
    const mark = light ? [.08, .137, .23] : [1, .92, .8]; gl.bindTexture(gl.TEXTURE_2D, this.colors); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, SLOTS, LATE + 1, 0, gl.RGBA, gl.FLOAT, px); gl.viewport(0, 0, w, h); gl.disable(gl.BLEND); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); this.setup(w, h);
    const s = this.scale(w, h) / dpr; gl.uniform1f(at.ink, light ? 1 : 0); gl.uniform1f(at.px, dpr); gl.uniform1f(at.sel, set ? 0 : sel); gl.uniform1f(at.over, set ? 0 : over); gl.uniform3fv(at.mark, mark); gl.uniform3fv(at.warm, warm); gl.uniform3fv(at.cool, cool); gl.uniform3fv(at.spot, light ? [.72, .2, .11] : [1, .7, .43]); gl.uniform1f(at.lift, set ? 1 - v.rest : 0); gl.uniform1f(at.dense, 2 ** Math.round(Math.log2(Math.max(.25, s / 330)))); gl.uniform1f(at.fade, 1);
    if (!set) { this.whole(this.skin); if (links.length) this.arc(links, w, h, dpr, mark); return }
    if (set.length === 1) { if (this.close?.region !== set[0]) { const m = closeUp(set[0]); this.close = this.load(m.data, m.index, this.close); this.close.region = set[0] } this.whole(this.close) }
    else { if (!this.shell) this.shell = this.load(body().data, body().index); this.range(this.shell, body().from, set.filter(r => r % RIGHT_WALL)); this.range(this.skin, MESH.from, set) }
    const rest = [...Array(SLOTS).keys()].filter(r => !set.includes(r)); if (v.rest > .01) this.glass(rest, v.rest);
    if (this.map?.clientWidth) this.locate(set, rest, w / c.clientWidth);
  }
  // Only the outline of these regions: depth first, then color on the nearest layer.
  glass(list, fade) { const gl = this.gl; gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.colorMask(false, false, false, false); this.range(this.skin, MESH.from, list); gl.colorMask(true, true, true, true); gl.uniform1f(this.at.glass, 1); gl.uniform1f(this.at.fade, fade); this.range(this.skin, MESH.from, list); gl.disable(gl.BLEND) }
  // Small brain in the corner that shows where the part belongs. It turns together with the part.
  locate(set, rest, dpr) {
    const gl = this.gl, m = this.map, w = m.clientWidth * dpr, h = m.clientHeight * dpr, x = m.offsetLeft * dpr, y = this.canvas.height - (m.offsetTop + m.clientHeight) * dpr; gl.viewport(x, y, w, h); gl.enable(gl.SCISSOR_TEST); gl.scissor(x, y, w, h); gl.clear(gl.DEPTH_BUFFER_BIT);
    this.setup(w, h, Math.min(w, h * this.tall(1.24)) * .48, {x: 0, y: 0, z: 0, open: 0}); gl.uniform1f(this.at.glass, 2); this.range(this.skin, MESH.from, set.filter(r => r % RIGHT_WALL)); this.glass(rest, 1.4); gl.disable(gl.SCISSOR_TEST);
  }
  // Curves above the surface from the chosen region to others, thicker for the first ones.
  arc(links, w, h, dpr, mark) {
    const gl = this.gl, [X, Y, E] = this.view.axes(), s = this.scale(w, h), o = this.view.open, out = [], flat = p => [dot(p, X) * s, dot(p, Y) * s, -dot(p, E) * .3];
    const tri = (...v) => v.forEach(([x, y, z]) => out.push(2*x/w, 2*y/h, z, 0));
    links.forEach(([from, to], rank) => {
      const a = this.shift(from), b = this.shift(to), far = Math.hypot(a[0]-b[0], a[1]-b[1], a[2]-b[2]), line = [], wide = (2.6 - rank * .3) * dpr;
      for (let i = 0; i <= 28; i++) { const t = i / 28, p = a.map((x, k) => x + (b[k] - x) * t), l = Math.hypot(...p) || 1, up = .035 + Math.sin(Math.PI * t) * (.1 + far * .3), r = Math.hypot(...a) * (1 - t) + Math.hypot(...b) * t; line.push(flat(p.map((x, k) => (x / l * (r + up)) * (1 - o) + (x + E[k] * up) * o))) }
      for (let i = 0; i < 28; i++) { const [p, q] = [line[i], line[i+1]], l = Math.hypot(q[0]-p[0], q[1]-p[1]) || 1, nx = -(q[1]-p[1]) / l * wide / 2, ny = (q[0]-p[0]) / l * wide / 2, A = [p[0]+nx, p[1]+ny, p[2]], B = [p[0]-nx, p[1]-ny, p[2]], C = [q[0]+nx, q[1]+ny, q[2]], G = [q[0]-nx, q[1]-ny, q[2]]; tri(A, B, C, C, B, G) }
      const end = line[28], R = 4.5 * dpr; for (let i = 0; i < 16; i++) { const a = i / 8 * Math.PI, b = (i + 1) / 8 * Math.PI; tri([end[0], end[1], end[2] - .02], [end[0] + Math.cos(a)*R, end[1] + Math.sin(a)*R, end[2] - .02], [end[0] + Math.cos(b)*R, end[1] + Math.sin(b)*R, end[2] - .02]) }
    });
    gl.useProgram(this.line); gl.bindVertexArray(this.thin); gl.bindBuffer(gl.ARRAY_BUFFER, this.arcs); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(out), gl.STREAM_DRAW); gl.uniform3fv(this.lineMark, mark); gl.drawArrays(gl.TRIANGLES, 0, out.length / 4);
  }
}
