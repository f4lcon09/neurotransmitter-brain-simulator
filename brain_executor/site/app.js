const $ = id => document.getElementById(id), all = q => document.querySelectorAll(q), root = document.documentElement;
const el = (tag, text = "", cls = "") => { const e = document.createElement(tag); e.textContent = text; if (cls) e.className = cls; return e };
const fill = (text, ...values) => values.reduce((t, v) => t.replace("{}", v), text);
const store = { get: k => { try { return localStorage.getItem(k) } catch { return null } }, set: (k, v) => { try { localStorage.setItem(k, v) } catch {} } };
const ROUTES = ["inicio", "percurso", "guia", "perguntar", "partes", "laboratorio", "condicoes", "metodo"], PAGES = [null, "path", "guide", "askpage", "parts", "lab", "conditions", "method"], BANDS = ["delta_pct", "theta_pct", "alpha_pct", "beta_pct", "gamma_pct"];
const still = matchMedia("(prefers-reduced-motion: reduce)"), system = matchMedia("(prefers-color-scheme: light)");
let lang = store.get("lang") || ((navigator.language || "pt").startsWith("pt") ? "pt" : "en"), D = null, route = "inicio", step = 1, chapter = 0, chosen = null, freed = false, pushed = 0, playing = !still.matches, time = 0, last = 0;
const SLOW = 12, brains = {}, movies = {}; // how much slower than real time
const t = () => T[lang], num = (v, digits = 1) => v.toLocaleString(lang === "pt" ? "pt-BR" : "en", {minimumFractionDigits: digits, maximumFractionDigits: digits});
const hz = n => num(D.scenarios[n].mean.peak_hz) + " Hz", mv = n => num(D.scenarios[n].mean.sd_mv) + " mV", title = n => D.scenarios[n]["title_" + lang];
const heading = (tag, text) => el(tag, text);

// Signals: 4 seconds, 100 regions, one signed byte each. Colors share one scale across scenarios.
function movie(name) {
  if (movies[name]) return movies[name];
  const s = D.scenarios[name], raw = atob(s.movie), v = new Int8Array(raw.length); for (let i = 0; i < raw.length; i++) v[i] = raw.charCodeAt(i);
  return movies[name] = {at: v, k: s.top_mv / 127, frames: v.length / 100};
}
// The signal now and at LATE moments of the recent past, as a curve through the samples (they are too far apart for straight lines).
function frame(name) {
  const m = movie(name), n = m.frames, out = new Float32Array(LATE * 100), at = (i, r) => m.at[(i % n + n) % n * 100 + r];
  for (let k = 0; k < LATE; k++) { const f = (time - k * REACH / (LATE - 1)) * D.movie_fs, i = Math.floor(f), q = f - i; for (let r = 0; r < 100; r++) { const a = at(i-1, r), b = at(i, r), c = at(i+1, r), d = at(i+2, r); out[k*100+r] = (b + q / 2 * (c - a + q * (2*a - 5*b + 4*c - d + q * (3 * (b - c) + d - a)))) * m.k / D.color_mv } }
  return out;
}
function wave(box, name, set = [D.wave_region + 1]) {
  const m = movie(name), n = 2 * D.movie_fs, x = i => i / n * 500;
  const line = r => { const y = i => 30 - m.at[Math.min(Math.max(i, 0), m.frames - 1) * 100 + r - 1] * m.k / D.wave_mv * 27; let d = `M0 ${y(0).toFixed(1)}`; for (let i = 0; i < n; i++) d += `C${(x(i) + 5/3).toFixed(1)} ${(y(i) + (y(i+1) - y(i-1)) / 6).toFixed(1)} ${(x(i+1) - 5/3).toFixed(1)} ${(y(i+1) - (y(i+2) - y(i)) / 6).toFixed(1)} ${x(i+1).toFixed(1)} ${y(i+1).toFixed(1)}`; return `<path d="${d}"/>` };
  box.classList.toggle("many", set.length > 1); box.innerHTML = `<svg viewBox="0 0 500 60" preserveAspectRatio="none" aria-hidden="true">${set.map(line).join("")}</svg>`;
}

// Where the mechanism changes: 0 = whole brain, 1 to 7 = one network. Its results are fetched when first asked for.
let place = 0, size = 20, asked = 20; const spot = () => !chosen ? "" : place ? `${chosen}@${place}` : size !== D.size_percent && !D.more.includes(chosen) ? `${chosen}~${size}` : "", shown = () => spot() && D.scenarios[spot()] ? spot() : chosen || D.base, waiting = () => spot() && !D.scenarios[spot()];
async function bring(k) {
  if (!k || D.scenarios[`gaba-lower@${k}`]) return;
  try { const r = await fetch(`local-${k}.json`); if (!r.ok) throw Error(r.status); for (const [n, x] of Object.entries(await r.json())) D.scenarios[`${n}@${k}`] = {...x, mean: {peak_hz: x.inside.peak_hz[1], sd_mv: x.inside.sd_mv[1]}}; if (route === "laboratorio") showLab() }
  catch (e) { console.error(e); place = 0; problem("failed"); if (route === "laboratorio") showLab() }
}
// Another size of the same change. The screen only changes when its results are here.
async function resize(n) {
  asked = n;
  try { if (n !== D.size_percent && !D.scenarios[`gaba-lower~${n}`]) { const r = await fetch(`size-${n}.json`); if (!r.ok) throw Error(r.status); for (const [name, x] of Object.entries(await r.json())) D.scenarios[`${name}~${n}`] = x } }
  catch (e) { console.error(e); return problem("failed") }
  if (asked === n) { size = n; if (route === "laboratorio") showLab() }
}
function putAt(k) { place = k; if (D.more.includes(chosen)) chosen = null; if (part) select(0); history.replaceState(null, "", `#laboratorio${k ? "/mudar/" + k : ""}`); showLab(); bring(k) }
// On a phone there is room for one brain in the lab: two buttons switch it between rest and the change.
const phone = matchMedia("(max-width:860px)"); let before = false;
function peek(text) { const box = $("peek"), s = t(); box.hidden = !text; box.setAttribute("aria-label", s.compare); box.replaceChildren(...(text ? [[s.rest, true], [text, false]].map(([x, old]) => choice(x, before === old, () => { before = old; peek(text); paint() })) : [])) }
const SHOWN = {cover: () => D.base, parts: () => D.base, now: () => before && phone.matches ? D.base : shown(), rest: () => D.base, step: () => step === 4 && freed ? "gaba-lower" : D.base};
const VIEWS = {cover: new View(), step: new View(), parts: new View(), lab: new View()}, viewOf = key => VIEWS[key] || VIEWS.lab; // the two brains of the lab turn together
const pageView = () => VIEWS[{inicio: "cover", percurso: "step", partes: "parts"}[route] || "lab"];
// The chosen part: scope says what a tap takes out, part is its number (0 = whole brain), apart = seen alone or lit in the whole brain.
let scope = "region", part = 0, apart = true, over = 0, moving = false, shots = [], clock = 0, focus = 0; // focus: how far the rest has stepped back for the region under the pointer; shots: clicks still travelling along the connections
function fire(r) { if (still.matches) return; if (shots.length >= CLICKS) shots.shift(); shots.push(spread(r, clock)); wake() }
const COUNT = {region: 100, net: 7, side: 2}, ALL = Array.from({length: 100}, (_, i) => i + 1);

