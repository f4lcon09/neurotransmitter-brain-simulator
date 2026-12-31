// Three looks for the same brain and the same simulated signal. Uses the mesh, view and vertex shader of the site.
const COMMON = `#version 300 es
precision highp float;in vec3 v,q0;in float sig,sky,edge,full;flat in float r,kind;uniform float px;out vec4 o;
const vec3 HOT=vec3(1.,.56,.22);float crest(float s){return smoothstep(.35,.95,s);}`;
const DEPTH_ONLY = COMMON + `void main(){o=vec4(0.);}`;
const GLASS = COMMON + `uniform float layer;void main(){float z=abs(normalize(v).z),rim=pow(1.-z,2.6);vec3 ice=vec3(.50,.74,.90);
if(layer>.5){o=vec4(ice*(rim*.85+.03)*mix(.55,1.,smoothstep(0.,.5,sky))+HOT*crest(sig)*(rim*.35+.07),1.);return;}o=vec4(ice*rim*.03,1.);}`;
const DOTS_V = VERTEX.replace("uniform float open,mid;", "uniform float open,mid,share,size;")
  .replace(/\}$/, `float pickd=fract(sin(float(gl_VertexID)*12.9898)*43758.5453);float c0=smoothstep(.35,.95,sig);gl_PointSize=pickd<share*mix(.10,1.,smoothstep(.12,.75,sky))?size*(.75+.5*fract(pickd*91.7)+.6*c0):0.;if(gl_PointSize<=0.)gl_Position=vec4(9.);gl_Position.z-=.006;}`);
const DOTS = COMMON + `void main(){float d=length(gl_PointCoord-.5)*2.;if(d>1.)discard;vec3 n=normalize(v);float cave=smoothstep(.05,.8,sky),l=max((dot(n,normalize(vec3(-.45,.6,.66)))+.3)/1.3,0.),c=crest(sig);
if(n.z<-.05)discard;vec3 base=vec3(.62,.76,.86)*(.16+1.5*l*l)*mix(.05,1.,cave);o=vec4(mix(base,HOT*(.55+.6*cave),c),1.)*(1.-smoothstep(.6,1.,d));}`;
const FOLDS = COMMON + `void main(){vec3 n=normalize(v);float z=max(n.z,0.),l=max((dot(n,normalize(vec3(-.5,.65,.58)))+.2)/1.2,0.),deep=1.-smoothstep(.10,.62,sky),lip=smoothstep(.95,.35,sky);
vec3 c=vec3(.27,.315,.36)*(.17+1.1*l*l)*mix(.35,1.,smoothstep(.1,.7,sky));c+=pow(1.-z,3.)*vec3(.20,.28,.34)*.5;
float s=crest(sig);c+=vec3(.08,.28,.40)*deep*.6;c+=mix(HOT,vec3(1.,.72,.42),deep*s*.5)*s*(deep*1.2+lip*.45);o=vec4(c,1.);}`;
const FIBER_V = `#version 300 es
precision highp float;in vec3 p,q;in vec4 a;uniform highp sampler2D t;uniform vec3 X,Y,E,C;uniform vec2 s,view;uniform float wide,fast;out float side,g,ends;
vec4 at(vec3 m){m-=C;return vec4(dot(m,X)*s.x,dot(m,Y)*s.y,-dot(m,E)*.3,1.);}
void main(){vec4 A=at(p),B=at(q);vec2 d=(B.xy-A.xy)*view;d=length(d)>1e-6?normalize(d):vec2(1.,0.);float k=min(a.y*fast,${LATE - 1}.),i=min(floor(k),${LATE - 2}.);int R=int(a.z);
g=mix(texelFetch(t,ivec2(R,int(i)+1),0).x,texelFetch(t,ivec2(R,int(i)+2),0).x,k-i);side=a.x;ends=a.w;float c=smoothstep(.45,1.,g);gl_Position=A+vec4(vec2(-d.y,d.x)*a.x*wide*(1.+1.6*c)/view*2.,0.,0.);}`;
const FIBER = `#version 300 es
precision highp float;in float side,g,ends;out vec4 o;void main(){float c=smoothstep(.45,1.,g),e=exp(-side*side*3.2);o=vec4((vec3(.16,.30,.40)*.5*(1.-c)+vec3(1.,.54,.20)*c*.9)*e*mix(.55,1.,ends),1.);}`;

