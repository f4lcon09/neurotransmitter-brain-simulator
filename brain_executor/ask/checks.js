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
  const it = {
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
      if (who) add(who); if (n.length) add("numbers", n.join("; ")); if (u.length) add("links", u.join(" ")); if (c.length) add("uncertain", c.map(i => `[${i}]`).join(", ")); return out;
    }};
  return it;
}
