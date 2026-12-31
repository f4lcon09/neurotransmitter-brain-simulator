// Glass brain. Orange: simulated signal of each region, running along its strongest measured connections.
// White: a click, passed on from region to region through the same connections (a drawing of the map, not a simulation).
const SLOWER = 12, RUN = 1.25, HOPS = 4, KEEP = .72, CLICKS = 4, LIFE = 6; // time scale; brain half-lengths per second; regions in a row; what each step keeps; clicks at once; seconds
const EXTRA = `uniform highp sampler2D f;uniform float over;`;
const GLASS_V = VERTEX.replace("uniform vec3 X", EXTRA + "uniform vec3 X").replace("out float sig,", "out float hit,sig,").replace("void main(){", `float shot(int k){vec4 a=texelFetch(f,ivec2(k,0),0),g=texelFetch(f,ivec2(k,1),0);vec4 h=step(0.,a)*exp(-max(a,0.)*3.2)*g;return max(max(h.x,h.y),max(h.z,h.w))+(over>.5&&abs(float(k)-over)<.5?.55:0.);}
void main(){`).replace("sig=u.x;", "sig=u.x;hit=shot(k.x)*w.x+shot(k.y)*w.y+shot(k.z)*w.z;");
const GLASS = `#version 300 es
precision highp float;in vec3 v,q0;in float hit,sig,sky,edge,full;flat in float r,kind;uniform float mode,hush;out vec4 o;
void main(){if(mode>1.5){o=vec4(r/255.,0.,0.,1.);return;}vec3 n=normalize(v),ice=vec3(.50,.74,.90);float z=abs(n.z),rim=pow(1.-z,2.6);if(mode<.5){o=vec4(ice*rim*.016,1.);return;}
// The near surface is tinted glass: folds are dark and cover what is behind them, crowns are clear and catch a soft light. That keeps front and back apart.
float cave=smoothstep(.04,.62,sky),l=max((dot(n,normalize(vec3(-.5,.65,.58)))+.15)/1.15,0.);
vec3 c=ice*(rim*mix(.10,.62,cave)+(.025+.30*l*l*l)*cave)+vec3(1.,.56,.22)*hush*smoothstep(.45,1.,sig)*(rim*.3+.05)*cave+vec3(.80,.93,1.)*hit*(rim*.75+.18);
o=vec4(c,mix(.88,.16,cave));}`;
const FIBER_V = `#version 300 es
precision highp float;in vec3 p,q;in vec4 a;in vec2 b;uniform highp sampler2D t;${EXTRA}uniform vec3 X,Y,E,C;uniform vec2 s,view;uniform float wide,fast;out float side,hot,white,calm,fog;
vec4 at(vec3 m){m-=C;return vec4(dot(m,X)*s.x,dot(m,Y)*s.y,-dot(m,E)*.3,1.);}
void main(){vec4 A=at(p),B=at(q);vec2 d=(B.xy-A.xy)*view;d=length(d)>1e-6?normalize(d):vec2(1.,0.);int R=int(a.z);float k=min(a.y*fast,${LATE - 1}.),i=min(floor(k),${LATE - 2}.);bool main1=b.y<2.;
hot=main1?smoothstep(.35,.95,mix(texelFetch(t,ivec2(R,int(i)+1),0).x,texelFetch(t,ivec2(R,int(i)+2),0).x,k-i)):0.;
vec4 x=texelFetch(f,ivec2(R,0),0)*${RUN}-a.y,g=texelFetch(f,ivec2(R,2),0),w=mix(exp(-x*x*900.),exp(-max(x,0.)*5.5),step(0.,x))*g;white=max(max(w.x,w.y),max(w.z,w.w));
float mine=over>.5&&(abs(a.z-over)<.5||(main1&&abs(b.x-over)<.5))?1.:0.;calm=(main1?.5:0.)+mine*1.1;side=a.x;float on=max(calm,max(hot,white));
gl_Position=A+vec4(vec2(-d.y,d.x)*a.x*(on<.02?0.:wide*(1.+1.5*hot+2.4*white+.5*mine))/view*2.,0.,0.);hot*=mix(.4,1.,a.w);fog=mix(.12,1.,smoothstep(.20,-.14,A.z));}`;
const FIBER = `#version 300 es
precision highp float;in float side,hot,white,calm,fog;uniform float hush;out vec4 o;void main(){float e=exp(-side*side*3.2);o=vec4(((vec3(.16,.30,.40)*calm*(1.-hot)+vec3(1.,.54,.20)*hot*1.45*hush)*fog+vec3(.86,.96,1.)*white*1.3*mix(.4,1.,fog))*e,1.);}`;
const PICK_NONE = {pick() {}, hover() {}, wake() {}};

