// Prototype brain (WebGL 2, no libraries): each region is a real piece, cut along its border, with thickness.
const PAL = {dark: [[20,120,140],[38,170,172],[112,100,98],[240,140,72],[255,214,150]], light: [[30,78,156],[120,162,206],[236,233,224],[228,140,112],[184,44,26]]};
const FRONT = {dark: [Math.PI * .8, .22], light: [Math.PI, .1]};
const dot3 = (a, b) => a[0]*b[0] + a[1]*b[1] + a[2]*b[2];

async function readBrain(url) {
  const r = await fetch(url); if (!r.ok) throw Error(url + ": " + r.status);
  const buf = await new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).arrayBuffer(), head = new DataView(buf), nv = head.getUint32(0, true), nf = head.getUint32(4, true), size = head.getFloat32(8, true), n = nv * 2; let at = 12;
  const take = (T, len) => { const a = new T(buf, at, len); at += a.byteLength; return a };
  return cut({n, nv, nf, size, P: take(Int16Array, n*3), D: take(Int8Array, n*3), N: take(Int8Array, n*3), A: take(Uint8Array, n), R: take(Uint8Array, n*3), S: take(Uint8Array, n*3), F: take(Uint16Array, nf*3)});
}

// Cuts every triangle that crosses a border, so each region has its own triangles, underside and side walls.
function cut({n, nv, nf, size, P, D, N, A, R, S, F}) {
  const deep = 8 / 127 / size, own = R.subarray(0, n), V = []; // V: cut points [pial3, white3, normal3, open, regions3, shares3]
  const share = (v, r) => { for (let k = 0; k < 3; k++) if (R[k*n+v] === r) return S[k*n+v]; return 0 };
  const full = v => { const p = [0,1,2].map(k => P[k*n+v] / 32767); return [...p, ...p.map((x, k) => x + D[k*n+v] * deep), ...[0,1,2].map(k => N[k*n+v] / 127), A[v] / 255, R[v], R[n+v], R[2*n+v], S[v], S[n+v], S[2*n+v]] };
  const mix = (list, w) => { const out = new Array(16).fill(0), sum = {}; list.forEach((a, i) => { for (let k = 0; k < 10; k++) out[k] += a[k] * w[i]; for (let k = 0; k < 3; k++) sum[a[10+k]] = (sum[a[10+k]] || 0) + a[13+k] * w[i] }); Object.entries(sum).sort((a, b) => b[1] - a[1]).slice(0, 3).forEach(([r, s], k) => { out[10+k] = +r; out[13+k] = s }); return out };
  const tris = Array.from({length: 101}, () => []), walls = Array.from({length: 101}, () => []), edges = new Map(), ids = new Map();
  const at = (point, r) => { const key = point * 128 + r; let i = ids.get(key); if (i === undefined) { i = n + ids.size; ids.set(key, i) } return i };
  const cross = (a, b) => { const key = Math.min(a, b) * n + Math.max(a, b); let e = edges.get(key); if (e === undefined) { const x = own[a], y = own[b], f = share(a, x) - share(a, y), g = share(b, y) - share(b, x), t = Math.min(.98, Math.max(.02, f / (f + g || 1))); e = V.length; V.push(mix([full(a), full(b)], [1 - t, t])); edges.set(key, e) } return e };
  for (let h = 0; h < 2; h++) for (let t = 0; t < nf; t++) {
    let a = F[t] + h*nv, b = F[nf+t] + h*nv, c = F[2*nf+t] + h*nv; const x = own[a], y = own[b], z = own[c];
    if (x === y && y === z) { tris[x].push(a, b, c); continue }
    if (x !== y && y !== z && z !== x) { const p = cross(a, b), q = cross(b, c), s = cross(c, a), g = V.length; V.push(mix([V[p], V[q], V[s]], [1/3, 1/3, 1/3])); for (const [v, l, m] of [[a, p, s], [b, q, p], [c, s, q]]) { const r = own[v]; tris[r].push(v, at(l, r), at(g, r), v, at(g, r), at(m, r)); walls[r].push(l, g, g, m) } continue }
    if (x === y) [a, b, c] = [c, a, b]; else if (x === z) [a, b, c] = [b, c, a];
    const r = own[a], o = own[b], p = cross(a, b), q = cross(a, c); tris[r].push(a, at(p, r), at(q, r)); tris[o].push(at(p, o), b, c, at(p, o), c, at(q, o)); walls[r].push(p, q); walls[o].push(q, p);
  }
  // Skin: 24 bytes per point. Body (underside and walls): the same layout, used only when a part is alone.
  const total = n + ids.size, skin = new ArrayBuffer(total * 24), nWall = walls.reduce((s, w) => s + w.length * 2, 0), body = new ArrayBuffer((total + nWall) * 24);
  const writer = buffer => { const i = new Int16Array(buffer), b = new Int8Array(buffer), u = new Uint8Array(buffer); return (o, x, y, z, side, nx, ny, nz, open, r, edge, kind, r1, r2, r3, s1, s2, s3) => { const j = o*12, k = o*24; i[j] = x*32767; i[j+1] = y*32767; i[j+2] = z*32767; i[j+3] = side; b[k+8] = nx*127; b[k+9] = ny*127; b[k+10] = nz*127; u[k+11] = open*255; u[k+12] = r; u[k+13] = edge; u[k+14] = kind; u[k+16] = r1; u[k+17] = r2; u[k+18] = r3; u[k+20] = s1; u[k+21] = s2; u[k+22] = s3 } };
  const put = writer(skin), inner = writer(body), white = new Float32Array(total * 3), up = new Float32Array(total * 3), mid = V.map(v => v[0] < 0 ? -1 : 1);
  for (let v = 0; v < n; v++) { const x = P[v]/32767, y = P[n+v]/32767, z = P[2*n+v]/32767; put(v, x, y, z, v < nv ? -1 : 1, N[v]/127, N[n+v]/127, N[2*n+v]/127, A[v]/255, own[v], S[v] - S[n+v], 0, R[v], R[n+v], R[2*n+v], S[v], S[n+v], S[2*n+v]); white[3*v] = x + D[v]*deep; white[3*v+1] = y + D[n+v]*deep; white[3*v+2] = z + D[2*n+v]*deep }
  for (const [key, i] of ids) { const r = key % 128, e = (key - r) / 128, v = V[e]; put(i, v[0], v[1], v[2], mid[e], v[6], v[7], v[8], v[9], r, 0, 0, v[10], v[11], v[12], v[13], v[14], v[15]); white.set(v.slice(3, 6), 3*i) }
  const skinAt = [0], bodyAt = [0], skinIndex = [], bodyIndex = []; let w = total; const byRegion = tris.map(t => t);
  for (const t of byRegion) for (let i = 0; i < t.length; i += 3) { const a = t[i]*3, b = t[i+1]*3, c = t[i+2]*3, ux = white[b]-white[a], uy = white[b+1]-white[a+1], uz = white[b+2]-white[a+2], vx = white[c]-white[a], vy = white[c+1]-white[a+1], vz = white[c+2]-white[a+2], x = uy*vz-uz*vy, y = uz*vx-ux*vz, z = ux*vy-uy*vx; for (const j of [a, b, c]) { up[j] += x; up[j+1] += y; up[j+2] += z } }
  const u8 = new Uint8Array(skin), n8 = new Int8Array(skin), i16 = new Int16Array(skin);
  for (let i = 0; i < total; i++) { const l = -Math.hypot(up[3*i], up[3*i+1], up[3*i+2]) || 1; inner(i, white[3*i], white[3*i+1], white[3*i+2], i16[i*12+3], up[3*i]/l, up[3*i+1]/l, up[3*i+2]/l, .9, u8[i*24+12], u8[i*24+13], 1, 0, 0, 0, 0, 0, 0) }
  const parts = [];
  for (let r = 0; r <= 100; r++) {
    for (const i of byRegion[r]) skinIndex.push(i); skinAt.push(skinIndex.length); for (const i of byRegion[r]) bodyIndex.push(i);
    for (let i = 0; i < walls[r].length; i += 2) { const p = V[walls[r][i]], q = V[walls[r][i+1]], d = [q[0]-p[0], q[1]-p[1], q[2]-p[2]], e = [p[3]-p[0], p[4]-p[1], p[5]-p[2]]; let m = [d[1]*e[2]-d[2]*e[1], d[2]*e[0]-d[0]*e[2], d[0]*e[1]-d[1]*e[0]]; const l = -Math.hypot(...m) || 1; m = m.map(x => x / l); const side = p[0] < 0 ? -1 : 1; [[p, 0, 2], [q, 0, 2], [p, 3, 3], [q, 3, 3]].forEach(([v, k, kind], j) => inner(w + j, v[k], v[k+1], v[k+2], side, ...m, .9, r, 0, kind, 0, 0, 0, 0, 0, 0)); bodyIndex.push(w, w+1, w+2, w+2, w+1, w+3); w += 4 }
    bodyAt.push(bodyIndex.length);
    const c = [0,0,0], f = [0,0,0], pts = byRegion[r]; let k = 0, side = 1; for (const i of pts) { for (let j = 0; j < 3; j++) { c[j] += i16[i*12+j] / 32767; f[j] += n8[i*24+8+j] * (u8[i*24+11] / 255) ** 3 } k++; side = i16[i*12+3] } parts.push({center: c.map(x => x / k), face: f.map(x => x / Math.hypot(...f)), side, pts});
  }
  const xs = parts.filter(p => p.side > 0).map(p => p.center[0]); // distance of each half from the middle, for the opening
  return {skin, body, skinIndex: new Uint32Array(skinIndex), bodyIndex: new Uint32Array(bodyIndex), skinAt, bodyAt, parts, i16, mid: (Math.min(...xs) + Math.max(...xs)) / 2, triangles: skinIndex.length / 3};
}

