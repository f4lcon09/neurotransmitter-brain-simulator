const $ = id => document.getElementById(id), all = q => document.querySelectorAll(q), root = document.documentElement;
const el = (tag, text = "", cls = "") => { const e = document.createElement(tag); e.textContent = text; if (cls) e.className = cls; return e };
const fill = (text, ...values) => values.reduce((t, v) => t.replace("{}", v), text);
const store = { get: k => { try { return localStorage.getItem(k) } catch { return null } }, set: (k, v) => { try { localStorage.setItem(k, v) } catch {} } };
const ROUTES = ["inicio", "percurso", "laboratorio", "condicoes", "metodo"], PAGES = [null, "path", "lab", "conditions", "method"], BANDS = ["delta_pct", "theta_pct", "alpha_pct", "beta_pct", "gamma_pct"];
const still = matchMedia("(prefers-reduced-motion: reduce)"), system = matchMedia("(prefers-color-scheme: light)");
let lang = store.get("lang") || ((navigator.language || "pt").startsWith("pt") ? "pt" : "en"), D = null, route = "inicio", step = 1, chosen = null, freed = false, pushed = 0, playing = !still.matches, time = 0, last = 0;
const brains = {}, movies = {};
const t = () => T[lang], num = (v, digits = 1) => v.toLocaleString(lang === "pt" ? "pt-BR" : "en", {minimumFractionDigits: digits, maximumFractionDigits: digits});
const hz = n => num(D.scenarios[n].mean.peak_hz) + " Hz", mv = n => num(D.scenarios[n].mean.sd_mv) + " mV", title = n => D.scenarios[n]["title_" + lang];
const heading = (tag, text) => el(tag, text);

// Signals: 4 seconds, 100 regions, one signed byte each. Colors share one scale across scenarios.
function movie(name) {
  if (movies[name]) return movies[name];
  const s = D.scenarios[name], raw = atob(s.movie), v = new Int8Array(raw.length); for (let i = 0; i < raw.length; i++) v[i] = raw.charCodeAt(i);
  return movies[name] = {at: v, k: s.top_mv / 127, frames: v.length / 100};
}
function frame(name) {
  const m = movie(name), f = time * D.movie_fs % (m.frames - 1), i = Math.floor(f), q = f - i, top = D.color_mv;
  return Array.from({length: 100}, (_, r) => (m.at[i*100+r] * (1 - q) + m.at[(i+1)*100+r] * q) * m.k / top);
}
function wave(box, name) {
  const m = movie(name), n = 2 * D.movie_fs, y = i => 30 - m.at[Math.min(Math.max(i, 0), m.frames - 1) * 100 + (picked && route === "laboratorio" ? picked - 1 : D.wave_region)] * m.k / D.wave_mv * 27, x = i => i / n * 500;
  let d = `M0 ${y(0).toFixed(1)}`; for (let i = 0; i < n; i++) d += `C${(x(i) + 5/3).toFixed(1)} ${(y(i) + (y(i+1) - y(i-1)) / 6).toFixed(1)} ${(x(i+1) - 5/3).toFixed(1)} ${(y(i+1) - (y(i+2) - y(i)) / 6).toFixed(1)} ${x(i+1).toFixed(1)} ${y(i+1).toFixed(1)}`;
  box.innerHTML = `<svg viewBox="0 0 500 60" preserveAspectRatio="none" aria-hidden="true"><path d="${d}"/></svg>`;
}

const SHOWN = {cover: () => D.base, now: () => chosen || D.base, rest: () => D.base, step: () => step === 4 && freed ? "gaba-lower" : D.base};
const VIEWS = {cover: new View(), step: new View(), lab: new View()}, viewOf = key => VIEWS[key] || VIEWS.lab; // the two brains of the lab turn together
let picked = 0, over = 0, net = null, moving = false; // regions go from 1 to 100, 0 = none

