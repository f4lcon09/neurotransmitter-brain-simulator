// 3D brain without libraries (WebGL 2). Two looks: lit in the dark theme, engraved in the light one.
const RAMP = {dark: [[16,84,94],[44,138,140],[128,112,104],[238,150,92],[255,226,184]], light: [[38,84,152],[142,174,206],[240,240,235],[226,152,130],[186,50,30]]};
const GRAY = {dark: [38,58,62], light: [205,210,213]}, HOME = {dark: [Math.PI * .72, .32], light: [Math.PI, .12]};
const SIDES = {left: [Math.PI, .05], right: [0, .05], top: [-Math.PI / 2, 1.45], front: [Math.PI / 2, .05], back: [-Math.PI / 2, .05], inside: [-Math.PI / 2, .05]};
let MESH = null;

// One step of Loop subdivision: four triangles from each one, with rounder folds.
function subdivide(P, D, F, nv) {
  const nf = F.length / 3, edges = new Map(), mid = new Uint32Array(nf * 3), ends = [];
  for (let t = 0; t < nf; t++) for (let j = 0; j < 3; j++) {
    const a = F[3*t+j], b = F[3*t+(j+1)%3], c = F[3*t+(j+2)%3], key = Math.min(a, b) * nv + Math.max(a, b); let e = edges.get(key);
    if (e === undefined) { e = ends.length; edges.set(key, e); ends.push([a, b, c, c]) } else ends[e][3] = c; mid[3*t+j] = nv + e;
  }
  const n = nv + ends.length, Q = new Float32Array(n * 3), E = new Float32Array(n), sum = new Float32Array(nv * 3), count = new Uint8Array(nv);
  for (const [a, b] of ends) { count[a]++; count[b]++; for (let k = 0; k < 3; k++) { sum[3*a+k] += P[3*b+k]; sum[3*b+k] += P[3*a+k] } }
  for (let i = 0; i < nv; i++) { const w = count[i] === 3 ? 3/16 : 3 / (8 * count[i]); E[i] = D[i]; for (let k = 0; k < 3; k++) Q[3*i+k] = P[3*i+k] * (1 - count[i] * w) + sum[3*i+k] * w }
  ends.forEach(([a, b, c, d], e) => { const i = nv + e; E[i] = (D[a] + D[b]) / 2; for (let k = 0; k < 3; k++) Q[3*i+k] = .375 * (P[3*a+k] + P[3*b+k]) + .125 * (P[3*c+k] + P[3*d+k]) });
  return [Q, E, mid, n];
}