const VS = `#version 300 es
precision highp float;in vec4 p,n;in vec3 id,rs,ws;uniform sampler2D t;uniform vec3 X,Y,E,C;uniform vec4 s;uniform float burst;
out vec3 v,q0,soft;out vec4 flatc;out float open,edge,amount;flat out float r,kind;
void main(){vec4 st=texelFetch(t,ivec2(int(id.x),1),0);vec3 q=p.xyz/32767.;q0=q;q+=st.xyz*burst;r=id.x;kind=id.z;edge=id.y/255.;open=n.w*.5+.5;open=n.w<0.?n.w+2.:n.w;
flatc=texelFetch(t,ivec2(int(id.x),0),0);vec4 a=texelFetch(t,ivec2(int(rs.x),0),0),b=texelFetch(t,ivec2(int(rs.y),0),0),c=texelFetch(t,ivec2(int(rs.z),0),0);float w=ws.x+ws.y+ws.z+1e-5;
soft=(a.rgb*ws.x+b.rgb*ws.y+c.rgb*ws.z)/w;amount=(texelFetch(t,ivec2(int(rs.x),2),0).x*ws.x+texelFetch(t,ivec2(int(rs.y),2),0).x*ws.y+texelFetch(t,ivec2(int(rs.z),2),0).x*ws.z)/w;
v=vec3(dot(n.xyz,X),dot(n.xyz,Y),dot(n.xyz,E));q-=C;gl_Position=vec4(dot(q,X)*s.x+s.z,dot(q,Y)*s.y+s.w,-dot(q,E)*.22,1.);}`;
const FS = `#version 300 es
precision highp float;in vec3 v,q0,soft;in vec4 flatc;in float open,edge,amount;flat in float r,kind;uniform float ink,style,px,pick,over,glass,fade,lift,dense;uniform vec3 mark;out vec4 o;
float hash(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float noise(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){if(pick>.5){o=vec4(r/255.,0.,0.,1.);return;}
vec3 n=normalize(v);if(kind>.5&&n.z<0.)n=-n;float z=max(n.z,0.);
if(glass>1.5){o=vec4((ink>.5?vec3(.72,.2,.11):vec3(1.,.70,.43))*(.6+.4*z),1.);return;}
if(glass>.5){float rim=pow(1.-z,2.2);o=vec4(mark,1.)*(rim*.5+.035)*fade;return;}
vec3 L=normalize(vec3(-.5,.62,.6));float l=max((dot(n,L)+.25)/1.25,0.),cave=mix(smoothstep(.12,.72,open),.55+.45*smoothstep(.1,.6,open),lift),grain=noise(q0*95.)*.6+noise(q0*210.)*.4;
float near=edge/max(fwidth(edge),1e-5)/px,seam=1.-smoothstep(.3,1.2,near),hover=float(abs(r-over)<.5&&over>.5),shell=step(.5,kind);
vec3 H=normalize(L+vec3(0.,0.,1.));float spec=max(dot(n,H),0.);vec3 c;
float cut=step(1.5,kind),depth=kind-2.;
if(ink<.5){
 vec3 tissue=mix(vec3(.30,.215,.21),vec3(.50,.385,.36),cave)*(.94+.12*grain);
 if(shell>.5){vec3 b=mix(vec3(.62,.54,.47)*mix(.45,1.,lift*lift),mix(flatc.rgb*.55+.1,vec3(.70,.60,.52),smoothstep(.55,1.,depth)),cut);c=b*(.25+.8*l)*(.92+.16*grain);}
 else if(style<.5){c=flatc.rgb*(.10+1.0*l)*mix(.22,1.08,cave)*(.95+.1*grain);c+=(pow(spec,50.)*.22+pow(spec,9.)*.05)*cave;c*=1.-seam*.4;}
 else{float a=smoothstep(.04,.95,amount);c=tissue*(.10+.95*l)*mix(.2,1.1,cave)*(1.-.72*a);vec3 vivid=max(mix(vec3(dot(soft,vec3(.3,.59,.11))),soft,1.45),0.);c+=vivid*a*mix(.12,1.,cave*cave)*(.30+.72*l);c+=(pow(spec,60.)*.3+pow(spec,10.)*.06)*cave;}
 c+=pow(1.-z,3.)*vec3(1.,.6,.38)*.22*cave*(1.-shell);c=mix(c,c*1.22+.05,hover);
}else{
 vec3 dark=vec3(.08,.137,.23),paper=vec3(.955,.935,.89);float tone=clamp((.58-l)*1.2,0.,1.)+(1.-cave)*.62;
 float y=(q0.y*88.+q0.z*18.)*dense,w=fwidth(y),f=abs(fract(y)-.5)/w/px;
 if(shell>.5){c=mix(paper*.97,mix(flatc.rgb,paper,.35+.6*smoothstep(.5,1.,depth)),cut);float g=1.-smoothstep(tone*1.2-.3,tone*1.2+.5,f);c=mix(c*(.75+.3*l),dark,g*.5);}
 else{float a=smoothstep(.04,.95,amount);vec3 b=style<.5?flatc.rgb:mix(paper,soft,a*.88);c=b*(.70+.36*l)*mix(.62,1.03,cave)*(.97+.06*grain);
 float g=1.-smoothstep(tone*1.35-.4,tone*1.35+.4,f);c=mix(c,dark,g*smoothstep(.06,.3,tone)*.6);
 if(style<.5)c=mix(c,dark,seam*.55);}
 c=mix(c,dark,(1.-smoothstep(.10,.28,n.z))*.85);c=mix(c,c*1.06+.05,hover);
}
if(over>.5&&abs(r-over)<.5&&shell<.5)c=mix(c,mark,1.-smoothstep(1.2,2.2,near));
o=vec4(c,1.)*fade;}`;