const parts = i => { const [, side, n, ...rest] = D.names[i - 1].split("_"), number = rest.pop(); return {side, net: n, area: rest.join("_"), number} };
function regionName(i, short) { const s = t(), p = parts(i), area = p.area ? `, ${s.areas[p.area]}` : ""; return `${s.nets[p.net]}${area} ${p.number}` + (short ? "" : ` (${s.sides[p.side]})`) }
const NETS = ["Vis", "SomMot", "DorsAttn", "SalVentAttn", "Limbic", "Cont", "Default"], HALVES = ["LH", "RH"], inNet = n => new Set(ALL.filter(i => parts(i).net === n));
const regionsOf = (k = part, sc = scope) => !k ? [] : sc === "region" ? [k] : ALL.filter(i => sc === "net" ? parts(i).net === NETS[k-1] : parts(i).side === HALVES[k-1]);
const partWith = (r, sc = scope) => !r ? 0 : sc === "region" ? r : sc === "net" ? NETS.indexOf(parts(r).net) + 1 : HALVES.indexOf(parts(r).side) + 1;
const partName = (k = part, sc = scope, short) => sc === "region" ? regionName(k, short) : sc === "net" ? t().nets[NETS[k-1]] : t().halves[HALVES[k-1]];
const key = () => `${scope}/${part}`, one = () => scope === "region" ? part : 0;

function paint() {
  if (!D || !MESH) return;
  const lit = part && !(apart && route !== "percurso"), alone = route === "inicio" || route === "percurso", marked = new Set([...(lit && one() ? [part] : []), ...(!over ? [] : alone ? [over] : regionsOf(partWith(over)))]), near = lit && one() ? D.links[part - 1].map(i => i + 1) : [], set = regionsOf(), state = {sel: one(), over, full: lit ? new Set([...set, ...near]) : null, shots, clock, focus, marked};
  for (const box of all(".brain")) {
    if (!box.offsetParent) continue;
    const key = box.dataset.brain; let b = brains[key];
    if (!b || b.box !== box) { b = brains[key] = new Brain(box, viewOf(key), {pick, hover, wake}); if (!b.gl) { problem("nogl"); continue } b.tip = el("div", "", "tip"); b.tip.hidden = true; box.append(b.tip) }
    const name = SHOWN[key](), x = D.scenarios[name]; const says = fill(t().brainlabel, name === D.base ? t().rest : label(name.split(/[@~]/)[0])) + (part ? ` ${partName()}.` : ""); if (b.says !== says) b.canvas.setAttribute("aria-label", b.says = says); b.state = key === "now" && place && !part ? {...state, full: x?.reached ? new Set([...regionsOf(place, "net"), ...x.reached]) : null, soft: new Set(regionsOf(place, "net")), sel: 0} : state; b.draw(frame(name)); if (key === "cover") names(b);
  }
}
// Points the brain of this page at the chosen part. The inner wall (0 or 101) goes with its hemisphere.
function aim(face) {
  if (!MESH || route === "percurso" || route === "inicio") return; const v = pageView();
  if (part && apart) v.look([...(scope === "side" ? [part === 1 ? LEFT_WALL : RIGHT_WALL] : []), ...regionsOf()]); else { v.look(null); if (face && one()) v.face(D.points[part - 1]) }
}
function select(k, sc = scope, face = false) {
  scope = sc; part = k; over = shots.length = 0; for (const b of Object.values(brains)) if (b.tip) b.tip.hidden = true;
  if (route === "partes" || route === "laboratorio") history.replaceState(null, "", `#${route}${part ? "/" + key() : ""}`);
  if (one() && (!apart || route === "percurso")) fire(part); aim(face); showRegion(); openText(); wake();
}
let told = 0; // region clicked on the cover
function pick(r) {
  if (route === "inicio") { if (r) { fire(r); told = r; showRegion() } return }
  if (route === "percurso") return select(r === part ? 0 : r, "region");
  if (pageView().set) return; // a part alone is only turned; the buttons leave it
  select(partWith(r));
}
const step1 = d => select((part - 1 + d + (part ? 0 : d > 0 ? 0 : 1) + COUNT[scope]) % COUNT[scope] + 1, scope, true);
function openText() { all("[data-open]").forEach(b => { const v = pageView(); b.textContent = (v.goal || v).open > .5 ? t().close : t().views.inside }) }
function hover(i, b, x, y) {
  if (i !== over) { over = i; paint(); wake() } if (!b.tip) return; b.canvas.style.cursor = i ? "pointer" : "grab"; b.tip.hidden = !i; if (!i) return;
  const key = b.box.dataset.brain, text = scope === "region" || route === "inicio" ? `${regionName(i)}: ${num(D.scenarios[SHOWN[key]()].region_hz[i - 1])} Hz` : partName(partWith(i)); if (b.tip.textContent !== text) b.tip.textContent = text;
  b.tip.style.left = Math.max(0, Math.min(x + 14, b.box.clientWidth - b.tip.offsetWidth)) + "px"; b.tip.style.top = Math.max(0, y - b.tip.offsetHeight - 12) + "px";
}
function names(b) {
  const svg = b.box.querySelector(".names"), w = b.box.clientWidth, h = b.box.clientHeight; svg.replaceChildren(); if (w < 420 || b.view.goal) return;
  const spots = {SomMot: [.3, -.02, "end"], DorsAttn: [.76, -.02, "start"], Vis: [.93, .97, "middle"], Default: [.17, .95, "end"]}, make = (tag, a) => { const e = document.createElementNS("http://www.w3.org/2000/svg", tag); for (const k in a) e.setAttribute(k, a[k]); svg.append(e); return e };
  for (const [n, [fx, fy, anchor]] of Object.entries(spots)) {
    const p = [...inNet(n)].map(i => D.points[i - 1]).reduce((a, q) => q[0] < a[0] ? q : a), [x, y, z] = b.place(p), lx = fx * w, ly = fy * h; if (z < .05) continue; // the outermost region of the left side
    make("line", {x1: x, y1: y, x2: lx, y2: ly}); make("circle", {cx: x, cy: y, r: 4});
    make("text", {x: lx + (anchor === "end" ? -8 : anchor === "start" ? 8 : 0), y: ly + (fy > .5 ? (anchor === "middle" ? 20 : 6) : 4), "text-anchor": anchor}).textContent = t().nets[n];
  }
}
function tick(now) {
  const dt = Math.min(Math.max(now - last, 0), 100) / 1000; last = now; if (document.hidden) { moving = false; return } // the first frame can be older than `last`
  let busy = playing; for (const v of Object.values(VIEWS)) busy = v.move(dt, still.matches) || busy; if (playing) time += dt / SLOW; clock += dt; while (shots.length && clock - shots[0].start > 5) shots.shift(); if (shots.length) busy = true; const goal = over ? 1 : 0; if (focus !== goal) { focus = still.matches || Math.abs(goal - focus) < .02 ? goal : focus + (goal - focus) * (1 - Math.exp(-dt * 12)); busy = true }
  const c = VIEWS.cover; if (playing && route === "inicio" && !c.turned && !c.goal && root.dataset.theme === "dark") c.yaw = HOME.dark[0] + Math.sin(time * SLOW / 9) * .45;
  paint(); if (busy) requestAnimationFrame(tick); else moving = false;
}
function wake() { if (moving) return; moving = true; last = performance.now(); requestAnimationFrame(tick) }
function run() { root.toggleAttribute("data-still", !playing); all(".pause").forEach(b => b.textContent = playing ? t().pause : t().play); wake() }

