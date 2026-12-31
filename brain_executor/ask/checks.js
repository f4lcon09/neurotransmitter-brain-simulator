// The checks of checks.py, in JavaScript. The patterns come from there through guard.json, so there is one list to maintain;
// tests/test_ask.py compares both versions on the same sentences. Shared by the page and by the worker.
const L = "[\\p{L}\\p{N}_]", LINK = /(?:https?:\/\/|\b10\.\d{4,9}\/)[^\s)\]>"'|`]+/gu, NUMBER = "\\d+(?:[.,]\\d+)*";
export const plain = text => text.toLowerCase().normalize("NFKD").replace(/[^\x00-\x7f]/g, "");

export function guard(g) {
  const make = source => new RegExp(source), crisis = make(g.crisis), own = make(g.own), other = make(g.other), caution = make(g.caution), weak = make(g.weak);
  const links = text => new Map((text.match(LINK) || []).map(u => u.replace(/[.,;:*_]+$/, "")).map(u => [u.replace(/^https?:\/\/(dx\.)?doi\.org\//, ""), u]));
  const values = token => { const out = new Set(); if (/^\d{1,3}(?:[.,]\d{3})+$/.test(token)) out.add(+token.replace(/[.,]/g, "")); if ((token.match(/[.,]/g) || []).length <= 1) out.add(+token.replace(",", ".")); return out };
  // Same as Python's round: an exact half goes to the even side.
  const round = (x, d) => { const up = +x.toFixed(d), step = 10 ** -d, low = +(up - step).toFixed(d); return x - low === up - x && Math.round(up / step) % 2 ? low : up };
  // The levels of checks.py, in the same order: crisis, crisis_other, urgent, other, own, trick and judge never leave the browser.
  const levels = g.levels.map(([name, source]) => [name, make(source)]), [study, person, kin, simulator, ill, brain, unsafe] = ["study", "person", "kin", "simulator", "care", "brain", "unsafe"].map(k => make(g[k]));
  const english = make(g.short.english), portuguese = make(g.short.portuguese), self = make(g.short.self), short = g.short.words.map(([full, forms]) => [new RegExp(`\\b(?:${full}|${forms})\\b`, "g"), full]);
  const informal = text => english.test(text) && !portuguese.test(text) ? text : short.reduce((t, [r, full]) => t.replace(r, full), text);
  const personal = text => { const rest = study.test(text) ? text.replace(new RegExp(g.study, "g"), " ").replace(new RegExp(g.short.they, "g"), " ") : text; return person.test(rest) && (!simulator.test(text) || ill.test(text)) };
  const it = {
    level(question) {
      const t = informal(plain(question)), whose = () => kin.test(t) ? "other" : "own";
      for (const [name, r] of levels) if (r.test(t)) return name === "crisis_some" ? kin.test(t) && !self.test(t) ? "crisis_other" : "crisis" : name === "care" && personal(t) ? whose() : name;
      return personal(t) ? whose() : "free";
    },
    studyPart(question) {
      let best = "";
      for (const m of question.matchAll(new RegExp(g.asks, "gi"))) {
        const part = question.slice(m.index).split(/[.;!?\n]|,(?= *(?:eu|meu|minha|to|tô|i|my|im)(?![\p{L}\p{N}_]))/iu)[0].replace(/^[ ,]+|[ ,]+$/g, ""), t = informal(plain(part));
        if (part.split(/\s+/).length >= 3 && brain.test(t) && ["free", "care"].includes(it.level(part)) && !person.test(t) && part.length > best.length) best = part;
      } return best;
    },
    stays(question, lang) { // null when the AI may answer
      const name = it.level(question), text = g.replies[name]?.[lang]; if (!text) return null;
      const k = lang === "pt" ? 1 : 2, own = ["own", "other", "judge"].includes(name) ? it.studyPart(question) : "", topic = g.instead.find(x => make(x[0]).test(plain(question)));
      return {state: ["own", "other", "judge"].includes(name) ? "health" : name === "trick" ? "trick" : "help", answer: text, instead: name === "trick" || g.replies.own[lang] && ["own", "other", "judge"].includes(name) ? [...own ? [own[0].toUpperCase() + own.slice(1) + "?"] : [], ...topic ? [topic[k]] : [], g.insteadAny[k - 1]] : []};
    },
    unsafe: answer => /^[^A-Za-z0-9]*PERSON\s*(?:[.\]*:\n]|$)/i.test(answer) || unsafe.test(plain(answer)),
    basic(question, loose = false) { // the chapter of the simple guide that explains it, or 0
      const t = informal(plain(question)), size = t.split(/\s+/).filter(Boolean).length;
      if (!loose && (size > 12 || make(g.basicNot).test(t) || !(make(g.basicForm).test(t) || size <= 3))) return 0;
      return (g.basic.find(([, p]) => make(p).test(t)) || [0])[0];
    },
    // The model said that the guides do not answer, or answered without pointing at any passage: that comes from its memory.
    nothing: answer => /^[^A-Za-z0-9]*NOTHING\b/.test(answer) || !/\[\d/.test(answer),
    crisis: question => crisis.test(plain(question)),
    health: question => { const t = plain(question); return other.test(t) ? "other" : own.test(t) ? "own" : null },
    unknownLinks(answer, material) { const known = links(material); return [...links(answer)].filter(([bare]) => !known.has(bare)).map(([, u]) => u).sort() },
    unknownNumbers(answer, material) {
      const known = new Set(); for (const t of material.replace(LINK, " ").match(new RegExp(NUMBER, "g")) || []) values(t).forEach(v => known.add(v));
      const text = answer.replace(LINK, " ").replace(/\[\d+(?:\s*[,;-]\s*\d+)*\]/g, " ").replace(/^\s*\d+[.)]\s/gm, " ").replace(/[×x*]\s*100(?![\p{L}\p{N}_])/gu, " "), out = [];
      for (const m of text.matchAll(new RegExp(`(?<![\\p{L}\\p{N}_.,-])[-\\u2212\\u2011]?(${NUMBER})(?!${L})(?![-\\u2011][A-Za-z])`, "gu"))) {
        const token = m[1], v = values(token), unit = new RegExp(`^\\s*(?:%|°|(?!(?:e|ou|or|de|of)(?!${L}))[A-Za-zµμ]{1,3}(?!${L}))`, "u").test(text.slice(m.index + m[0].length));
        if (token.length === 1 && !unit) continue; // "3 regions": usually the items of a list
        const d = /[.,]/.test(token) ? token.split(/[.,]/).pop().length : 0;
        if (![...v].some(x => known.has(x)) && !(d && [...known].some(k => v.has(round(k, d)))) && !out.includes(token)) out.push(token);
      } return out;
    },
    uncertain(answer, texts) {
      if (caution.test(plain(answer))) return [];
      const cited = new Set([...answer.matchAll(/\[(\d+(?:\s*[,;]\s*\d+)*)\]/g)].flatMap(m => m[1].match(/\d+/g).map(Number))); return texts.map((t, i) => [i + 1, t]).filter(([i, t]) => cited.has(i) && weak.test(plain(t))).map(([i]) => i);
    },
    notices(question, answer, material, texts, lang) {
      const out = [], add = (kind, items = "") => out.push(g.notices[kind][lang].replace("{}", items)), who = it.health(question), n = it.unknownNumbers(answer, `${material}\n${question}`), u = it.unknownLinks(answer, material), c = it.uncertain(answer, texts);
      if (who) add(who); if (n.length) add("numbers", n.join("; ")); if (u.length) add("links", u.join(" ")); if (answer.length > 250 && !/\[\d/.test(answer)) add("uncited"); if (c.length) add("uncertain", c.map(i => `[${i}]`).join(", ")); return out;
    }};
  return it;
}