function readMesh(buffer, fine) {
  const [nv, nf] = new Uint32Array(buffer, 0, 2), I = new Int16Array(buffer, 8, nv * 3), F = new Uint16Array(buffer, 8 + nv * 6, nf * 3);
  const L = new Uint8Array(buffer, 8 + nv * 6 + nf * 6, nf * 3), W = new Uint8Array(buffer, 8 + nv * 6 + nf * 9, nf * 9);
  let P = Float32Array.from(I, x => x / 32767);
  const normals = (P, F, n) => {
    const N = new Float32Array(n * 3);
    for (let t = 0; t < F.length; t += 3) {
      const a = F[t]*3, b = F[t+1]*3, c = F[t+2]*3, ux = P[b]-P[a], uy = P[b+1]-P[a+1], uz = P[b+2]-P[a+2], vx = P[c]-P[a], vy = P[c+1]-P[a+1], vz = P[c+2]-P[a+2], x = uy*vz-uz*vy, y = uz*vx-ux*vz, z = ux*vy-uy*vx;
      for (const i of [a, b, c]) { N[i] += x; N[i+1] += y; N[i+2] += z }
    }
    for (let i = 0; i < n * 3; i += 3) { const l = Math.hypot(N[i], N[i+1], N[i+2]) || 1; N[i] /= l; N[i+1] /= l; N[i+2] /= l } return N;
  };
  // How deep each point sits in a fold: its distance to a smoothed copy of the surface. Used only for shading.
  let S = P; for (let r = 0; r < 14; r++) { const T = new Float32Array(nv * 3), c = new Uint8Array(nv); for (let t = 0; t < nf * 3; t += 3) for (let j = 0; j < 3; j++) { const a = F[t+j], b = F[t+(j+1)%3]; c[a]++; for (let k = 0; k < 3; k++) T[3*a+k] += S[3*b+k] } for (let i = 0; i < nv; i++) for (let k = 0; k < 3; k++) T[3*i+k] = (T[3*i+k] / c[i] + S[3*i+k]) / 2; S = T }
  let N = normals(P, F, nv), D = new Float32Array(nv); for (let i = 0; i < nv; i++) { let d = 0; for (let k = 0; k < 3; k++) d += N[3*i+k] * (P[3*i+k] - S[3*i+k]); D[i] = Math.max(-1, Math.min(1, d * 28)) }
  const half = nv / 2; let low = 9, high = -9; for (let i = half; i < nv; i++) { low = Math.min(low, P[3*i]); high = Math.max(high, P[3*i]) }
  let mid = null, n = nv; if (fine) { [P, D, mid, n] = subdivide(P, D, F, nv); const all = new Uint32Array(nf * 12); for (let t = 0; t < nf; t++) { const [a, b, c] = [F[3*t], F[3*t+1], F[3*t+2]], [x, y, z] = [mid[3*t], mid[3*t+1], mid[3*t+2]]; all.set([a, x, z, x, b, y, z, y, c, x, y, z], t * 12) } N = normals(P, all, n) }
  // 20 bytes per corner: position + side, normal + depth, 3 candidate regions, their weights.
  const parts = fine ? [[0,3,5],[3,1,4],[5,4,2],[3,4,5]] : [[0,1,2]], total = nf * parts.length * 3, out = new ArrayBuffer(total * 20), i16 = new Int16Array(out), i8 = new Int8Array(out), u8 = new Uint8Array(out); let o = 0;
  for (let t = 0; t < nf; t++) {
    const v = [F[3*t], F[3*t+1], F[3*t+2]], w = [0, 1, 2].map(j => [0, 1, 2].map(k => W[9*t+3*k+j])); if (fine) { v.push(mid[3*t], mid[3*t+1], mid[3*t+2]); for (const [a, b] of [[0,1],[1,2],[2,0]]) w.push(w[a].map((x, k) => (x + w[b][k]) / 2)) }
    const side = F[3*t] < half ? -1 : 1;
    for (const part of parts) for (const j of part) { const i = v[j] * 3, a = o * 10, b = o * 20; for (let k = 0; k < 3; k++) { i16[a+k] = P[i+k] * 32767; i8[b+8+k] = N[i+k] * 127; u8[b+12+k] = L[3*t+k]; u8[b+16+k] = w[j][k] } i16[a+3] = side; i8[b+11] = D[v[j]] * 127; o++ }
  }
  MESH = {data: out, count: total, center: (low + high) / 2};
}