// Buttons to turn, open and zoom one brain (or the pair of the lab).
function tools(view, names) {
  const box = el("div", "", "tools"), s = t(); box.setAttribute("role", "group"); box.setAttribute("aria-label", s.turnlabel);
  for (const n of names) {
    const b = el("button", s.views[n]); b.type = "button";
    if (n === "inside") { const open = () => (view.goal || view).open > .5; b.textContent = open() ? s.close : s.views.inside; b.onclick = () => { open() ? view.go(root.dataset.theme === "light" ? "left" : "back") : view.go("inside"); openText(); wake() }; b.dataset.open = "" }
    else { if (n === "in" || n === "out") { b.textContent = n === "in" ? "+" : "−"; b.setAttribute("aria-label", s.views[n]) } b.onclick = () => { n === "in" ? view.size(1.25) : n === "out" ? view.size(.8) : view.go(n); openText(); wake() } }
    box.append(b);
  } return box;
}

// Previous, whole brain, next, and what a tap takes out. Same row in Parts and in the lab.
function walk() {
  const s = t(), box = $(route).querySelector(".walk"), focus = document.activeElement?.dataset?.walk, button = (text, name, act, cls = "") => { const b = el("button", text, cls); b.type = "button"; b.dataset.walk = name; b.onclick = act; return b };
  const group = el("div", "", "scopes"); group.setAttribute("role", "group"); group.setAttribute("aria-label", s.scopelabel);
  for (const sc in COUNT) { const b = button(s.scopes[sc], sc, () => select(part ? partWith(regionsOf()[0], sc) : 0, sc)); b.setAttribute("aria-pressed", scope === sc); group.append(b) }
  const row = el("div", "", "turns"); if (part) { const back = button("‹ " + s.prev, "prev", () => step1(-1)), on = button(s.following + " ›", "next", () => step1(1)); back.setAttribute("aria-label", s.prevpart); on.setAttribute("aria-label", s.nextpart); row.append(back, button(s.whole, "whole", () => { select(0); $(route).querySelector("canvas")?.focus({preventScroll: true}) }, "btn"), on) }
  box.replaceChildren(...(part ? [row] : []), group); if (part) group.append(button(apart ? s.inplace : s.apart, "apart", () => { apart = !apart; select(part, scope, true) }, "swap")); if (focus) box.querySelector(`[data-walk="${focus}"]`)?.focus();
}
function list(e) {
  const s = t(); if (e.dataset.lang !== lang) {
    const option = (v, text) => { const o = el("option", text); o.value = v; return o }, group = (text, items) => { const g = document.createElement("optgroup"); g.label = text; g.append(...items); return g }; e.dataset.lang = lang;
    e.replaceChildren(option("", s.none1), group(s.scopes.side, HALVES.map((_, i) => option(`side/${i+1}`, partName(i+1, "side")))), group(s.scopes.net, NETS.map((_, i) => option(`net/${i+1}`, partName(i+1, "net")))), ...NETS.map(n => group(s.nets[n], [...inNet(n)].map(i => option(`region/${i}`, regionName(i))))));
  } e.value = part ? key() : "";
}
const span = (name, k, unit) => { const v = regionsOf().map(r => D.scenarios[name][k][r-1]), a = num(Math.min(...v)), b = num(Math.max(...v)); return (a === b ? a : fill(t().between, a, b)) + unit };
const low = x => x[0].toLowerCase() + x.slice(1), upper = x => x[0].toUpperCase() + x.slice(1);
const overline = () => { const s = t(), n = regionsOf().length; return !part ? s.allregions : scope === "region" ? fill(s.ofregion, upper(s.sides[parts(part).side]), part) : scope === "net" ? fill(s.ofnet, part, n) : fill(s.ofside, n) };
function linkList() {
  const box = el("div", "", "chips"); D.links[part - 1].forEach(j => { const b = el("button", regionName(j + 1)); b.type = "button"; b.onclick = () => { select(j + 1, "region", true); const h = $(route === "partes" ? "parttitle" : "regionname"); h.tabIndex = -1; h.focus({preventScroll: true}) }; b.onpointerenter = () => { over = j + 1; wake() }; b.onpointerleave = () => { over = 0; wake() }; box.append(b) }); return box;
}
const maps = () => all(".map").forEach(m => { m.hidden = !(part && apart); if (m.nextElementSibling?.classList.contains("where")) m.nextElementSibling.hidden = m.hidden });
function showParts() {
  const s = t(), facts = $("partfacts"); walk(); maps(); list($("partlist")); $("partover").textContent = overline(); $("parttitle").textContent = part ? partName(part, scope, true) : s.choosepart; $("partlab").hidden = !part; $("partlab").firstChild.href = `#laboratorio/${key()}`; $("partplace").hidden = !(part && scope === "net"); $("partplace").firstChild.href = `#laboratorio/mudar/${part}`;
  if (!part) { facts.replaceChildren(el("p", s.choosetext[scope])); $("partwave").replaceChildren(); $("partwavecap").textContent = ""; return }
  const dl = el("dl", "", "pairs"); for (const [text, k, unit] of [[s.rhythmrest, "region_hz", " Hz"], [s.strength, "region_mv", " mV"]]) { const d = el("div"); d.append(el("dt", text), el("dd", span(D.base, k, unit))); dl.append(d) }
  facts.replaceChildren(dl); wave($("partwave"), D.base, regionsOf()); $("partwavecap").textContent = scope === "region" ? s.oneof : s.eachof;
  if (regionsOf().every(r => parts(r).net === "Limbic")) facts.append(el("p", s.limbic, "quiet"));
  if (one() && !apart) facts.append(el("h2", s.strongest), linkList(), el("p", `${s.linksabout} ${s.clicknote}`, "quiet"));
}
function showRegion() {
  const s = t(); if (route === "inicio") {
    const say = $("coverpick"); say.textContent = told ? regionName(told) + ". " : s.hintcover; if (!told) return; const a = el("a", s.seepart); a.href = `#partes/region/${told}`; a.onclick = () => { VIEWS.parts.set = null; VIEWS.parts.copy(VIEWS.cover); VIEWS.parts.goal = null }; say.append(a, el("small", s.clicknote)); return } if (route === "partes") return showParts();
  if (route === "percurso") { const p = $("steppick"); if (p) p.textContent = part ? fill(s.linked, regionName(part), D.links[part - 1].map(i => regionName(i + 1)).join("; ")) : s.hint; return }
  if (route !== "laboratorio") return;
  const name = shown(), here = $("labpick"), out = $("regioninfo"), set = part ? regionsOf() : undefined; walk(); maps(); list($("regionlist"));
  $("tools").replaceChildren(tools(VIEWS.lab, part && apart ? ["in", "out"] : ["left", "right", "top", "back", "inside", "in", "out"])); here.textContent = part ? partName() + " " : s.hintlab;
  if (part) { const b = el("button", s.details); b.type = "button"; b.onclick = () => { $("regionname").focus({preventScroll: true}); document.querySelector(".region").scrollIntoView({behavior: still.matches ? "auto" : "smooth"}) }; here.append(b) }
  $("regionname").textContent = part ? partName() : s.explore;
  if (!part) out.replaceChildren(el("p", s.choosetext[scope]));
  else {
    const rows = [[s.rhythm, "region_hz", " Hz"], [s.strength, "region_mv", " mV"]].map(([text, k, unit]) => [text, span(D.base, k, unit), ...(chosen ? [span(name, k, unit)] : [])]);
    out.replaceChildren(el("p", overline(), "quiet"), tableOf([s.inthis, s.rest, ...(chosen ? [place ? fill(s.onlyin, label(chosen), s.nets[NETS[place - 1]]) : label(chosen)] : [])], rows), ...(one() ? [el("h3", s.strongest), linkList(), el("p", `${s.linksabout} ${s.clicknote}`, "quiet")] : []));
  }
  const first = place && !part ? regionsOf(place, "net")[0] : D.wave_region + 1; $("wavecap").textContent = part ? (one() ? fill(s.signalof, partName()) : s.eachof) : fill(s.signalof, regionName(first)); wave($("nowwave"), name, set || [first]); wave($("restwave"), D.base, set || [first]);
}