let D, movie, time = 0, last = 0, clock = 0, over = 0, hush = 1; // hush: the orange steps back while a click travels
const calm = matchMedia("(prefers-reduced-motion: reduce)"), shots = [], box = document.getElementById("brain"), say = document.getElementById("say"), view = new View();
function moments() { const n = movie.length / 100, out = new Float32Array(LATE * 100), at = (i, r) => movie[(i % n + n) % n * 100 + r]; for (let k = 0; k < LATE; k++) { const f = (time - k * REACH / (LATE - 1)) * D.movie_fs, i = Math.floor(f), q = f - i; for (let r = 0; r < 100; r++) { const a = at(i-1, r), b = at(i, r), c = at(i+1, r), d = at(i+2, r); out[k*100+r] = (b + q / 2 * (c - a + q * (2*a - 5*b + 4*c - d + q * (3 * (b - c) + d - a)))) / 127 / .75 } } return out }
const name = i => { const [, side, net, ...rest] = D.names[i - 1].split("_"), n = rest.pop(), area = rest.join("_"); return `${T.pt.nets[net]}${area ? ", " + T.pt.areas[area] : ""} ${n} (${T.pt.sides[side]})` };

class Glass extends Brain {
  constructor(box, view, on) {
    super(box, view, PICK_NONE); this.on = on; const gl = this.gl; if (!gl) return; Object.assign(PICK_NONE, on);
    const make = (a, b) => { const g = gl.createProgram(); ["p", "n", "id", "rs", "ws"].forEach((n, i) => { if (b !== FIBER) gl.bindAttribLocation(g, i, n) }); for (const [k, x] of [[gl.VERTEX_SHADER, a], [gl.FRAGMENT_SHADER, b]]) { const h = gl.createShader(k); gl.shaderSource(h, x); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(h)); gl.attachShader(g, h) } gl.linkProgram(g); const at = {}; for (let i = 0; i < gl.getProgramParameter(g, gl.ACTIVE_UNIFORMS); i++) { const n = gl.getActiveUniform(g, i).name; at[n] = gl.getUniformLocation(g, n) } gl.useProgram(g); gl.uniform1i(at.f, 1); return {g, at} };
    this.glassy = make(GLASS_V, GLASS); this.main = this.glassy.g; gl.deleteVertexArray(this.skin.vao); this.skin = this.load(MESH.skin, MESH.index); this.fiber = make(FIBER_V, FIBER);
    this.fired = gl.createTexture(); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, this.fired); for (const k of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, k, gl.NEAREST); gl.activeTexture(gl.TEXTURE0); this.fibers();
  }
  use(p, w, h) { this.main = p.g; this.at = p.at; this.setup(w, h); this.gl.uniform1f(p.at.over, over); this.gl.uniform1f(p.at.hush, hush) }
  fibers() { // the 5 strongest connections of each region, bent towards the middle; the last 3 only show when touched
    const gl = this.gl, out = [], N = 26; this.far = MESH.spots.map((a, r) => D.links[r].map((j, rank) => { const b = MESH.spots[j], m = a.map((x, k) => (x + b[k]) / 2 * .5), P = t => a.map((x, k) => (x * (1-t) * (1-t) + b[k] * t * t) * .97 + 2 * m[k] * t * (1-t)), e = t => Math.sin(Math.PI * Math.min(1, t)) ** .5; let far = 0;
      for (let i = 0; i < N; i++) { const p = P(i/N), q = P((i+1)/N), z = P((i+2)/N), len = Math.hypot(...q.map((x, k) => x - p[k])), v = (p, q, s, d, t) => out.push(...p, ...q, s, d, r + 1, e(t), j + 1, rank); for (const [k, s] of [[0,-1],[0,1],[1,-1],[1,-1],[0,1],[1,1]]) k ? v(q, z, s, far + len, (i+1)/N) : v(p, q, s, far, i/N); far += len } return far }));
    this.fan = gl.createVertexArray(); gl.bindVertexArray(this.fan); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(out), gl.STATIC_DRAW); this.fanCount = out.length / 12; for (const [n, size, at] of [["p", 3, 0], ["q", 3, 12], ["a", 4, 24], ["b", 2, 40]]) { const i = gl.getAttribLocation(this.fiber.g, n); gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, size, gl.FLOAT, false, 48, at) }
  }
  // When the light of a click reaches each region: the nearest path along the connections, up to HOPS in a row.
  spread(from) { const when = new Array(101).fill(Infinity), hop = new Array(101).fill(0), open = new Set([from]); when[from] = 0; while (open.size) { const r = [...open].reduce((a, b) => when[a] <= when[b] ? a : b); open.delete(r); if (hop[r] >= HOPS) continue; D.links[r-1].forEach((j, k) => { const t = when[r] + this.far[r-1][k] / RUN; if (t < when[j+1]) { when[j+1] = t; hop[j+1] = hop[r] + 1; open.add(j + 1) } }) } return {when, hop, start: clock} }
  find(x, y) {
    const gl = this.gl, w = this.canvas.clientWidth, h = this.canvas.clientHeight, out = new Uint8Array(4); if (!w || !this.fiber) return 0; gl.bindFramebuffer(gl.FRAMEBUFFER, this.spot); gl.viewport(-Math.floor(x), -Math.floor(h - y), w, h); gl.disable(gl.BLEND); gl.depthMask(true); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); this.use(this.glassy, w, h); gl.uniform1f(this.at.mode, 2); this.whole(this.skin); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, out); gl.bindFramebuffer(gl.FRAMEBUFFER, null); return out[0] === RIGHT_WALL ? 0 : out[0];
  }
  draw(values) {
    const gl = this.gl, c = this.canvas; if (!gl || !this.fiber || !movie || !c.clientWidth) return; values = moments(); const dpr = Math.min(devicePixelRatio || 1, 2), w = Math.round(c.clientWidth * dpr), h = Math.round(c.clientHeight * dpr); if (c.width !== w || c.height !== h) { c.width = w; c.height = h }
    const px = new Float32Array(SLOTS * (LATE + 1) * 4), hits = new Float32Array(SLOTS * 3 * 4).fill(-99); hits.fill(0, SLOTS * 4);
    for (let r = 1; r < RIGHT_WALL; r++) { px.set(MESH.spots[r-1], r * 4); px[r*4+3] = 1; for (let k = 0; k < LATE; k++) px[(SLOTS * (k+1) + r) * 4] = Math.max(-1, Math.min(1, values[k*100+r-1])); shots.forEach((s, k) => { if (s.when[r] === Infinity) return; hits[r*4+k] = clock - s.start - s.when[r]; hits[(SLOTS + r) * 4 + k] = KEEP ** s.hop[r]; hits[(SLOTS * 2 + r) * 4 + k] = s.hop[r] < HOPS ? KEEP ** s.hop[r] : 0 }) }
    gl.bindTexture(gl.TEXTURE_2D, this.colors); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, SLOTS, LATE + 1, 0, gl.RGBA, gl.FLOAT, px); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, this.fired); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, SLOTS, 3, 0, gl.RGBA, gl.FLOAT, hits); gl.activeTexture(gl.TEXTURE0);
    gl.viewport(0, 0, w, h); gl.depthMask(true); gl.disable(gl.BLEND); gl.clearColor(.0235, .043, .063, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); const s = this.scale(w, h) / dpr;
    gl.colorMask(false, false, false, false); this.use(this.glassy, w, h); this.whole(this.skin); gl.colorMask(true, true, true, true); gl.depthMask(false); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_COLOR); gl.disable(gl.DEPTH_TEST); gl.uniform1f(this.at.mode, 0); this.whole(this.skin);
    this.use(this.fiber, w, h); gl.uniform2f(this.at.view, w, h); gl.uniform1f(this.at.wide, Math.max(1.1, s / 190) * dpr); gl.uniform1f(this.at.fast, (LATE - 1) / REACH / 6); gl.bindVertexArray(this.fan); gl.drawArrays(gl.TRIANGLES, 0, this.fanCount); gl.enable(gl.DEPTH_TEST); this.use(this.glassy, w, h); gl.uniform1f(this.at.mode, 1); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); this.whole(this.skin);
  }
}
let brain; const tip = document.createElement("div"); tip.className = "tip"; tip.hidden = true;
function hover(r, b, x, y) { over = r; tip.hidden = !r; brain.canvas.style.cursor = r ? "pointer" : "grab"; if (!r) return; const text = name(r); if (tip.textContent !== text) tip.textContent = text; tip.style.transform = `translate(${Math.max(8, Math.min(x + 18, box.clientWidth - tip.offsetWidth - 8))}px,${Math.max(8, y - tip.offsetHeight - 14)}px)` }
function pick(r) { if (!r) return; if (shots.length >= CLICKS) shots.shift(); const s = brain.spread(r); shots.push(s); say.textContent = `${name(r)}. Ligações mais fortes: ${D.links[r-1].slice(0, 2).map(j => name(j + 1)).join(" e ")}.` }
function tick(now) { const dt = Math.min(Math.max(now - last, 0), 100) / 1000; last = now; if (!document.hidden) { clock += dt; while (shots.length && clock - shots[0].start > LIFE) shots.shift(); if (!calm.matches) { time += dt / SLOWER; if (!view.turned && !over) view.yaw += dt * .12 } hush += ((shots.some(s => clock - s.start < 2.6) ? .22 : 1) - hush) * (1 - Math.exp(-dt * 6)); view.move(dt, calm.matches); brain.draw() } requestAnimationFrame(tick) }
(async () => {
  const [d, b] = await Promise.all([fetch("../site/data.json").then(r => r.json()), fetch("../site/brain.bin.gz").then(unpack)]); D = d; readMesh(b); MESH.spots = D.points; const raw = atob(D.scenarios[D.base].movie); movie = new Int8Array(raw.length); for (let i = 0; i < raw.length; i++) movie[i] = raw.charCodeAt(i);
  brain = new Glass(box, view, {pick, hover, wake() {}}); brain.canvas.setAttribute("aria-label", "Cérebro de vidro. Setas giram, mais e menos aproximam."); box.append(tip); brain.canvas.addEventListener("wheel", e => { e.preventDefault(); view.size(Math.exp(-e.deltaY * .0015)) }, {passive: false}); requestAnimationFrame(tick);
})();
