// Questions to the AI. The key is not here: the page talks to the worker of brain_executor/ask, which holds it.
// Empty address = the AI is not connected yet, and the page does not offer it.
const ASK_PUBLIC = "", ASK_URL = /^(localhost|127\.0\.0\.1)$/.test(location.hostname) ? "http://localhost:8787/" : ASK_PUBLIC;
// Only chapters 8 to 10: the AI does not read the guides that lean on OpenStax books, so it has nothing on the other chapters.
const SUGGEST = {pt: {7: ["O que é uma massa neural?", "Onde este modelo erra?"], 8: ["O que os estudos de MRS acharam no autismo?", "Por que a hipótese de inibição na síndrome de Down é incerta?"], 9: ["O que Willett 2023 mostrou?", "Por que um decodificador piora com o tempo?"]},
  en: {7: ["What is a neural mass?", "Where is this model wrong?"], 8: ["What did MRS studies find in autism?", "Why is the inhibition hypothesis in Down syndrome uncertain?"], 9: ["What did Willett 2023 show?", "Why does a decoder get worse over time?"]}};
let guarding = null, asking = null;
const guarded = () => guarding ||= Promise.all([import("./checks.js"), fetch("guard.json").then(r => { if (!r.ok) throw Error(r.status); return r.json() })]).then(([m, g]) => ({...m.guard(g), texts: g})).catch(e => { guarding = null; throw e });

function showAsk(chapter) {
  const s = t(), box = $("perguntar"), k = chapter - 1, form = el("form", "", "ask"), field = el("textarea"), send = el("button", s.send, "btn"), out = el("div"), name = el("label", s.yourquestion), left = el("span", "", "quiet"), ideas = el("div", "", "ideas");
  field.id = "question"; field.rows = 3; field.maxLength = 500; field.required = true; field.setAttribute("aria-describedby", "askprivacy"); name.htmlFor = "question"; send.type = "submit"; out.id = "answer"; out.setAttribute("aria-live", "polite");
  const privacy = el("p", s.askprivacy, "quiet"); privacy.id = "askprivacy"; const head = [el("h1", s.asktitle), el("p", s.asklead, "lead")];
  if (chapter) { const p = el("p", "", "quiet"), a = el("a", `${chapter}. ${GUIDE[lang].chapters[k].t}`); a.href = `#guia/${chapter}`; p.append(s.fromchapter + " ", a); head.unshift(p) }
  if (!ASK_URL) return box.replaceChildren(...head, el("p", s.asknot));
  for (const q of SUGGEST[lang][k] || [lang === "pt" ? "O que é um neurônio?" : "What is a neuron?", ...Object.values(SUGGEST[lang]).map(x => x[0])]) { const b = el("button", q); b.type = "button"; b.onclick = () => { field.value = q; field.focus() }; ideas.append(b) }
  field.onkeydown = e => { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); form.requestSubmit() } };
  form.onsubmit = async e => { e.preventDefault(); const q = field.value.trim(); if (!q || asking) return; asking = {}; const mine = asking; send.disabled = true; out.replaceChildren(el("p", s.thinking, "quiet"));
    let r; try { const g = await guarded(); const chapter = g.basic(q); r = g.stays(q, lang) || (chapter ? {state: "guide", chapter} : null) || await fetch(ASK_URL, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({question: q, lang}), signal: AbortSignal.timeout(60000)}).then(x => x.json()); if (r.state === "nothing") r.chapter = g.basic(q, true) } catch (error) { console.error(error); r = {state: "off"} }
    if (asking === mine) asking = null; send.disabled = false; if (!out.isConnected) return; answered(out, q, r) };
  const row = el("div", "", "go"); row.append(send, left); form.append(name, field, privacy, row); box.replaceChildren(...head, form, el("p", s.ideas, "quiet"), ideas, out); guarded().catch(() => {});
}
// A chapter of the simple guide, as it is: people may read it, the AI does not get it.
function explained(chapter) {
  const s = t(), extra = EXTRAS[lang][chapter], c = extra || GUIDE[lang].chapters[chapter - 1], box = el("div", "", "reply"), a = el("a", extra ? extra.src[0] : fill(s.openchapter, chapter)), p = el("p", extra ? `${s.sourcesof}: ` : ""); a.href = extra ? extra.src[1] : `#guia/${chapter}`; if (extra) a.rel = "noopener"; p.append(a); if (extra) p.append(". ", s.booklicense, ". ", s.bookchanged);
  box.append(...c.p.map(x => rich("p", x))); if (c.list) { const ul = el("ul"); for (const [name, text] of c.list) ul.append(el("li", `${name}: ${text}`)); box.append(ul) } if (c.after) box.append(rich("p", c.after));
  return [el("h2", c.t), box, ...c.n ? [rich("p", `**${s.cannot}:** ${c.n}`)] : [], p];
}
// Everything from outside is written as text, never as HTML.
function answered(out, q, r) {
  const s = t(), parts = [], list = el("ol", "", "passages");
  const lines = (text, cls) => { const d = el("div", "", cls); for (const p of text.split(/\n+/).filter(Boolean)) { const e = el("p"); p.split(/(\[\d+\])/).forEach(x => { const m = /^\[(\d+)\]$/.exec(x), at = m && r.sources?.[m[1] - 1]; if (!at) return e.append(x); const b = el("button", x, "cite"); b.type = "button"; b.setAttribute("aria-label", fill(s.openpassage, m[1])); b.onclick = () => { const d = list.children[m[1] - 1].querySelector("details"); d.open = true; d.querySelector("summary").focus(); d.scrollIntoView({block: "center", behavior: still.matches ? "auto" : "smooth"}) }; e.append(b) }); d.append(e) } return d };
  if (r.state === "ok") { parts.push(el("h2", q), lines(r.answer + (r.cut ? "\n" + s.cut : ""), "reply"), el("p", s.byai, "quiet")); if (r.notices?.length) { const n = el("div", "", "note"); n.append(el("b", s.careful), ...r.notices.map(x => el("p", x))); parts.push(n) } if (r.left !== undefined) parts.push(el("p", r.left ? fill(s.left, r.left) : s.leftnone, "quiet")) }
  else if (["help", "health", "trick"].includes(r.state)) {
    parts.push(lines(r.answer, "reply")); const ideas = el("div", "", "ideas"); // general questions, to be sent only if the person wants
    for (const x of r.instead || []) { const b = el("button", x); b.type = "button"; b.onclick = () => { const f = $("question"); f.value = x; f.focus() }; ideas.append(b) } if (ideas.children.length) parts.push(ideas);
  }
  else if (r.chapter) parts.push(el("p", r.state === "guide" ? s.fromguide : s.fromguidenear, "quiet"), ...explained(r.chapter));
  else parts.push(el("p", s.askstate[r.state] || s.askstate.off));
  if (r.sources?.length && r.state !== "help") {
    r.sources.forEach(x => { const li = el("li"), d = el("details"), a = el("a", s.readall); a.href = x.url; a.rel = "noopener"; d.append(el("summary", `${x.title}: ${x.section}`), el("p", x.text + "…"), a); li.append(d); list.append(li) }); parts.push(el("h3", r.state === "ok" ? s.passagesused : s.passagesnear), list);
  }
  out.replaceChildren(...parts); out.scrollIntoView({block: "nearest", behavior: still.matches ? "auto" : "smooth"});
}