function label(name) {
  for (const [k, low, high] of D.mechanisms) if (name === low || name === high) return fill(name === low ? t().lower : t().higher, k === "gaba" ? "GABA" : t().mech[k].toLowerCase());
  return title(name);
}
function choice(text, on, act) { const b = el("button", text); b.type = "button"; b.setAttribute("aria-pressed", on); b.onclick = act; return b }

function showStep() {
  const s = t(), v = $("stepview"); $("count").textContent = fill(s.count, step); [$("steptitle").textContent, $("steptext").textContent] = s.steps[step - 1];
  $("back").hidden = step === 1; $("next").textContent = step === 5 ? s.last : s.next; $("skiplab").hidden = step === 5; v.replaceChildren(); brains.step?.gl?.getExtension("WEBGL_lose_context")?.loseContext(); delete brains.step; // each step draws in a new box
  const brain = () => { const b = el("div", "", "brain"); b.dataset.brain = "step"; return b }, pause = () => { const p = el("p", "", "quiet"), b = el("button", playing ? s.pause : s.play, "pause"); b.onclick = toggle; p.append(b); return p };
  if (step === 1) {
    v.innerHTML = `<svg class="syn" viewBox="0 0 520 380" role="img"><path class="cell" d="M210 0V70C120 76 92 132 118 158C150 186 370 186 402 158C428 132 400 76 310 70V0"/><path class="cell" d="M60 380C60 300 130 268 260 268S460 300 460 380"/>${[170,230,290,350].map(x => `<rect class="rec" x="${x-9}" y="${258 + Math.abs(x-260)/16}" width="18" height="22" rx="4"/>`).join("")}${[170,230,290,350,200,320].map((x, i) => `<circle class="mol" cx="${x}" cy="172" r="8" style="animation-delay:-${(i * .55).toFixed(2)}s"/>`).join("")}<text x="260" y="128" text-anchor="middle"></text><text x="260" y="340" text-anchor="middle"></text></svg>`;
    const svg = v.firstChild, [a, b] = svg.querySelectorAll("text"); svg.setAttribute("aria-label", s.synapse); a.textContent = s.sends; b.textContent = s.gets; v.append(pause());
  } else if (step === 2) {
    const box = el("div"), g = el("div", "", "gauge"), limit = el("div", "", "limit"), level = el("div", "", "level" + ["", " up", " down"][pushed]), seg = el("div", "", "seg"), say = el("p", s.gauge[pushed]); say.setAttribute("aria-live", "polite");
    limit.append(el("span", s.fire)); g.append(limit, level); g.setAttribute("aria-hidden", "true");
    [s.none, s.push, s.brake].forEach((x, i) => seg.append(choice(x, i === pushed, () => { pushed = i; level.className = "level" + ["", " up", " down"][i]; say.textContent = s.gauge[i]; [...seg.children].forEach((b, j) => b.setAttribute("aria-pressed", j === i)) })));
    box.append(g, seg, say); v.append(box);
  } else if (step === 3) { const say = el("p", s.hint); say.id = "steppick"; say.setAttribute("aria-live", "polite"); v.append(brain(), tools(VIEWS.step, ["left", "top", "right", "inside"]), say, el("p", `${s.linksabout} ${s.clicknote}`, "quiet"), el("p", s.slow, "quiet"), pause()) }
  else if (step === 4) {
    const box = el("div", "", "stack"), seg = el("div", "", "seg"), pair = el("div", "", "pair"), say = el("p"); say.setAttribute("aria-live", "polite");
    const side = (name, text, old) => { const d = el("div"), w = el("div", "", "wave" + (old ? " old" : "")); d.append(el("p", text, "quiet"), el("p", hz(name), "num"), w); wave(w, name); return d };
    const show = () => { pair.replaceChildren(side(D.base, s.before, true)); if (freed) pair.append(side("gaba-lower", s.less)); say.textContent = freed ? fill(s.moved, hz(D.base), hz("gaba-lower")) : fill(s.stay, hz(D.base)) };
    [s.before, s.less].forEach((x, i) => seg.append(choice(x, freed === !!i, () => { freed = !!i; [...seg.children].forEach((b, j) => b.setAttribute("aria-pressed", freed === !!j)); show(); paint() })));
    show(); const row = el("div"); row.append(seg); box.append(row, brain(), pair, say, pause()); box.querySelector(".brain").style.width = "min(100%,380px)"; v.append(box);
  } else {
    const box = el("div", "", "tags"), values = [[], [hz(D.base), hz("gaba-lower")], [D.size_percent]];
    s.tags.forEach(([h, p], i) => { const d = el("div"); d.append(heading("h2", h), el("p", fill(p, ...values[i]))); box.append(d) }); v.append(box);
  }
  paint();
}