class Stage {
  constructor(canvas, on) {
    this.canvas = canvas; this.on = on; const gl = this.gl = canvas.getContext("webgl2", {antialias: true, premultipliedAlpha: true}); if (!gl) throw Error("WebGL 2");
    const g = this.program = gl.createProgram(); for (const [k, x] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const h = gl.createShader(k); gl.shaderSource(h, x); gl.compileShader(h); gl.attachShader(g, h) } gl.linkProgram(g); if (!gl.getProgramParameter(g, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(g) + gl.getAttachedShaders(g).map(h => gl.getShaderInfoLog(h)).join());
    this.u = Object.fromEntries(["X","Y","E","C","s","burst","ink","style","px","pick","over","glass","fade","lift","dense","mark"].map(n => [n, gl.getUniformLocation(g, n)]));
    this.tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, this.tex); for (const k of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, k, gl.NEAREST); this.data = new Float32Array(101 * 3 * 4);
    this.spot = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, this.spot); for (const [kind, format] of [[gl.COLOR_ATTACHMENT0, gl.RGBA8], [gl.DEPTH_ATTACHMENT, gl.DEPTH_COMPONENT16]]) { const b = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, b); gl.renderbufferStorage(gl.RENDERBUFFER, format, 1, 1); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, kind, gl.RENDERBUFFER, b) } gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL);
    this.style = 1; this.way = "alone"; this.over = 0; this.set = null; this.now = {yaw: Math.PI, pitch: .1, x: 0, y: 0, z: 0, scale: 1, burst: 0, rest: 1, px: 0, py: 0}; this.goal = null; this.spin = [0, 0]; this.zoom = 1; this.input();
  }
  get theme() { return document.documentElement.dataset.theme }
  use(mesh) {
    const gl = this.gl; this.mesh = mesh; const make = (buffer, index) => { const a = gl.createVertexArray(); gl.bindVertexArray(a); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, buffer, gl.STATIC_DRAW); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, index, gl.STATIC_DRAW);
      for (const [name, size, kind, norm, at] of [["p",4,gl.SHORT,false,0],["n",4,gl.BYTE,true,8],["id",3,gl.UNSIGNED_BYTE,false,12],["rs",3,gl.UNSIGNED_BYTE,false,16],["ws",3,gl.UNSIGNED_BYTE,true,20]]) { const i = gl.getAttribLocation(this.program, name); if (i >= 0) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, size, kind, norm, 24, at) } } gl.bindVertexArray(null); return a };
    this.skin = make(mesh.skin, mesh.skinIndex); this.body = make(mesh.body, mesh.bodyIndex);
    mesh.parts.forEach((p, r) => { const c = p.center, o = [c[0] * .95 + p.side * .2, c[1] * .85, c[2] * 1.05]; this.data.set(r ? o : [p.side * .16, 0, 0], (101 + r) * 4) });
  }
  axes(v = this.now) { const cy = Math.cos(v.yaw), sy = Math.sin(v.yaw), cp = Math.cos(v.pitch), sp = Math.sin(v.pitch); return [[-sy, cy, 0], [-sp*cy, -sp*sy, cp], [cp*cy, cp*sy, sp]] }
  // set: regions to look at, or null for the whole brain. Also turns the part to its best side.
  look(set, turn = true) {
    this.set = set; const w = this.canvas.clientWidth, h = this.canvas.clientHeight, wide = w > 860, g = {burst: this.way === "pieces" && !set ? 1 : 0, rest: set ? 0 : 1, px: wide ? .2 : 0, py: wide ? 0 : set ? .3 : .2};
    const roomW = w * (wide ? .60 : .94), roomH = h * (wide ? .80 : set ? .46 : .50);
    if (!set) { const [yaw, pitch] = FRONT[this.theme], big = g.burst ? 1.86 : 1; Object.assign(g, {x: 0, y: 0, z: 0, scale: Math.min(roomW / 2, roomH / 1.45) / big}); if (turn) Object.assign(g, {yaw, pitch}) }
    else {
      const d = this.data, c = [0,0,0], f = [0,0,0]; let k = 0; for (const r of set) { const p = this.mesh.parts[r]; for (let j = 0; j < 3; j++) { c[j] += (p.center[j] + d[(101+r)*4+j] * g.burst) * p.pts.length; f[j] += p.face[j] * p.pts.length } k += p.pts.length }
      for (let j = 0; j < 3; j++) c[j] /= k; if (Math.hypot(...f) / k < .25) f.splice(0, 3, -1, 0, .1); const yaw = Math.hypot(f[0], f[1]) / Math.hypot(...f) < .2 ? Math.PI : Math.atan2(f[1], f[0]), pitch = Math.max(-1.2, Math.min(1.2, Math.atan2(f[2], Math.hypot(f[0], f[1]))));
      let R = 0; const i16 = this.mesh.i16; for (const r of set) { const pts = this.mesh.parts[r].pts, o = (101+r)*4; for (let i = 0; i < pts.length; i += 7) { const q = pts[i]*12; R = Math.max(R, Math.hypot(i16[q]/32767 + d[o]*g.burst - c[0], i16[q+1]/32767 + d[o+1]*g.burst - c[1], i16[q+2]/32767 + d[o+2]*g.burst - c[2])) } }
      const m = this.way === "glass" ? .3 : 1; Object.assign(g, {x: c[0]*m, y: c[1]*m, z: c[2]*m, scale: this.way !== "glass" ? Math.min(roomW, roomH) / 2 / R * .98 : Math.min(roomW / 2, roomH / 1.45) * (g.burst ? 1 : .98)}); if (turn) Object.assign(g, {yaw, pitch});
    }
    this.zoom = 1; this.fit = g.scale; if (g.yaw !== undefined) { const t = g.yaw - this.now.yaw; g.yaw = this.now.yaw + Math.atan2(Math.sin(t), Math.cos(t)) } this.goal = g; this.spin = [0, 0]; this.on.wake();
  }
  size(k) { this.zoom = Math.min(4, Math.max(.6, this.zoom * k)); this.goal = {...this.goal, scale: this.fit * this.zoom}; this.on.wake() }
  move(dt, jump) {
    if (this.goal) { const k = jump ? 1 : 1 - Math.exp(-dt * 5.5); let left = 0; for (const n in this.goal) { const d = this.goal[n] - this.now[n]; this.now[n] += d * k; left = Math.max(left, Math.abs(d) / (n === "scale" ? this.fit : 1)) } if (left < .002) { Object.assign(this.now, this.goal); this.goal = null } return true }
    if (Math.hypot(...this.spin) > .02) { this.turn(this.spin[0]*dt, this.spin[1]*dt); const k = Math.exp(-dt * 3); this.spin = this.spin.map(x => x * k); return true } return false;
  }
  turn(a, b) { this.touched = true; this.now.yaw -= a; this.now.pitch = Math.min(1.5, Math.max(-1.5, this.now.pitch + b)); if (this.goal) { delete this.goal.yaw; delete this.goal.pitch } }
  place(p, r) { const v = this.now, [X, Y] = this.axes(), w = this.canvas.clientWidth, h = this.canvas.clientHeight, o = (101+r)*4, q = [0,1,2].map(j => p[j] + this.data[o+j]*v.burst - [v.x, v.y, v.z][j]); return [w/2 * (1 + v.px) + dot3(X, q)*v.scale, h/2 * (1 - v.py) - dot3(Y, q)*v.scale] }
  uniforms(w, h, dpr, shift = true) { const gl = this.gl, u = this.u, v = this.now, [X, Y, E] = this.axes(); gl.useProgram(this.program); gl.uniform3fv(u.X, X); gl.uniform3fv(u.Y, Y); gl.uniform3fv(u.E, E); gl.uniform3f(u.C, v.x, v.y, v.z); gl.uniform4f(u.s, 2*v.scale/w, 2*v.scale/h, shift ? v.px : 0, shift ? v.py : 0); gl.uniform1f(u.burst, v.burst); gl.uniform1f(u.px, dpr); gl.uniform1f(u.ink, this.theme === "light" ? 1 : 0); gl.uniform1f(u.style, this.style); gl.uniform1f(u.over, this.over); gl.uniform1f(u.pick, 0); gl.uniform1f(u.dense, 2 ** Math.round(Math.log2(Math.max(.25, v.scale / 330)))); gl.uniform1f(u.glass, 0); gl.uniform1f(u.fade, 1); gl.uniform1f(u.lift, Math.max(v.burst * .5, this.set ? 1 - v.rest : 0)); gl.uniform3fv(u.mark, this.theme === "light" ? [.08,.137,.23] : [1,.9,.78]) }
  range(at, list) { const gl = this.gl; for (const r of list) if (at[r+1] > at[r]) gl.drawElements(gl.TRIANGLES, at[r+1] - at[r], gl.UNSIGNED_INT, at[r] * 4) }
  find(x, y) {
    const gl = this.gl, w = this.canvas.clientWidth, h = this.canvas.clientHeight, out = new Uint8Array(4); if (!this.mesh || !w) return 0;
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.spot); gl.viewport(-Math.floor(x), -Math.floor(h - y), w, h); gl.disable(gl.BLEND); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); this.uniforms(w, h, 1); gl.uniform1f(this.u.pick, 1); gl.bindVertexArray(this.skin);
    this.set && this.way !== "glass" ? this.range(this.mesh.skinAt, this.set) : gl.drawElements(gl.TRIANGLES, this.mesh.skinIndex.length, gl.UNSIGNED_INT, 0); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, out); gl.bindFramebuffer(gl.FRAMEBUFFER, null); return out[0];
  }
  draw(values) {
    const gl = this.gl, c = this.canvas, m = this.mesh; if (!m || !c.clientWidth) return; const dpr = Math.min(devicePixelRatio || 1, 2), w = Math.round(c.clientWidth*dpr), h = Math.round(c.clientHeight*dpr); if (c.width !== w || c.height !== h) { c.width = w; c.height = h }
    const stops = PAL[this.theme], d = this.data, gray = this.theme === "light" ? [.80,.79,.76] : [.20,.17,.17]; d.set([...gray, 1], 0); d[202*4] = 0;
    for (let i = 0; i < 100; i++) { const x = Math.max(-1, Math.min(1, values[i])), t = (x + 1) * 2, k = Math.min(3, Math.floor(t)); for (let j = 0; j < 3; j++) d[(i+1)*4+j] = (stops[k][j] + (stops[k+1][j] - stops[k][j]) * (t - k)) / 255; d[(i+1)*4+3] = 1; d[(203+i)*4] = Math.abs(x) }
    gl.bindTexture(gl.TEXTURE_2D, this.tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, 101, 3, 0, gl.RGBA, gl.FLOAT, d); gl.viewport(0, 0, w, h); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.disable(gl.BLEND);
    const v = this.now, all = [...Array(101).keys()], inside = this.set || [], rest = this.set ? all.filter(r => !this.set.includes(r)) : [], solid = this.set ? inside : all; this.uniforms(c.clientWidth, c.clientHeight, dpr);
    if (this.set || v.burst > .01) { gl.bindVertexArray(this.body); this.range(m.bodyAt, solid.filter(r => r)) }
    gl.bindVertexArray(this.skin); if (this.set) this.range(m.skinAt, solid); else gl.drawElements(gl.TRIANGLES, m.skinIndex.length, gl.UNSIGNED_INT, 0);
    if (this.set) {
      const leaving = this.way !== "glass" ? v.rest : 1; if (leaving > .01) { // the rest of the brain as glass, or on its way out
        gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.colorMask(false, false, false, false); this.range(m.skinAt, rest); gl.colorMask(true, true, true, true); gl.uniform1f(this.u.glass, 1); gl.uniform1f(this.u.fade, leaving); this.range(m.skinAt, rest); gl.disable(gl.BLEND) }
      if (this.way !== "glass" && this.map) this.locate(rest);
    }
  }
  // Small brain that shows where the part belongs. Turns together with the part.
  locate(rest) { const gl = this.gl, b = this.map.getBoundingClientRect(), a = this.canvas.getBoundingClientRect(), k = this.canvas.width / a.width; if (!b.width) return; const x = (b.left - a.left)*k, y = (a.bottom - b.bottom)*k, w = b.width*k, h = b.height*k; gl.viewport(x, y, w, h); gl.enable(gl.SCISSOR_TEST); gl.scissor(x, y, w, h); gl.clear(gl.DEPTH_BUFFER_BIT); const s = Math.min(w, h) * .5; gl.uniform3f(this.u.C, 0, 0, 0); gl.uniform4f(this.u.s, 2*s/w, 2*s/h, 0, 0); gl.uniform1f(this.u.glass, 2); this.range(this.mesh.skinAt, this.set); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.colorMask(false, false, false, false); this.range(this.mesh.skinAt, rest); gl.colorMask(true, true, true, true); gl.uniform1f(this.u.glass, 1); gl.uniform1f(this.u.fade, 1.4); this.range(this.mesh.skinAt, rest); gl.disable(gl.BLEND); gl.disable(gl.SCISSOR_TEST) }
  input() {
    const c = this.canvas, on = this.on, at = new Map(); let far = 0, gap = 0; const spot = e => { const b = c.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top] };
    c.onpointerdown = e => { at.set(e.pointerId, [e.clientX, e.clientY, e.timeStamp]); if (at.size === 1) far = 0; gap = 0; this.spin = [0, 0]; try { c.setPointerCapture(e.pointerId) } catch {} };
    c.onpointermove = e => { const p = at.get(e.pointerId); if (!p) { const [x, y] = spot(e); on.hover(this.find(x, y), x, y); return } const dx = e.clientX - p[0], dy = e.clientY - p[1], dt = Math.max(e.timeStamp - p[2], 8) / 1000; far += Math.hypot(dx, dy); at.set(e.pointerId, [e.clientX, e.clientY, e.timeStamp]);
      if (at.size > 1) { const [a, b] = [...at.values()], g = Math.hypot(a[0]-b[0], a[1]-b[1]); if (gap) this.size(g / gap); gap = g; return } if (far < 6) return; on.hover(0); this.turn(dx*.008, dy*.008); this.spin = [dx, dy].map(v => Math.max(-5, Math.min(5, v*.008/dt))); on.wake() };
    c.onpointerup = e => { const p = at.get(e.pointerId), one = at.size === 1; at.delete(e.pointerId); if (p && one && far < 6) on.pick(this.find(...spot(e))); else if (p && e.timeStamp - p[2] > 80) this.spin = [0, 0]; on.wake() }; c.onpointercancel = e => at.delete(e.pointerId); c.onpointerleave = () => on.hover(0);
    c.onwheel = e => { if (!this.set && !e.ctrlKey) return; e.preventDefault(); this.size(Math.exp(-e.deltaY * .0015)) };
    c.onkeydown = e => { const k = {ArrowLeft: [-.14,0], ArrowRight: [.14,0], ArrowUp: [0,-.14], ArrowDown: [0,.14]}[e.key]; if (k) { e.preventDefault(); this.turn(...k); on.wake() } else if (e.key === "+" || e.key === "=") this.size(1.2); else if (e.key === "-") this.size(1/1.2) };
    new ResizeObserver(() => { if (this.mesh) this.look(this.set, false) }).observe(c);
  }
}