// Points spread by area over the surface (the corners of the mesh would show its grid).
function dust(total) {
  const {g, tris} = MESH, w = writer(total), skin = new Uint8Array(MESH.skin), list = tris.flat(), sums = new Float64Array(list.length / 3), P = [0,0,0], N = [0,0,0]; let sum = 0, t = 0;
  for (let i = 0; i < list.length; i += 3) { const [a, b, c] = [list[i]*3, list[i+1]*3, list[i+2]*3], o = g.out, u = [0,1,2].map(k => o[b+k] - o[a+k]), v = [0,1,2].map(k => o[c+k] - o[a+k]); sums[i/3] = sum += Math.hypot(u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]) }
  for (let i = 0; i < total; i++) { while (sums[t] < (i + .5) / total * sum) t++; let x = Math.random(), y = Math.random(); if (x + y > 1) { x = 1 - x; y = 1 - y } const [a, b, c] = [list[3*t], list[3*t+1], list[3*t+2]], z = 1 - x - y; for (let k = 0; k < 3; k++) { P[k] = g.out[3*a+k]*z + g.out[3*b+k]*x + g.out[3*c+k]*y; N[k] = g.outN[3*a+k]*z + g.outN[3*b+k]*x + g.outN[3*c+k]*y } unit(N, 0);
    const q = (z > x && z > y ? a : x > y ? b : c) * STRIDE; w.put(i, P, 0, g.side[a], N, 0, skin[q+12], 0, 0, g.open[a]*z + g.open[b]*x + g.open[c]*y, skin.subarray(q + 16, q + 19), skin.subarray(q + 20, q + 23)) }
  return w.data;
}
const DUST = 260000;
let D, time = 0, last = 0, play = !matchMedia("(prefers-reduced-motion: reduce)").matches, signal, movie;
function moments() { // same curve through the samples as the site
  const n = movie.length / 100, out = new Float32Array(LATE * 100), at = (i, r) => movie[(i % n + n) % n * 100 + r], k0 = D.scenarios[D.base].top_mv / 127 / (D.scenarios[D.base].top_mv * .75);
  for (let k = 0; k < LATE; k++) { const f = (time - k * REACH / (LATE - 1)) * D.movie_fs, i = Math.floor(f), q = f - i; for (let r = 0; r < 100; r++) { const a = at(i-1, r), b = at(i, r), c = at(i+1, r), d = at(i+2, r); out[k*100+r] = (b + q / 2 * (c - a + q * (2*a - 5*b + 4*c - d + q * (3 * (b - c) + d - a)))) * k0 } }
  return out;
}
class Model extends Brain {
  constructor(box, view, on, look) {
    super(box, view, on); this.look = look; const gl = this.gl; if (!gl) return;
    const make = (a, b) => { const g = gl.createProgram(); for (const [k, x] of [[gl.VERTEX_SHADER, a], [gl.FRAGMENT_SHADER, b]]) { const h = gl.createShader(k); gl.shaderSource(h, x); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw Error(look + gl.getShaderInfoLog(h)); gl.attachShader(g, h) } ["p", "n", "id", "rs", "ws"].forEach((n, i) => { if (b !== FIBER) gl.bindAttribLocation(g, i, n) }); gl.linkProgram(g); const at = {}; for (let i = 0; i < gl.getProgramParameter(g, gl.ACTIVE_UNIFORMS); i++) { const n = gl.getActiveUniform(g, i).name; at[n] = gl.getUniformLocation(g, n) } return {g, at} };
    this.depth = make(VERTEX, DEPTH_ONLY); this.paint = look === "dots" ? make(DOTS_V, DOTS) : make(VERTEX, look === "glass" ? GLASS : FOLDS);
    gl.deleteVertexArray(this.skin.vao); this.main = this.paint.g; this.skin = this.load(MESH.skin, MESH.index); if (look === "dots") this.dust = this.load(dust(DUST), new Uint32Array(0)); if (look === "glass") { this.fiber = make(FIBER_V, FIBER); this.fibers() }
  }
  find() { return 0 }
  use(p, w, h) { this.main = p.g; this.at = p.at; this.setup(w, h) }
  // The strongest measured connections of each region, bent towards the middle of the brain. Light leaves a region with its own signal.
  fibers() {
    const gl = this.gl, out = [], N = 26; MESH.spots.forEach((a, r) => D.links[r].slice(0, 2).forEach(j => { const b = MESH.spots[j], m = a.map((x, k) => (x + b[k]) / 2 * .5), P = t => a.map((x, k) => (x * (1-t) * (1-t) * .97 + 2 * m[k] * t * (1-t) + b[k] * t * t * .97)); let far = 0;
      for (let i = 0; i < N; i++) { const p = P(i/N), q = P((i+1)/N), z = P((i+2)/N), len = Math.hypot(...q.map((x, k) => x - p[k])), e = t => Math.sin(Math.PI * t) ** .5; const v = (p, q, s, d, t) => out.push(...p, ...q, s, d, r + 1, e(t)); for (const [k, s] of [[0,-1],[0,1],[1,-1],[1,-1],[0,1],[1,1]]) k ? v(q, z, s, far + len, Math.min(1, (i+1)/N)) : v(p, q, s, far, i/N); far += len } }));
    this.fan = gl.createVertexArray(); gl.bindVertexArray(this.fan); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(out), gl.STATIC_DRAW); this.fanCount = out.length / 10;
    for (const [n, size, at] of [["p", 3, 0], ["q", 3, 12], ["a", 4, 24]]) { const i = gl.getAttribLocation(this.fiber.g, n); gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, size, gl.FLOAT, false, 40, at) }
  }
  draw(values = signal) {
    const gl = this.gl, c = this.canvas; if (!gl || !this.paint || !values || !c.clientWidth) return; const dpr = Math.min(devicePixelRatio || 1, 2), w = Math.round(c.clientWidth * dpr), h = Math.round(c.clientHeight * dpr); if (c.width !== w || c.height !== h) { c.width = w; c.height = h }
    const px = new Float32Array(SLOTS * (LATE + 1) * 4); for (let r = 0; r < SLOTS; r++) { px[r*4+3] = 1; if (r && r < RIGHT_WALL) { px.set(MESH.spots[r-1], r * 4); for (let k = 0; k < LATE; k++) px[(SLOTS * (k+1) + r) * 4] = Math.max(-1, Math.min(1, values[k*100+r-1])) } }
    gl.bindTexture(gl.TEXTURE_2D, this.colors); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, SLOTS, LATE + 1, 0, gl.RGBA, gl.FLOAT, px); gl.viewport(0, 0, w, h); gl.depthMask(true); gl.disable(gl.BLEND); gl.clearColor(.0235, .043, .063, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    if (this.look === "folds") { this.use(this.paint, w, h); this.whole(this.skin); return }
    gl.colorMask(false, false, false, false); this.use(this.depth, w, h); this.whole(this.skin); gl.colorMask(true, true, true, true); gl.depthMask(false); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_COLOR); this.use(this.paint, w, h);
    if (this.look === "dots") { const s = this.scale(w, h) / dpr; gl.uniform1f(this.paint.at.share, Math.min(1, s / 300)); gl.uniform1f(this.paint.at.size, Math.max(1.25, Math.min(2.2, s / 165)) * dpr); gl.bindVertexArray(this.dust.vao); gl.drawArrays(gl.POINTS, 0, DUST); return }
    gl.disable(gl.DEPTH_TEST); gl.uniform1f(this.paint.at.layer, 0); this.whole(this.skin); this.use(this.fiber, w, h); const s = this.scale(w, h) / dpr; gl.uniform2f(this.fiber.at.view, w, h); gl.uniform1f(this.fiber.at.wide, Math.max(1.1, s / 170) * dpr); gl.uniform1f(this.fiber.at.fast, (LATE - 1) / REACH / 6); gl.bindVertexArray(this.fan); gl.drawArrays(gl.TRIANGLES, 0, this.fanCount);
    gl.enable(gl.DEPTH_TEST); this.use(this.paint, w, h); gl.uniform1f(this.paint.at.layer, 1); this.whole(this.skin);
  }
}
const view = new View(), models = [], NAMES = [["glass", "1. Vidro"], ["dots", "2. Pontos de luz"], ["folds", "3. Sulcos acesos"]];
function paint() { signal = moments(); for (const m of models) m.draw(signal) }
function tick(now) { const dt = Math.min(Math.max(now - last, 0), 100) / 1000; last = now; if (!document.hidden) { if (play) { time += dt / 30; if (!view.turned) view.yaw = HOME.dark[0] + Math.sin(time * 30 / 9) * .45 } view.move(dt, !play); paint() } requestAnimationFrame(tick) }
(async () => {
  const [d, b] = await Promise.all([fetch("../site/data.json").then(r => r.json()), fetch("../site/brain.bin.gz").then(unpack)]); D = d; readMesh(b); MESH.spots = D.points; const raw = atob(D.scenarios[D.base].movie); movie = new Int8Array(raw.length); for (let i = 0; i < raw.length; i++) movie[i] = raw.charCodeAt(i);
  const main = document.getElementById("models"); for (const [look, name] of NAMES) { const s = document.createElement("section"), box = document.createElement("div"), go = document.createElement("button"); box.className = "brain"; go.textContent = name; go.setAttribute("aria-pressed", false); s.append(box, go); main.append(s); const m = new Model(box, view, {pick() {}, hover() {}, wake() {}}, look); m.canvas.setAttribute("aria-label", name); models.push(m);
    go.onclick = () => { const big = s.classList.toggle("big"); main.classList.toggle("one", big); go.textContent = big ? "Ver os três" : name; go.setAttribute("aria-pressed", big) } }
  requestAnimationFrame(tick);
})();