function links(list) { const u = el("ul", "", "links"); for (const x of list) { const li = el("li"), a = el("a", x.replace("https://", "")); a.href = x; a.rel = "noopener"; li.append(a); u.append(li) } return u }
function tableOf(head, rows) { const w = el("div", "", "scroll"), tb = el("table"), h = el("thead"), r = el("tr"), b = el("tbody"); head.forEach(x => { const th = el("th", x); th.scope = "col"; r.append(th) }); h.append(r); rows.forEach(cells => { const tr = el("tr"); cells.forEach(c => { const td = c instanceof Node ? c : el("td", c); tr.append(td) }); b.append(tr) }); tb.append(h, b); w.append(tb); return w }
function check(name) {
  const s = t(), c = D.scenarios[name].check, box = el("div"); if (!c) return box;
  const p = el("p", "", "status"), i = el("i", {agrees: "✓", partly: "~", disagrees: "×", unclear: "?"}[c.status]); i.setAttribute("aria-hidden", "true"); p.append(i, el("span", s.status[c.status])); box.append(el("p", s.checkabout, "quiet"), p, ...(c.sources.length ? [el("p", fill(s.checkread, s.read[c.read]), "quiet")] : []));
  const d = el("details"), value = (x, m) => num(x) + (m === "peak_hz" ? " Hz" : "%"); d.append(el("summary", s.see));
  d.append(c.items.length ? tableOf([s.measure, s.studies, s.simulation, s.result], c.items.map(x => [s.band[x.metric], s.wanted[x.wanted], `${value(x.before, x.metric)} → ${value(x.after, x.metric)}`, s.results[x.result]])) : el("p", s.noeeg));
  d.append(el("p", c["note_" + lang])); if (c.sources.length) d.append(el("p", `${s.eeg} (${s.read[c.read]})`, "quiet"), links(c.sources)); box.append(d); return box;
}

// The percentage in plain words, with the numbers the simulation used: a part of the model, never the amount of a substance.
function whatChanged() {
  const s = t(), knob = chosen && D.knobs[chosen]; if (!knob) return [s.whatrest];
  const n = place || D.more.includes(chosen) ? D.size_percent : size, value = v => v.toLocaleString(lang === "pt" ? "pt-BR" : "en", {maximumFractionDigits: 2}), pairs = Object.values(knob).flatMap(([rest, by]) => [value(rest), value(by[n])]);
  const text = fill(s.what[chosen], ...(D.more.includes(chosen) ? pairs : [n, ...pairs])), [first, ...others] = text.split("|"); return [el("b", first), " " + others.join(" ") + (place ? " " + fill(s.whatplace, s.nets[NETS[place - 1]]) : "")];
}

function showLab() {
  const s = t(), name = !place && spot() || chosen || D.base, x = D.scenarios[name], where = $("place"), base = D.scenarios[D.base], pick = n => { chosen = n; before = false; if (D.more.includes(n)) place = 0; showLab() }, local = spot() && !waiting() ? D.scenarios[spot()] : null;
  const focus = document.activeElement?.dataset?.pick;
  const button = (text, n) => { const b = choice(text, chosen === n, () => pick(chosen === n ? null : n)); b.dataset.pick = n || "rest-" + text; return b };
  $("mechanisms").replaceChildren(...D.mechanisms.map(([k, low, high]) => {
    const row = el("div", "", "mech"), seg = el("div", "", "seg"), title = el("b", s.mech[k]), words = el("div"); words.append(title, el("span", s.mechabout[k])); title.id = "m-" + k; seg.setAttribute("role", "group"); seg.setAttribute("aria-labelledby", title.id);
    const mid = choice(s.restlow, chosen !== low && chosen !== high, () => pick(null)); mid.dataset.pick = "rest-" + k; seg.append(button(s.low, low), mid, button(s.high, high)); row.append(words, seg); return row }));
  $("others").replaceChildren(...D.more.map(n => button(title(n), n))); if (D.more.includes(chosen)) $("more").open = true; if (focus) document.querySelector(`[data-pick="${focus}"]`)?.focus();
  if (where.dataset.lang !== lang) { where.dataset.lang = lang; where.replaceChildren(...[s.allbrain, ...NETS.map(n => s.nets[n])].map((text, i) => { const o = el("option", text); o.value = i; return o })) } where.value = place; const bench = document.querySelector(".bench"); bench.classList.toggle("single", !chosen); bench.querySelector(".rest").hidden = !chosen; // two equal brains side by side only confuse
  $("sizerow").hidden = !!place || D.more.includes(chosen); $("what").replaceChildren(...whatChanged()); $("size").replaceChildren(...["0", ...Object.keys(D.sizes["gaba-lower"])].map(n => { const b = choice(n + "%", chosen ? size === +n : n === "0", () => +n ? resize(+n) : pick(null)); b.dataset.pick = "size-" + n; b.disabled = !chosen && n !== "0"; return b })); if (focus?.startsWith("size-")) document.querySelector(`[data-pick="${focus}"]`)?.focus();
  showSizes(); peek(chosen && !waiting() ? label(chosen) : ""); if (place) return showPlace(local);
  for (const [id, k] of [["rhythm", "rhythm"], ["strength", "strength"]]) $(id).previousElementSibling.textContent = s[k]; $("bandbox").hidden = false;
  $("nowname").textContent = chosen ? label(chosen) : s.rest; $("rhythm").textContent = hz(name); $("strength").textContent = mv(name); $("rhythm0").textContent = chosen ? fill(s.was, hz(D.base)) : ""; $("strength0").textContent = chosen ? fill(s.was, mv(D.base)) : "";
  const c = x.change, rhythm = {up: s.faster, down: s.slower}[c.peak_hz] || s.same, force = {up: s.larger, down: s.smaller}[c.sd_mv] || s.samesize;
  $("said").textContent = !chosen ? s.restsaid : !c.peak_hz && !c.sd_mv ? s.nothing : `${rhythm} ${lang === "pt" ? "e" : "and"} ${force}.`;
  $("origin").textContent = chosen ? fill(s.origin, D.more.includes(chosen) ? D.size_percent : size) : s.originrest; $("caveat").textContent = D.scenarios[chosen || D.base]["caveat_" + lang].replace(`(${D.size_percent}%)`, `(${D.more.includes(chosen) ? D.size_percent : size}%)`); $("labcheck").replaceChildren(chosen ? check(chosen) : "");
  showRegion();
  $("bands").replaceChildren(tableOf([s.bandcol, s.compare, s.rest, ...(chosen ? [label(chosen)] : [])], BANDS.map(b => {
    const td = el("td", "", "bars"), bar = (v, old) => { const i = el("span", "", "bar" + (old ? " old" : "")); i.style.width = v + "%"; return i }; td.append(bar(base.mean[b], true)); if (chosen) td.append(bar(x.mean[b])); return [s.band[b], td, num(base.mean[b]) + "%", ...(chosen ? [num(x.mean[b]) + "%"] : [])] })));
  paint();
}