const VERTEX = `#version 300 es
in vec4 p,n;in vec3 c,w;uniform vec3 X,Y,E;uniform vec2 s;uniform float open,mid;out vec3 v,u;out float d;flat out vec3 r;
void main(){float h=p.w>0.?1.:-1.,a=h*open*1.5708,C=cos(a),S=sin(a);mat2 R=mat2(C,S,-S,C);vec3 q=p.xyz/32767.,m=n.xyz;q.x-=h*mid;q.xy=R*q.xy;m.xy=R*m.xy;q.x+=h*mix(mid,1.04,open);
u=w;r=c;d=n.w;v=vec3(dot(m,X),dot(m,Y),dot(m,E));gl_Position=vec4(dot(q,X)*s.x,dot(q,Y)*s.y,-dot(q,E)*.3,1.);}`;
const FRAGMENT = `#version 300 es
precision highp float;in vec3 v,u;in float d;flat in vec3 r;uniform sampler2D c;uniform float ink,px,pick,sel,over;uniform vec3 mark;out vec4 o;
void main(){vec3 n=normalize(v);if(n.z<0.)n=-n;float a=max(u.x,max(u.y,u.z)),m=min(u.x,min(u.y,u.z)),b=u.x+u.y+u.z-a-m;
float k=u.x==a?r.x:u.y==a?r.y:r.z,k2=u.x==a?(u.y>=u.z?r.y:r.z):u.y==a?(u.x>=u.z?r.x:r.z):(u.x>=u.y?r.x:r.y);
if(pick>.5){o=vec4(k/255.,0.,0.,1.);return;}
vec3 g=pow(max(u,0.),vec3(6.));g/=max(g.x+g.y+g.z,1e-6);vec4 q4=texelFetch(c,ivec2(int(r.x+.5),0),0)*g.x+texelFetch(c,ivec2(int(r.y+.5),0),0)*g.y+texelFetch(c,ivec2(int(r.z+.5),0),0)*g.z;
vec3 q=q4.rgb;float full=q4.a,e=a-b,near=e/max(fwidth(e),1e-5)/px,line=1.-smoothstep(.35,1.25,near),cave=smoothstep(-.75,.45,d);
vec3 L=normalize(vec3(-.45,.62,.64));float l=max((dot(n,L)+.22)/1.22,0.),chosen=float(abs(k-sel)<.5&&sel>.5),hover=float(abs(k-over)<.5&&over>.5);
if(ink>.5){q=mix(vec3(.875,.892,.905),q,full);q*=.66+.4*l;q*=mix(.7,1.04,cave);q=mix(q,vec3(1.),.16*hover+.1*chosen);
float tone=clamp((.62-l)*1.25,0.,1.)+(1.-cave)*.34;vec2 f=gl_FragCoord.xy/px;float w1=abs(fract((f.x+f.y)/5.2)-.5)*2.,w2=abs(fract((f.x-f.y)/5.2)-.5)*2.;
float h=smoothstep(1.-tone*.62-.12,1.-tone*.62+.12,w1)*step(.04,tone);h=max(h,smoothstep(.12,-.12,w2-(tone-.62)*.9)*step(.62,tone));
vec3 dark=vec3(.08,.137,.23);q=mix(q,dark,h*.42*mix(.5,1.,full));q=mix(q,dark,max(line*.62,1.-smoothstep(.12,.26,n.z)));}
else{float y=dot(q,vec3(.3,.59,.11));q=mix(vec3(.1,.16,.17)+y*vec3(.16,.2,.2),q,full);vec3 H=normalize(L+vec3(0.,0.,1.));float gloss=pow(max(dot(n,H),0.),42.)*.2+pow(max(dot(n,H),0.),9.)*.07;
float fill=max(dot(n,normalize(vec3(.8,-.3,.45))),0.);vec3 z=q*(.12+.98*l)*mix(.36,1.1,cave)+q*vec3(.45,.75,.8)*fill*.22;
z+=gloss*mix(.3,1.,cave)*mix(.35,1.,full)*vec3(1.,.95,.88);z+=pow(1.-n.z,2.6)*vec3(1.,.66,.42)*.34*mix(.4,1.,full);q=mix(z,z*.62,line*.5);q=mix(q,q*1.25+.05,max(hover,chosen*.7));}
if(sel>.5&&(abs(k-sel)<.5||abs(k2-sel)<.5))q=mix(q,mark,1.-smoothstep(1.6,2.5,near));
o=vec4(q,1.);}`;
const LINE = [`#version 300 es
in vec4 p;out float t;void main(){t=p.w;gl_Position=vec4(p.xyz,1.);}`, `#version 300 es
precision highp float;in float t;uniform vec3 mark;out vec4 o;void main(){o=vec4(mark,1.);}`];

// Where the brain is turned. Brains side by side share one, so they move together.
class View {
  constructor() { this.reset() }
  reset() { const [y, p] = HOME[document.documentElement.dataset.theme]; Object.assign(this, {yaw: y, pitch: p, open: 0, zoom: 1, goal: null, spin: [0, 0], turned: false}) }
  go(name) { const [y, p] = SIDES[name], turn = y - this.yaw; this.turned = true; this.spin = [0, 0]; this.goal = {yaw: this.yaw + Math.atan2(Math.sin(turn), Math.cos(turn)), pitch: p, open: name === "inside" ? 1 : 0, zoom: this.zoom} }
  // Turns until this spot faces the viewer; spots between the two halves need the brain open.
  face([x, y, z]) { if (Math.abs(x) < .13) return this.go("inside"); this.go("left"); const turn = Math.atan2(y, x * 2.2) - this.yaw; this.goal.yaw = this.yaw + Math.atan2(Math.sin(turn), Math.cos(turn)); this.goal.pitch = Math.max(-.9, Math.min(1.2, Math.atan2(z, Math.hypot(x * 2.2, y)))) }
  size(k) { this.goal = {yaw: this.yaw, pitch: this.pitch, open: this.open, ...this.goal, zoom: Math.min(2.6, Math.max(.8, (this.goal?.zoom || this.zoom) * k))} }
  // Moves a little towards the goal; true while something is still moving.
  move(dt, jump) {
    if (this.goal) { const k = jump ? 1 : 1 - Math.exp(-dt * 7); let left = 0; for (const n in this.goal) { this[n] += (this.goal[n] - this[n]) * k; left += Math.abs(this.goal[n] - this[n]) } if (left < .004) { Object.assign(this, this.goal); this.goal = null } return true }
    if (Math.hypot(...this.spin) > .02 && !jump) { this.turn(this.spin[0] * dt, this.spin[1] * dt); const k = Math.exp(-dt * 3.5); this.spin = this.spin.map(x => x * k); return true } return false;
  }
  turn(a, b) { this.turned = true; this.yaw -= a; this.pitch = Math.min(1.5, Math.max(-1.5, this.pitch + b)) }
  axes() { const cy = Math.cos(this.yaw), sy = Math.sin(this.yaw), cp = Math.cos(this.pitch), sp = Math.sin(this.pitch); return [[-sy, cy, 0], [-sp*cy, -sp*sy, cp], [cp*cy, cp*sy, sp]] }
}