const parts = i => { const [, side, n, ...rest] = D.names[i - 1].split("_"), number = rest.pop(); return {side, net: n, area: rest.join("_"), number} };
function regionName(i, short) { const s = t(), p = parts(i), area = p.area ? `, ${s.areas[p.area]}` : ""; return `${s.nets[p.net]}${area} ${p.number}` + (short ? "" : ` (${s.sides[p.side]})`) }
const inNet = n => new Set(D.names.flatMap((_, i) => parts(i + 1).net === n ? [i + 1] : []));

function paint() {
  if (!D || !MESH) return;
  const near = picked ? D.links[picked - 1].map(i => i + 1) : [], state = {sel: picked, over, full: picked ? new Set([picked, ...near]) : net ? inNet(net) : null, links: near.map(i => [D.points[picked - 1], D.points[i - 1]])};
  for (const box of all(".brain")) {
    if (!box.offsetParent) continue;
    const key = box.dataset.brain; let b = brains[key];
    if (!b || b.box !== box) { b = brains[key] = new Brain(box, viewOf(key), {pick, hover, wake}); if (!b.gl) { problem("nogl"); continue } b.tip = el("div", "", "tip"); b.tip.hidden = true; box.append(b.tip) }
    const name = SHOWN[key](); b.canvas.setAttribute("aria-label", fill(t().brainlabel, name === D.base ? t().rest : label(name))); b.state = state; b.draw(frame(name)); if (key === "cover") names(b);
  }
}
function pick(i) { picked = i === picked ? 0 : i; net = null; showRegion(); paint() }
function visit(i) { picked = 0; pick(i); if (i) { VIEWS.lab.face(D.points[i - 1]); openText(); wake() } } // from the list or a connection: the spot may be on the far side
function openText() { all("[data-open]").forEach(b => { const v = viewOf(route === "inicio" ? "cover" : route === "percurso" ? "step" : "lab"); b.textContent = (v.goal || v).open > .5 ? t().close : t().views.inside }) }
function hover(i, b, x, y) {
  if (i !== over) { over = i; paint() } if (!b.tip) return; b.canvas.style.cursor = i ? "pointer" : "grab"; b.tip.hidden = !i; if (!i) return;
  const key = b.box.dataset.brain, text = `${regionName(i)}: ${num(D.scenarios[SHOWN[key]()].region_hz[i - 1])} Hz`; if (b.tip.textContent !== text) b.tip.textContent = text;
  b.tip.style.left = Math.max(0, Math.min(x + 14, b.box.clientWidth - b.tip.offsetWidth)) + "px"; b.tip.style.top = Math.max(0, y - b.tip.offsetHeight - 12) + "px";
}
function names(b) {
  const svg = b.box.querySelector(".names"), w = b.box.clientWidth, h = b.box.clientHeight; svg.replaceChildren(); if (b.theme !== "light" || w < 420 || picked) return;
  const spots = {SomMot: [.3, -.02, "end"], DorsAttn: [.76, -.02, "start"], Vis: [.93, .97, "middle"], Default: [.17, .95, "end"]}, make = (tag, a) => { const e = document.createElementNS("http://www.w3.org/2000/svg", tag); for (const k in a) e.setAttribute(k, a[k]); svg.append(e); return e };
  for (const [n, [fx, fy, anchor]] of Object.entries(spots)) {
    const p = [...inNet(n)].map(i => D.points[i - 1]).reduce((a, q) => q[0] < a[0] ? q : a), [x, y, z] = b.place(p), lx = fx * w, ly = fy * h; if (z < .05) continue; // the outermost region of the left side
    make("line", {x1: x, y1: y, x2: lx, y2: ly}); make("circle", {cx: x, cy: y, r: 4});
    make("text", {x: lx + (anchor === "end" ? -8 : anchor === "start" ? 8 : 0), y: ly + (fy > .5 ? (anchor === "middle" ? 20 : 6) : 4), "text-anchor": anchor}).textContent = t().nets[n];
  }
}
function tick(now) {
  const dt = Math.min(Math.max(now - last, 0), 100) / 1000; last = now; if (document.hidden) { moving = false; return } // the first frame can be older than `last`
  let busy = playing; for (const v of Object.values(VIEWS)) busy = v.move(dt, still.matches) || busy; if (playing) time += dt / 10;
  const c = VIEWS.cover; if (playing && route === "inicio" && !c.turned && !c.goal && !picked && root.dataset.theme === "dark") c.yaw = HOME.dark[0] + Math.sin(time * 10 / 9) * .45;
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

// The chosen region: its own numbers, its signal and the regions it is most connected to.
function showRegion() {
  if (route === "inicio") { const p = $("coverpick"); p.textContent = picked ? regionName(picked) : t().hint; return }
  if (route === "percurso") { const p = $("steppick"); if (p) p.textContent = picked ? fill(t().linked, regionName(picked), D.links[picked - 1].map(i => regionName(i + 1)).join("; ")) : t().hint; return }
  if (route !== "laboratorio") return;
  const s = t(), name = chosen || D.base, x = D.scenarios[name], base = D.scenarios[D.base], list = $("regionlist"), focus = document.activeElement?.dataset?.link;
  if (list.dataset.lang !== lang) {
    const first = el("option", s.none1); first.value = 0; list.replaceChildren(first); list.dataset.lang = lang;
    for (const n of Object.keys(s.nets)) { const g = document.createElement("optgroup"); g.label = s.nets[n]; for (const i of inNet(n)) { const o = el("option", regionName(i)); o.value = i; g.append(o) } list.append(g) }
  }
  const here = $("labpick"); here.textContent = picked ? regionName(picked) + " " : s.hint;
  if (picked) { const b = el("button", s.details); b.type = "button"; b.onclick = () => { $("regionname").focus({preventScroll: true}); document.querySelector(".region").scrollIntoView({behavior: still.matches ? "auto" : "smooth"}) }; here.append(b) }
  list.value = picked; $("nets").replaceChildren(...Object.keys(s.nets).map(n => choice(s.nets[n], net === n, () => { net = net === n ? null : n; picked = 0; showRegion(); paint() })));
  const out = $("regioninfo"), i = picked - 1; $("regionname").textContent = picked ? regionName(picked) : net ? s.nets[net] : s.explore;
  if (!picked) out.replaceChildren(el("p", net ? fill(s.netsize, inNet(net).size) : s.hintlab));
  else {
    const rows = [[s.rhythm, "region_hz", " Hz"], [s.strength, "region_mv", " mV"]].map(([text, k, unit]) => [text, num(base[k][i]) + unit, ...(chosen ? [num(x[k][i]) + unit] : [])]), links = el("div", "", "chips");
    D.links[i].forEach(j => { const b = el("button", regionName(j + 1)); b.type = "button"; b.dataset.link = j; b.onclick = () => { visit(j + 1); $("regionname").focus({preventScroll: true}) }; b.onpointerenter = () => { over = j + 1; paint() }; b.onpointerleave = () => { over = 0; paint() }; links.append(b) });
    const off = el("button", s.clear); off.type = "button"; off.onclick = () => pick(picked); out.replaceChildren(tableOf([s.inregion, s.rest, ...(chosen ? [label(chosen)] : [])], rows), el("h3", s.strongest), links, el("p", s.linksabout, "quiet"), off);
  }
  const region = picked ? i : D.wave_region; $("wavecap").textContent = fill(s.signalof, regionName(region + 1)); wave($("nowwave"), name); wave($("restwave"), D.base);
}

function label(name) {
  for (const [k, low, high] of D.mechanisms) if (name === low || name === high) return fill(name === low ? t().lower : t().higher, k === "gaba" ? "GABA" : t().mech[k].toLowerCase());
  return title(name);
}
function choice(text, on, act) { const b = el("button", text); b.type = "button"; b.setAttribute("aria-pressed", on); b.onclick = act; return b }

function showStep() {
  const s = t(), v = $("stepview"); $("count").textContent = fill(s.count, step); [$("steptitle").textContent, $("steptext").textContent] = s.steps[step - 1];
  $("back").hidden = step === 1; $("next").textContent = step === 5 ? s.last : s.next; $("skiplab").hidden = step === 5; v.replaceChildren(); delete brains.step;
  const brain = () => { const b = el("div", "", "brain"); b.dataset.brain = "step"; return b }, pause = () => { const p = el("p", "", "quiet"), b = el("button", playing ? s.pause : s.play, "pause"); b.onclick = toggle; p.append(b); return p };
  if (step === 1) {
    v.innerHTML = `<svg class="syn" viewBox="0 0 520 380" role="img"><path class="cell" d="M210 0V70C120 76 92 132 118 158C150 186 370 186 402 158C428 132 400 76 310 70V0"/><path class="cell" d="M60 380C60 300 130 268 260 268S460 300 460 380"/>${[170,230,290,350].map(x => `<rect class="rec" x="${x-9}" y="${258 + Math.abs(x-260)/16}" width="18" height="22" rx="4"/>`).join("")}${[170,230,290,350,200,320].map((x, i) => `<circle class="mol" cx="${x}" cy="172" r="8" style="animation-delay:-${(i * .55).toFixed(2)}s"/>`).join("")}<text x="260" y="128" text-anchor="middle"></text><text x="260" y="340" text-anchor="middle"></text></svg>`;
    const svg = v.firstChild, [a, b] = svg.querySelectorAll("text"); svg.setAttribute("aria-label", s.synapse); a.textContent = s.sends; b.textContent = s.gets; v.append(pause());
  } else if (step === 2) {
    const box = el("div"), g = el("div", "", "gauge"), limit = el("div", "", "limit"), level = el("div", "", "level" + ["", " up", " down"][pushed]), seg = el("div", "", "seg"), say = el("p", s.gauge[pushed]); say.setAttribute("aria-live", "polite");
    limit.append(el("span", s.fire)); g.append(limit, level); g.setAttribute("aria-hidden", "true");
    [s.none, s.push, s.brake].forEach((x, i) => seg.append(choice(x, i === pushed, () => { pushed = i; level.className = "level" + ["", " up", " down"][i]; say.textContent = s.gauge[i]; [...seg.children].forEach((b, j) => b.setAttribute("aria-pressed", j === i)) })));
    box.append(g, seg, say); v.append(box);
  } else if (step === 3) { const say = el("p", s.hint); say.id = "steppick"; say.setAttribute("aria-live", "polite"); v.append(brain(), tools(VIEWS.step, ["left", "top", "right", "inside"]), say, el("p", s.linksabout, "quiet"), el("p", s.slow, "quiet"), pause()) }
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
  const p = el("p", "", "status"), i = el("i", {agrees: "✓", partly: "~", disagrees: "×", unclear: "?"}[c.status]); i.setAttribute("aria-hidden", "true"); p.append(i, el("span", s.status[c.status])); box.append(el("p", s.checkabout, "quiet"), p);
  const d = el("details"), value = (x, m) => num(x) + (m === "peak_hz" ? " Hz" : "%"); d.append(el("summary", s.see));
  d.append(c.items.length ? tableOf([s.measure, s.studies, s.simulation, s.result], c.items.map(x => [s.band[x.metric], s.wanted[x.wanted], `${value(x.before, x.metric)} → ${value(x.after, x.metric)}`, s.results[x.result]])) : el("p", s.noeeg));
  d.append(el("p", c["note_" + lang])); if (c.sources.length) d.append(el("p", `${s.eeg} (${s.read[c.read]})`, "quiet"), links(c.sources)); box.append(d); return box;
}

function showLab() {
  const s = t(), name = chosen || D.base, x = D.scenarios[name], base = D.scenarios[D.base], pick = n => { chosen = n; showLab() };
  const focus = document.activeElement?.dataset?.pick;
  const button = (text, n) => { const b = choice(text, chosen === n, () => pick(n)); b.dataset.pick = n || "rest-" + text; return b };
  $("mechanisms").replaceChildren(...D.mechanisms.map(([k, low, high]) => {
    const row = el("div", "", "mech"), seg = el("div", "", "seg"), title = el("b", s.mech[k]); title.id = "m-" + k; seg.setAttribute("role", "group"); seg.setAttribute("aria-labelledby", title.id);
    const mid = choice(s.restlow, chosen !== low && chosen !== high, () => pick(null)); mid.dataset.pick = "rest-" + k; seg.append(button(s.low, low), mid, button(s.high, high)); row.append(title, seg); return row }));
  $("others").replaceChildren(...D.more.map(n => button(title(n), n))); if (D.more.includes(chosen)) $("more").open = true; if (focus) document.querySelector(`[data-pick="${focus}"]`)?.focus();
  $("nowname").textContent = chosen ? label(chosen) : s.rest; $("rhythm").textContent = hz(name); $("strength").textContent = mv(name); $("rhythm0").textContent = chosen ? fill(s.was, hz(D.base)) : ""; $("strength0").textContent = chosen ? fill(s.was, mv(D.base)) : "";
  const c = x.change, rhythm = {up: s.faster, down: s.slower}[c.peak_hz] || s.same, size = {up: s.larger, down: s.smaller}[c.sd_mv] || s.samesize;
  $("said").textContent = !chosen ? s.restsaid : !c.peak_hz && !c.sd_mv ? s.nothing : `${rhythm} ${lang === "pt" ? "e" : "and"} ${size}.`;
  $("origin").textContent = chosen ? fill(s.origin, D.size_percent) : s.originrest; $("caveat").textContent = x["caveat_" + lang]; $("labcheck").replaceChildren(chosen ? check(chosen) : "");
  $("tools").replaceChildren(tools(VIEWS.lab, ["left", "right", "top", "back", "inside", "in", "out"])); showRegion();
  $("bands").replaceChildren(tableOf([s.bandcol, s.compare, s.rest, ...(chosen ? [label(chosen)] : [])], BANDS.map(b => {
    const td = el("td", "", "bars"), bar = (v, old) => { const i = el("span", "", "bar" + (old ? " old" : "")); i.style.width = v + "%"; return i }; td.append(bar(base.mean[b], true)); if (chosen) td.append(bar(x.mean[b])); return [s.band[b], td, num(base.mean[b]) + "%", ...(chosen ? [num(x.mean[b]) + "%"] : [])] })));
  paint();
}

function showConditions() {
  const s = t(), listed = D.conditions.flatMap(([, n]) => n), key = n => JSON.stringify(D.scenarios[n].mean);
  $("groups").replaceChildren(...D.conditions.map(([g, names]) => {
    const box = el("div", "", "group"), grid = el("div", "", "hyps"); box.append(heading("h2", s.groups[g]), grid);
    for (const n of names) {
      const card = el("div"), short = title(n).split(", ").slice(1).join(", ") || title(n), d = check(n), more = d.querySelector("details"), twins = listed.filter(x => x !== n && !names.includes(x) && key(x) === key(n));
      card.append(heading("h3", short[0].toUpperCase() + short.slice(1)), d); if (twins.length) card.insertBefore(el("p", fill(s.twin, twins.map(title).join("; ")), "quiet"), null);
      more.append(el("p", D.scenarios[n]["caveat_" + lang]), el("p", `${s.origins} (${s.read[D.scenarios[n].read]})`, "quiet"), links(D.scenarios[n].sources)); grid.append(card);
    } return box }));
}
function showMethod() {
  const s = t(), base = D.scenarios[D.base], values = {seeds: D.seeds, seconds: D.seconds, size: D.size_percent, hz: num(D.smallest.peak_hz), mv: num(D.smallest.sd_mv), pct: D.smallest.alpha_pct, alpha: num(base.mean.alpha_pct, 0)}, put = x => x.replace(/\{(\w+)\}/g, (_, k) => values[k]);
  const h = el("h1", s.methodtitle), out = [h]; for (const [a, ps] of s.m) out.push(heading("h2", a), ...ps.map(p => el("p", put(p))));
  const u = el("ul"); for (const [text, url] of s.credits) { const li = el("li"), a = el("a", text); a.href = url; li.append(a, "."); u.append(li) } out.push(heading("h2", s.credit), u);
  const code = el("a", s.code); code.href = "https://github.com/f4lcon09/neurotransmitter-brain-simulator"; const p = el("p"); p.append(code); out.push(heading("h2", s.who), el("p", s.whotext), p);
  const d = el("details"); d.append(el("summary", s.allsources)); for (const [n, x] of Object.entries(D.scenarios)) if (x.sources.length) d.append(el("p", `${title(n)} (${s.read[x.read]})`), links(x.sources)); out.push(d); $("metodo").replaceChildren(...out);
}

function showCover() { $("covertools").replaceChildren(tools(VIEWS.cover, ["left", "top", "inside"])); showRegion(); paint() }

let trouble = ""; function problem(key) { trouble = key; $("problem").hidden = !key; $("problem").textContent = key ? t()[key] : "" }
function render() {
  const s = t(); root.lang = lang === "pt" ? "pt-BR" : "en"; all("[data-t]").forEach(e => e.textContent = s[e.dataset.t]); $("lang").textContent = s.other; $("lang").lang = lang === "pt" ? "en" : "pt-BR"; problem(trouble);
  ROUTES.forEach((r, i) => { $(r).hidden = r !== route; if (PAGES[i]) { const a = document.querySelector(`nav a[href="#${r}"]`); r === route ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current") } });
  const page = PAGES[ROUTES.indexOf(route)]; document.title = page ? `${s[page]} · ${s.name}` : s.name; all(".pause").forEach(b => b.textContent = playing ? s.pause : s.play); if (!D) return;
  ({percurso: showStep, laboratorio: showLab, condicoes: showConditions, metodo: showMethod}[route] || showCover)();
}
function go(focus = true) {
  const [r, n] = location.hash.slice(1).split("/"); if (r === "conteudo") return; route = ROUTES.includes(r) ? r : "inicio"; if (route === "percurso") step = Math.min(5, Math.max(1, Math.floor(+n) || 1)); picked = over = 0; net = null;
  $("nav").classList.remove("open"); $("menu").setAttribute("aria-expanded", false); render(); if (focus) { scrollTo(0, 0); const h = document.querySelector("main>section:not([hidden]) h1"); if (h) { h.tabIndex = -1; h.focus({preventScroll: true}) } }
}
function theme(value) { root.dataset.theme = value === "auto" ? (system.matches ? "light" : "dark") : value; Object.values(VIEWS).forEach(v => v.reset()); if (D) render() }
function toggle() { playing = !playing; run() }

$("theme").value = store.get("theme") || "auto"; $("theme").onchange = e => { store.set("theme", e.target.value); theme(e.target.value) }; system.onchange = () => { if ($("theme").value === "auto") theme("auto") };
$("lang").onclick = () => { lang = lang === "pt" ? "en" : "pt"; store.set("lang", lang); render() };
$("regionlist").onchange = e => visit(+e.target.value);
$("menu").onclick = () => $("menu").setAttribute("aria-expanded", $("nav").classList.toggle("open"));
$("back").onclick = () => location.hash = `percurso/${step - 1}`; $("next").onclick = () => location.hash = step === 5 ? "laboratorio" : `percurso/${step + 1}`;
all(".pause").forEach(b => b.onclick = toggle); addEventListener("hashchange", () => go()); document.addEventListener("visibilitychange", () => { if (!document.hidden) wake() });
go(false);
(async () => {
  try {
    const get = async u => { const r = await fetch(u); if (!r.ok) throw Error(`${u}: ${r.status}`); return r }, [d, b] = await Promise.all([get("data.json").then(r => r.json()), get("brain.bin").then(r => r.arrayBuffer())]);
    D = d; readMesh(b, innerWidth > 860); const tops = Object.values(d.scenarios).filter(s => s.movie).map(s => s.top_mv); D.color_mv = d.scenarios[d.base].top_mv * .75; D.wave_mv = Math.max(...tops) * .8; render(); run();
  } catch (e) { console.error(e); problem("failed") }
})();