// The same change in three sizes, side by side: what holds and what depends on the number we chose.
function showSizes() {
  const s = t(), rows = chosen && !place && D.sizes[chosen]; $("sizebox").hidden = !rows; if (!rows) return;
  const base = D.scenarios[D.base].mean, all = Object.entries(rows), same = k => new Set(all.map(([, r]) => r.change[k] || "")).size === 1, none = all.every(([, r]) => !r.change.peak_hz && !r.change.sd_mv);
  $("sizesaid").textContent = none ? s.sizenone : same("peak_hz") && same("sd_mv") ? s.sizesame : s.sizediff;
  $("sizes").replaceChildren(tableOf([s.sizecol, s.rhythm, s.strength], [[s.rest, num(base.peak_hz) + " Hz", num(base.sd_mv) + " mV"], ...all.map(([n, r]) => [+n === size ? el("b", n + "%") : n + "%", num(r.peak_hz) + " Hz", num(r.sd_mv) + " mV"])]));
}

// The lab when one network is the only place that changes: numbers inside it, and how far the effect went.
function showPlace(x) {
  const s = t(), net = s.nets[NETS[place - 1]], base = D.scenarios[D.base], own = regionsOf(place, "net"), mean = k => own.reduce((a, r) => a + base[k][r - 1], 0) / own.length, i = x?.inside, small = D.smallest;
  $("nowname").textContent = chosen ? fill(s.onlyin, label(chosen), net) : s.rest; $("rhythm").previousElementSibling.textContent = fill(s.inside, s.rhythm); $("strength").previousElementSibling.textContent = fill(s.inside, s.strength);
  $("rhythm").textContent = num(i ? i.peak_hz[1] : mean("region_hz")) + " Hz"; $("strength").textContent = num(i ? i.sd_mv[1] : mean("region_mv")) + " mV"; $("rhythm0").textContent = i ? fill(s.was, num(i.peak_hz[0]) + " Hz") : ""; $("strength0").textContent = i ? fill(s.was, num(i.sd_mv[0]) + " mV") : "";
  if (!x) { $("said").textContent = chosen ? s.bringing : fill(s.placesaid, net); $("origin").textContent = s.originrest; $("caveat").textContent = "" }
  else {
    const d = k => i[k][1] - i[k][0], turn = Math.abs(d("peak_hz")) < small.peak_hz ? "" : d("peak_hz") > 0 ? s.faster : s.slower, size = Math.abs(d("sd_mv")) < small.sd_mv ? "" : d("sd_mv") > 0 ? s.larger : s.smaller, others = 100 - own.length;
    $("said").textContent = `${fill(s.innet, net)} ${low(!turn && !size ? s.nothing : `${turn || s.same} ${lang === "pt" ? "e" : "and"} ${size || s.samesize}.`)} ${turn || size ? x.reached.length ? fill(s.reached, x.reached.length, others) : fill(s.stayed, others) : ""}`;
    $("origin").textContent = fill(s.origin, D.size_percent); $("caveat").textContent = fill(s.placecaveat, D.local.chance) + (NETS[place - 1] === "Limbic" ? " " + s.limbic : "");
  }
  $("labcheck").replaceChildren(); $("bandbox").hidden = true; showRegion(); paint();
}

// Our own measure next to the verdict, which rests on published studies and does not change here.
function agesNote() {
  const s = t(), A = D.ages, box = el("div", "", "note ages"), dl = el("dl"), put = x => x.replace(/\{(\w+)\}/g, (_, k) => ({young: A.n[0], older: A.n[1], y1: A.young[0], y2: A.young[1], o1: A.older[0], o2: A.older[1], py: A.peak_n[0], po: A.peak_n[1], size: D.size_percent, delta: num(-A.edges[0]), gamma: num(A.edges[1])})[k]);
  const value = (m, v) => m === "peak_hz" ? num(v, Math.round(v * 100) % 10 ? 2 : 1) + " Hz" : num(v, 0) + "%", pair = (m, [a, b]) => `${value(m, a)} → ${value(m, b)}`;
  for (const [m, people, model] of A.rows) { const row = el("div"), dd = el("dd"); dd.append(el("span", `${s.ages.people} ${pair(m, people)}`), el("span", `${s.ages.model} ${pair(m, model.map(v => Math.round(v * 10) / 10))}`)); row.append(el("dt", s.ages.rows[m]), dd); dl.append(row) }
  box.append(el("p", s.ages.said, "strong"), el("p", put(s.ages.who)), dl, ...s.ages.limits.map(x => el("p", put(x), "quiet"))); return box;
}

