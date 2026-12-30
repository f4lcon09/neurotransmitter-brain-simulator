const $ = id => document.getElementById(id), el = (tag, text = "", cls = "") => { const e = document.createElement(tag); e.textContent = text; if (cls) e.className = cls; return e }, S = T.pt, root = document.documentElement;
const num = (v, d = 1) => v.toLocaleString("pt-BR", {minimumFractionDigits: d, maximumFractionDigits: d}), ask = new URLSearchParams(location.search);
const CHOICES = {
  form: ["1 Forma", [["media", "Média de várias pessoas"], ["pessoa", "Uma pessoa"]]],
  style: ["2 Superfície", [["0", "Cor cheia"], ["1", "Tecido"]]],
  way: ["3 Ver a parte", [["alone", "Solta"], ["glass", "No lugar"], ["pieces", "Em peças"]]],
  theme: ["Tema", [["dark", "Noite"], ["light", "Atlas"]]]};
const now = {form: ask.get("form") || "pessoa", style: ask.get("style") || "1", way: ask.get("way") || "alone", theme: ask.get("theme") || "dark", scope: "region", part: 0};
let D, M, stage, time = +(ask.get("t") || .35), last = 0, moving = false; const meshes = {}, still = matchMedia("(prefers-reduced-motion: reduce)").matches, frames = [];
const parts = i => { const [, side, n, ...rest] = D.names[i-1].split("_"), number = rest.pop(); return {side, net: n, area: rest.join("_"), number} };
const regionName = i => { const p = parts(i); return `${S.nets[p.net]}${p.area ? ", " + S.areas[p.area] : ""} ${p.number}` }, NETS = Object.keys(S.nets), SCOPES = {region: ["Região", 100], net: ["Rede", 7], side: ["Hemisfério", 2]};
const all = [...Array(100).keys()].map(i => i + 1), regionsOf = (scope, k) => !k ? null : scope === "region" ? [k] : scope === "net" ? all.filter(i => parts(i).net === NETS[k-1]) : [0, ...all.filter(i => parts(i).side === (k === 1 ? "LH" : "RH"))];
const partOf = (scope, r) => !r ? 0 : scope === "region" ? r : scope === "net" ? NETS.indexOf(parts(r).net) + 1 : parts(r).side === "LH" ? 1 : 2;
const sample = (i, r) => M.at[Math.min(i, M.frames-1)*100 + r-1] * M.k;
function values() { const f = time * D.movie_fs % (M.frames - 1), i = Math.floor(f), q = f - i; return all.map(r => (sample(i, r)*(1-q) + sample(i+1, r)*q) / M.top) }
function choose(key, value) { now[key] = value; apply(key) }
function buttons() { $("choose").replaceChildren(...Object.entries(CHOICES).map(([key, [name, list]]) => { const d = el("div"); d.setAttribute("role", "group"); d.setAttribute("aria-label", name); d.append(el("b", name)); for (const [v, text] of list) { const b = el("button", text); b.setAttribute("aria-pressed", now[key] === v); b.onclick = () => choose(key, v); d.append(b) } return d })) }
async function apply(key) {
  buttons(); root.dataset.theme = now.theme; stage.style = +now.style; stage.way = now.way;
  if (key === "form") { const m = meshes[now.form] ||= await readBrain(now.form + ".bin.gz"); stage.use(m) }
  stage.look(regionsOf(now.scope, now.part), key === "theme" && !now.part); show(); wake();
}
function select(part, scope = now.scope) { now.scope = scope; now.part = part; stage.over = 0; $("tip").hidden = true; stage.look(regionsOf(scope, part)); show() }
function show() {
  const set = regionsOf(now.scope, now.part)?.filter(r => r), b = D.scenarios[D.base], facts = $("facts"), wave = $("wave"), walk = $("walk"), [word, count] = SCOPES[now.scope]; facts.replaceChildren(); wave.replaceChildren(); $("map").hidden = $("maplabel").hidden = !(set && now.way !== "glass"); stage.map = $("map");
  if (!set) { $("over").textContent = "100 regiões do córtex"; $("title").textContent = "Escolha uma parte"; facts.append(el("p", now.way === "pieces" ? "Toque numa peça para ver só ela. Arraste para girar." : "Toque no cérebro para separar uma parte e ver só ela. Arraste para girar.")) }
  else {
    const p = parts(set[0]); $("over").textContent = now.scope === "region" ? `${p.side === "LH" ? "Lado esquerdo" : "Lado direito"} · região ${now.part} de 100` : now.scope === "net" ? `Rede ${now.part} de 7 · ${set.length} regiões` : `${set.length} regiões`;
    $("title").textContent = now.scope === "region" ? regionName(now.part) : now.scope === "net" ? S.nets[NETS[now.part-1]] : now.part === 1 ? "Hemisfério esquerdo" : "Hemisfério direito";
    const dl = el("dl"); for (const [text, key, unit] of [["Ritmo no repouso", "region_hz", " Hz"], ["Força", "region_mv", " mV"]]) { const v = set.map(r => b[key][r-1]), lo = Math.min(...v), hi = Math.max(...v), d = el("div"); d.append(el("dt", text), el("dd", (lo === hi ? num(lo) : `${num(lo)} a ${num(hi)}`) + unit)); dl.append(d) } facts.append(dl);
    const n = Math.min(1.6 * D.movie_fs, M.frames - 1), lines = set.slice(0, 50).map(r => { const y = i => 35 - sample(Math.max(i, 0), r)/M.max*32, x = i => i/n*500; let d = `M0 ${y(0).toFixed(1)}`; for (let i = 0; i < n; i++) d += `C${(x(i)+x(1)/3).toFixed(1)} ${(y(i)+(y(i+1)-y(i-1))/6).toFixed(1)} ${(x(i+1)-x(1)/3).toFixed(1)} ${(y(i+1)-(y(i+2)-y(i))/6).toFixed(1)} ${x(i+1).toFixed(1)} ${y(i+1).toFixed(1)}`; return `<path d="${d}"/>` }); wave.className = set.length > 1 ? "many" : ""; wave.innerHTML = `<svg viewBox="0 0 500 70" preserveAspectRatio="none" aria-hidden="true">${lines.join("")}</svg>`; wave.append(el("p", set.length > 1 ? "Sinal simulado de cada região desta parte" : "Sinal simulado desta região"));
  }
  const group = el("div", "", "group"); for (const k in SCOPES) { const x = el("button", SCOPES[k][0]); x.setAttribute("aria-pressed", now.scope === k); x.onclick = () => select(now.part ? partOf(k, set.find(r => r)) : 0, k); group.append(x) }
  const go = (text, to, label) => { const x = el("button", text, "step"); x.setAttribute("aria-label", label); x.dataset.go = to; x.onclick = () => { select((now.part - 1 + to + count) % count + 1); document.querySelector(`[data-go="${to}"]`)?.focus() }; return x };
  if (set) { const back = el("button", "Cérebro inteiro", "main"); back.onclick = () => { select(0); $("c").focus({preventScroll: true}) }; walk.replaceChildren(go("‹ Anterior", -1, "Parte anterior"), back, go("Próxima ›", 1, "Próxima parte"), group) } else walk.replaceChildren(group);
}
function hover(r, x, y) { const list = now.part ? 0 : r; if (list !== stage.over) { stage.over = list; wake() } const t = $("tip"); t.hidden = !list; $("c").style.cursor = list ? "pointer" : "grab"; if (list) { t.textContent = now.scope === "region" ? regionName(r) : now.scope === "net" ? S.nets[parts(r).net] : parts(r).side === "LH" ? "Hemisfério esquerdo" : "Hemisfério direito"; t.style.left = Math.min(x + 14, innerWidth - t.offsetWidth - 8) + "px"; t.style.top = Math.max(4, y - 40) + "px" } }
function tick(t) { const dt = Math.min(Math.max(t - last, 0), 100) / 1000; last = t; if (document.hidden) { moving = false; return } frames.push(t); if (frames.length > 240) frames.shift(); stage.move(dt, still); if (!still && !ask.has("t")) time += dt / 10; if (!stage.touched && !now.part && !stage.goal && !still && !ask.has("t")) stage.now.yaw += Math.cos(t / 9000) * dt * .05; stage.draw(values()); if (!still && !ask.has("t") || stage.goal || Math.hypot(...stage.spin) > .02) requestAnimationFrame(tick); else moving = false }
function wake() { if (moving) return; moving = true; last = performance.now(); requestAnimationFrame(tick) }
addEventListener("keydown", e => { if (e.key === "Escape" && now.part) select(0); if ((e.key === "PageDown" || e.key === "PageUp")) { e.preventDefault(); const n = SCOPES[now.scope][1]; select((now.part - 1 + (e.key === "PageDown" ? 1 : -1) + n + (now.part ? 0 : e.key === "PageDown" ? 0 : 1)) % n + 1) } });
document.addEventListener("visibilitychange", () => { if (!document.hidden) wake() });
(async () => {
  D = await (await fetch("../site/data.json")).json(); const s = D.scenarios[D.base], raw = atob(s.movie), at = new Int8Array(raw.length); for (let i = 0; i < raw.length; i++) at[i] = raw.charCodeAt(i); M = {at, k: s.top_mv/127, frames: at.length/100, top: s.top_mv*.75, max: s.top_mv};
  stage = new Stage($("c"), {pick: r => { if (now.part && now.way !== "glass") return; r ? select(partOf(now.scope, r)) : now.part && select(0) }, hover, wake}); await apply("form"); if (ask.has("scope")) now.scope = ask.get("scope"); if (ask.has("part")) select(+ask.get("part")); else if (ask.has("scope")) select(0); window.ready = true;
})();