class Brain {
  // on: {pick(region or 0), hover(region or 0, brain, x, y), wake()}
  constructor(box, view, on) {
    this.box = box; this.view = view; this.on = on; const c = this.canvas = document.createElement("canvas"); c.tabIndex = 0; c.setAttribute("role", "img"); box.prepend(c); this.values = null; this.state = {sel: 0, over: 0, full: null, links: []};
    const gl = this.gl = c.getContext("webgl2", {antialias: true}); if (!gl) { box.hidden = true; return }
    const program = (a, b) => { const g = gl.createProgram(); for (const [k, x] of [[gl.VERTEX_SHADER, a], [gl.FRAGMENT_SHADER, b]]) { const h = gl.createShader(k); gl.shaderSource(h, x); gl.compileShader(h); gl.attachShader(g, h) } gl.linkProgram(g); if (!gl.getProgramParameter(g, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(g) || "WebGL"); return g };
    try { this.main = program(VERTEX, FRAGMENT); this.line = program(...LINE) } catch (e) { console.error(e); this.gl = null; box.hidden = true; return }
    this.solid = gl.createVertexArray(); gl.bindVertexArray(this.solid); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, MESH.data, gl.STATIC_DRAW);
    for (const [name, size, kind, norm, at] of [["p", 4, gl.SHORT, false, 0], ["n", 4, gl.BYTE, true, 8], ["c", 3, gl.UNSIGNED_BYTE, false, 12], ["w", 3, gl.UNSIGNED_BYTE, true, 16]]) { const i = gl.getAttribLocation(this.main, name); gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, size, kind, norm, 20, at) }
    this.thin = gl.createVertexArray(); gl.bindVertexArray(this.thin); this.arcs = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.arcs); { const i = gl.getAttribLocation(this.line, "p"); gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 4, gl.FLOAT, false, 16, 0) }
    this.colors = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, this.colors); for (const k of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, k, gl.NEAREST);
    // One pixel is enough to ask which region is under the pointer.
    this.spot = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, this.spot); for (const [kind, format] of [[gl.COLOR_ATTACHMENT0, gl.RGBA8], [gl.DEPTH_ATTACHMENT, gl.DEPTH_COMPONENT16]]) { const b = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, b); gl.renderbufferStorage(gl.RENDERBUFFER, format, 1, 1); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, kind, gl.RENDERBUFFER, b) } gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    this.at = Object.fromEntries(["X", "Y", "E", "s", "ink", "px", "open", "mid", "pick", "sel", "over", "mark"].map(n => [n, gl.getUniformLocation(this.main, n)])); this.lineMark = gl.getUniformLocation(this.line, "mark"); gl.enable(gl.DEPTH_TEST);
    let drag = null, far = 0; const spot = e => { const b = c.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top] };
    c.onpointerdown = e => { drag = [e.clientX, e.clientY, e.timeStamp]; far = 0; view.spin = [0, 0]; view.goal = null; c.setPointerCapture(e.pointerId) };
    c.onpointercancel = () => drag = null;
    c.onpointerup = e => { if (drag && far < 6) on.pick(this.find(...spot(e))); else if (e.timeStamp - (drag?.[2] || 0) > 80) view.spin = [0, 0]; drag = null; on.wake() };
    c.onpointermove = e => {
      if (!drag) { const [x, y] = spot(e); on.hover(this.find(x, y), this, x, y); return }
      const dx = e.clientX - drag[0], dy = e.pointerType === "touch" ? 0 : e.clientY - drag[1], dt = Math.max(e.timeStamp - drag[2], 8) / 1000; far += Math.hypot(dx, dy); if (far < 6) return;
      on.hover(0, this); view.turn(dx * .008, dy * .008); view.spin = [dx * .008 / dt, dy * .008 / dt].map(v => Math.max(-6, Math.min(6, v))); drag = [e.clientX, e.clientY, e.timeStamp]; on.wake() };
    c.onpointerleave = () => { if (!drag) on.hover(0, this) };
    c.onkeydown = e => { const k = {ArrowLeft: [-.12, 0], ArrowRight: [.12, 0], ArrowUp: [0, -.12], ArrowDown: [0, .12]}[e.key]; if (k) { e.preventDefault(); view.goal = null; view.turn(...k); on.wake() } else if (e.key === "Escape") on.pick(0) };
    new ResizeObserver(() => this.draw()).observe(box);
  }
  get theme() { return document.documentElement.dataset.theme }
  scale(w, h) { const o = this.view.open; return .475 * Math.min(w, h * 1.24) * (1 - .52 * o) * this.view.zoom }
  // Same move as the vertex shader: opening turns each half so that its inner side faces the viewer.
  shift([x, y, z]) { const h = x < 0 ? -1 : 1, o = this.view.open, a = h * o * 1.5708, c = Math.cos(a), s = Math.sin(a), q = x - h * MESH.center; return [c*q - s*y + h * (MESH.center * (1 - o) + 1.04 * o), s*q + c*y, z] }
  place(p) { const [X, Y, E] = this.view.axes(), q = this.shift(p), dot = a => a[0]*q[0] + a[1]*q[1] + a[2]*q[2], w = this.box.clientWidth, h = this.box.clientHeight, s = this.scale(w, h); return [w/2 + dot(X)*s, h/2 - dot(Y)*s, dot(E)] }
  setup(w, h) { const gl = this.gl, [X, Y, E] = this.view.axes(), s = this.scale(w, h), at = this.at; gl.useProgram(this.main); gl.bindVertexArray(this.solid); gl.uniform3fv(at.X, X); gl.uniform3fv(at.Y, Y); gl.uniform3fv(at.E, E); gl.uniform2f(at.s, 2*s/w, 2*s/h); gl.uniform1f(at.open, this.view.open); gl.uniform1f(at.mid, MESH.center) }
  find(x, y) {
    const gl = this.gl, w = this.canvas.clientWidth, h = this.canvas.clientHeight; if (!gl || !w) return 0; const out = new Uint8Array(4);
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.spot); gl.viewport(-Math.floor(x), -Math.floor(h - y), w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); this.setup(w, h); gl.uniform1f(this.at.pick, 1); gl.drawArrays(gl.TRIANGLES, 0, MESH.count);
    gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, out); gl.uniform1f(this.at.pick, 0); gl.bindFramebuffer(gl.FRAMEBUFFER, null); return out[0];
  }
  draw(values = this.values) {
    this.values = values; const gl = this.gl, c = this.canvas; if (!gl || !values || !c.clientWidth) return; const {sel, over, full, links} = this.state, light = this.theme === "light";
    const dpr = Math.min(devicePixelRatio || 1, 2), w = Math.round(c.clientWidth * dpr), h = Math.round(c.clientHeight * dpr); if (c.width !== w || c.height !== h) { c.width = w; c.height = h }
    const stops = RAMP[this.theme], px = new Uint8Array(101 * 4).fill(255); px.set(GRAY[this.theme]);
    for (let i = 0; i < 100; i++) { const t = Math.min(1, Math.max(0, .5 + values[i] / 2)) * 4, k = Math.min(3, Math.floor(t)); for (let j = 0; j < 3; j++) px[(i+1)*4+j] = stops[k][j] + (stops[k+1][j] - stops[k][j]) * (t - k); px[(i+1)*4+3] = !full || full.has(i + 1) ? 255 : 26 }
    const mark = light ? [.08, .137, .23] : [1, .96, .86]; gl.bindTexture(gl.TEXTURE_2D, this.colors); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 101, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, px); gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); this.setup(w, h);
    gl.uniform1f(this.at.ink, light ? 1 : 0); gl.uniform1f(this.at.px, dpr); gl.uniform1f(this.at.sel, sel); gl.uniform1f(this.at.over, over); gl.uniform3fv(this.at.mark, mark); gl.drawArrays(gl.TRIANGLES, 0, MESH.count);
    if (links.length) this.arc(links, w, h, dpr, mark);
  }
  // Curves above the surface from the chosen region to others, thicker for the first ones.
  arc(links, w, h, dpr, mark) {
    const gl = this.gl, [X, Y, E] = this.view.axes(), s = this.scale(w, h), o = this.view.open, out = [], dot = (a, b) => a[0]*b[0] + a[1]*b[1] + a[2]*b[2], flat = p => [dot(p, X) * s, dot(p, Y) * s, -dot(p, E) * .3];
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