function showConditions() {
  const s = t(), listed = D.conditions.flatMap(([, n]) => n), key = n => JSON.stringify(D.scenarios[n].mean);
  $("groups").replaceChildren(...D.conditions.map(([g, names]) => {
    const box = el("div", "", "group"), grid = el("div", "", "hyps"); box.append(heading("h2", s.groups[g]), grid);
    for (const n of names) {
      const card = el("div"), short = title(n).split(", ").slice(1).join(", ") || title(n), d = check(n), more = d.querySelector("details"), twins = listed.filter(x => x !== n && !names.includes(x) && key(x) === key(n));
      card.append(heading("h3", short[0].toUpperCase() + short.slice(1)), d); if (twins.length) card.insertBefore(el("p", fill(s.twin, twins.map(title).join("; ")), "quiet"), null);
      if (n === D.ages.scenario) d.querySelector(".status").after(agesNote());
      more.append(el("p", D.scenarios[n]["caveat_" + lang]), el("p", `${s.origins} (${s.read[D.scenarios[n].read]})`, "quiet"), links(D.scenarios[n].sources)); grid.append(card);
    } return box }));
}
// The simple guide: a list of chapters, and one chapter at a time.
function rich(tag, text, cls) { const e = el(tag, "", cls); text.split("**").forEach((x, i) => e.append(i % 2 ? el("strong", x) : x)); return e }
function showGuide() {
  const s = t(), g = GUIDE[lang], box = $("guia"), link = (href, text, cls = "") => { const a = el("a", text, cls); a.href = href; return a };
  if (!chapter) {
    const out = [el("h1", s.guidetitle), el("p", s.guidelead, "lead")];
    g.parts.forEach((name, i) => { const first = PARTS[i], last = PARTS[i+1] ?? g.chapters.length, ol = el("ol", "", "chapters"); ol.start = first + 1; for (let k = first; k < last; k++) { const li = el("li"), a = link(`#guia/${k+1}`, ""), c = g.chapters[k], w = el("span"); a.innerHTML = drawing(k); w.append(el("b", `${k+1}. ${c.t}`), el("span", c.d)); a.append(w); li.append(a); ol.append(li) } out.push(el("h2", name), ol) });
    if (ASK_URL) { const p = el("p"); p.append(link("#perguntar", s.askany)); out.splice(2, 0, p) }
    return box.replaceChildren(...out);
  }
  const k = chapter - 1, c = g.chapters[k], text = el("div", "", "words"), figure = el("div"), go = el("p", "", "go"), more = el("details"), u = el("ul", "", "links"), note = el("div", "", "note");
  text.append(el("p", fill(s.chapterof, chapter, g.chapters.length), "quiet"), el("h1", c.t), rich("p", c.d, "lead"), ...c.p.map(p => rich("p", p)));
  if (c.list) { const dl = el("dl", "", "known"); c.list.forEach(([a, b]) => { const d = el("div"); d.append(el("dt", a), el("dd", b)); dl.append(d) }); text.append(dl, el("p", c.after)) }
  note.append(el("b", s.cannot), el("p", c.n)); text.append(note); if (ASK_URL && SUGGEST[lang][k]) { const p = el("p"); p.append(link(`#perguntar/${chapter}`, s.askmore, "askmore")); text.append(p) } if (SEE[k]) { const p = el("p"); p.append(link("#" + SEE[k], s.seedemo)); text.append(p) }
  more.append(el("summary", s.sourcesof), el("p", k < 7 ? s.fromtextbook : s.frompapers, "quiet")); if (k < 7) { const p = el("p", s.booksfrom + " ", "quiet"), slugs = Object.keys(BOOKS).filter(b => SOURCES[k].some(([, url]) => url.includes("/" + b + "/"))); slugs.forEach(b => p.append(`${BOOKS[b][0]} (${BOOKS[b][1]}). ${s.free} `, link(`${OPENSTAX}${b}/pages/1-introduction`, `${OPENSTAX}${b}/pages/1-introduction`, "url"), ". ")); p.append(link(BOOK_LICENSE, s.booklicense), ". " + s.bookchanged); text.append(p) }
  SOURCES[k].forEach(([name, url]) => { const li = el("li"), a = link(url, name); a.rel = "noopener"; li.append(a); u.append(li) }); more.append(u); const deep = el("p"); deep.append(link(`${REPO}${lang === "pt" ? "pt-BR" : "en"}/${DEEP[lang][k]}.md`, s.deeper)); more.append(deep); text.append(more);
  figure.innerHTML = drawing(k); const page = el("div", "", "chapter"); page.append(text, figure);
  go.append(link(chapter > 1 ? `#guia/${chapter - 1}` : "#guia", s.back, "back"), link(chapter < g.chapters.length ? `#guia/${chapter + 1}` : "#laboratorio", chapter < g.chapters.length ? s.nextchapter : s.tolab, "btn"), link("#guia", s.allchapters)); box.replaceChildren(page, go);
}
// People and model on one scale. The words of each row carry the numbers, so the drawing is hidden from screen readers.
function peopleChart() {
  const s = t(), P = D.people, mean = D.scenarios[D.base].mean, pct = v => num(v, v < 10 ? 1 : 0), [a25, a50, a75] = P.bands.alpha_pct.map(v => num(v, 0));
  const put = x => x.replace(/\{(\w+)\}/g, (_, k) => ({n: P.n, men: P.men, women: P.women, from: P.from, to: P.to, a25, a50, a75, model: num(mean.alpha_pct, 0), peak: num(P.peak), peakn: P.peak_n, modelpeak: num(mean.peak_hz), low: num(P.alpha_low, 0), high: num(P.alpha_high, 0), mid: num(P.alpha_mid), modelmid: num(100 * mean.alpha_pct / (mean.theta_pct + mean.alpha_pct + mean.beta_pct), 0)})[k]);
  const box = el("figure", "", "people"), h = el("h3", s.people.title), rows = el("ul", "", "rows"), limits = el("ul", "", "limits"), at = (cls, left, width) => { const i = el("i", "", cls); i.style.left = left + "%"; if (width) i.style.width = width + "%"; return i };
  h.id = "pessoas"; box.setAttribute("aria-labelledby", h.id);
  for (const b of BANDS) {
    const [low, mid, high] = P.bands[b], li = el("li"), draw = el("span", "", "draw"), people = el("span", put(s.people.row), "who1"), model = el("span", s.people.model, "who2"); draw.setAttribute("aria-hidden", "true");
    people.append(" ", el("b", pct(mid) + "%"), " ", el("span", s.people.range.replace("{a}", pct(low)).replace("{b}", pct(high)), "range")); model.append(" ", el("b", pct(mean[b]) + "%"));
    draw.append(at("half", low, high - low), at("mid", mid), at("model", mean[b])); li.append(el("span", s.band[b], "name"), people, model, draw); rows.append(li);
  }
  const axis = el("div", "", "axis"); axis.setAttribute("aria-hidden", "true"); axis.append(...[0, 50, 100].map(v => el("span", v + "%")));
  limits.append(...s.people.limits.map(x => el("li", put(x))));
  const cap = el("figcaption"); cap.append(h, el("p", put(s.people.said)), el("p", put(s.people.peak)), el("p", put(s.people.how), "quiet")); box.append(cap, rows, axis, el("h4", s.people.limitstitle), limits); return box;
}

function showMethod() {
  const s = t(), base = D.scenarios[D.base], values = {seeds: D.seeds, seconds: D.seconds, size: D.size_percent, hz: num(D.smallest.peak_hz), mv: num(D.smallest.sd_mv), pct: D.smallest.alpha_pct, alpha: num(base.mean.alpha_pct, 0)}, put = x => x.replace(/\{(\w+)\}/g, (_, k) => values[k]);
  const h = el("h1", s.methodtitle), out = [h]; for (const [a, ps] of s.m) { out.push(heading("h2", a), ...ps.map(p => el("p", put(p)))); if (a === s.wrong) out.splice(-2, 0, peopleChart()) }
  const u = el("ul"); for (const [text, url] of s.credits) { const li = el("li"), a = el("a", text); a.href = url; li.append(a, "."); u.append(li) } out.push(heading("h2", s.credit), u);
  const code = el("a", s.code); code.href = "https://github.com/f4lcon09/neurotransmitter-brain-simulator"; const p = el("p"); p.append(code); out.push(heading("h2", s.who), el("p", s.whotext), p);
  const d = el("details"); d.append(el("summary", s.allsources)); for (const [n, x] of Object.entries(D.scenarios)) if (x.sources?.length) d.append(el("p", `${title(n)} (${s.read[x.read]})`), links(x.sources)); out.push(d); $("metodo").replaceChildren(...out);
}

function showCover() { $("covertools").replaceChildren(tools(VIEWS.cover, ["left", "top", "inside"])); showRegion(); paint() }

let trouble = ""; function problem(key) { trouble = key; $("problem").hidden = !key; $("problem").textContent = key ? t()[key] : "" }
function render() {
  const s = t(); root.lang = lang === "pt" ? "pt-BR" : "en"; all("[data-t]").forEach(e => e.textContent = s[e.dataset.t]); $("lang").textContent = s.other; $("lang").lang = lang === "pt" ? "en" : "pt-BR"; problem(trouble);
  ROUTES.forEach((r, i) => { $(r).hidden = r !== route; if (PAGES[i]) { const a = document.querySelector(`nav a[href="#${r}"]`); if (a) r === (route === "perguntar" ? "guia" : route) ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current") } });
  const page = PAGES[ROUTES.indexOf(route)]; document.title = page ? `${route === "guia" && chapter ? GUIDE[lang].chapters[chapter-1].t : s[page]} · ${s.name}` : s.name; all(".pause").forEach(b => b.textContent = playing ? s.pause : s.play); if (!D) return;
  ({percurso: showStep, guia: showGuide, perguntar: () => showAsk(chapter), partes: () => { showParts(); paint() }, laboratorio: showLab, condicoes: showConditions, metodo: showMethod}[route] || showCover)();
}
function go(focus = true) {
  const [r, n, k] = location.hash.slice(1).split("/"); if (r === "conteudo") return; route = ROUTES.includes(r) ? r : "inicio"; if (route === "guia" || route === "perguntar") chapter = Math.min(SOURCES.length, Math.max(0, Math.floor(+n) || 0)); if (route === "percurso") step = Math.min(5, Math.max(1, Math.floor(+n) || 1)); over = part = told = shots.length = 0; if (r === "percurso") scope = "region";
  place = 0; if (D && r === "laboratorio" && n === "mudar" && +k >= 1 && +k <= 7) { place = Math.floor(+k); if (D.more.includes(chosen)) chosen = null; bring(place) }
  if (D && (r === "partes" || r === "laboratorio") && COUNT[n] && +k >= 1 && +k <= COUNT[n]) { scope = n; part = Math.floor(+k) } apart = true; if (D) aim();
  render(); if (focus) { scrollTo(0, 0); const h = document.querySelector("main>section:not([hidden]) h1"); if (h) { h.tabIndex = -1; h.focus({preventScroll: true}) } } if (D && r === "metodo" && n === "pessoas") { const p = $("pessoas"); p.tabIndex = -1; p.focus({preventScroll: true}); p.scrollIntoView() }
}
function theme(value) { root.dataset.theme = value === "auto" ? (system.matches ? "light" : "dark") : value; Object.values(VIEWS).forEach(v => { v.set = null; v.reset() }); if (D) { aim(); render(); wake() } }
function toggle() { playing = !playing; run() }

$("theme").value = store.get("theme") || "auto"; $("theme").onchange = e => { store.set("theme", e.target.value); theme(e.target.value) }; system.onchange = () => { if ($("theme").value === "auto") theme("auto") };
$("lang").onclick = () => { lang = lang === "pt" ? "en" : "pt"; store.set("lang", lang); render() };
all(".partlist").forEach(e => e.onchange = () => { const [sc, k] = e.value.split("/"); k ? select(+k, sc, true) : select(0) });
addEventListener("keydown", e => { if (!D || (route !== "partes" && route !== "laboratorio") || e.target.closest?.("select,input")) return; if (e.key === "Escape" && part) select(0); else if ((e.key === "PageDown" || e.key === "PageUp") && (route === "partes" || part && document.activeElement?.tagName === "CANVAS")) { e.preventDefault(); step1(e.key === "PageDown" ? 1 : -1) } });
$("place").onchange = e => putAt(+e.target.value);
all(".brief button").forEach(b => b.onclick = () => { const p = b.parentElement; b.setAttribute("aria-expanded", p.classList.toggle("open")) }); phone.onchange = () => { before = false; if (D && route === "laboratorio") showLab() };
$("back").onclick = () => location.hash = `percurso/${step - 1}`; $("next").onclick = () => location.hash = step === 5 ? "laboratorio" : `percurso/${step + 1}`;
all(".pause").forEach(b => b.onclick = toggle); addEventListener("hashchange", () => go()); document.addEventListener("visibilitychange", () => { if (!document.hidden) wake() });
go(false);
(async () => {
  try {
    const get = async u => { const r = await fetch(u); if (!r.ok) throw Error(`${u}: ${r.status}`); return r }, [d, b] = await Promise.all([get("data.json").then(r => r.json()), get("brain.bin.gz").then(unpack)]);
    D = d; readMesh(b); MESH.spots = D.points; MESH.links = D.links; const tops = Object.values(d.scenarios).filter(s => s.movie).map(s => s.top_mv); D.color_mv = d.scenarios[d.base].top_mv * .75; D.wave_mv = Math.max(...tops) * .8; go(false); run();
  } catch (e) { console.error(e); problem("failed") }
})();
