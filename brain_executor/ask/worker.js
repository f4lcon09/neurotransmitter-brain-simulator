// The piece between the public page and Groq: it holds the key, picks the passages, counts the use and checks the answer.
// The browser sends only the question. Questions and answers are never written anywhere.
import {guard, plain} from "./checks.js";
import material from "./material.json" with {type: "json"};

const MAX_QUESTION = 500, CONTEXT = 7000, PIECES = 6, MAX_BODY = 4000;
const check = guard(material.guard), stop = new Set(material.stop);

export function words(text) {
  for (const [a, b] of [["α", " alpha "], ["β", " beta "], ["ρ", " rho "], ["alfa", "alpha"]]) text = text.toLowerCase().replaceAll(a, b);
  return (plain(text).match(/[a-z0-9]+/g) || []).filter(w => !stop.has(w) && w.length > 1).map(w => w.replace(/s+$/, ""));
}
// Same BM25 as assistant.py, over an index made in advance: the free plan allows little computing per request.
export function search(question, lang) {
  const {docs, sizes, index} = material.passages[lang], mean = sizes.reduce((a, b) => a + b, 0) / sizes.length || 1, scores = new Float64Array(docs.length);
  for (const w of new Set(words(question))) { const found = Object.hasOwn(index, w) ? index[w] : []; if (!found.length) continue; const idf = Math.log(1 + (docs.length - found.length + .5) / (found.length + .5)); for (const [i, c] of found) scores[i] += idf * c * 2.2 / (c + 1.2 * (.25 + .75 * sizes[i] / mean)) }
  const out = []; let used = 0; for (const i of [...docs.keys()].sort((a, b) => scores[b] - scores[a])) { if (scores[i] <= 0 || out.length === PIECES) break; const [, , intro, text] = docs[i], size = intro.length + text.length; if (used + size <= CONTEXT) { out.push(docs[i]); used += size } }
  return out;
}
export function named(question) {
  const asked = new Set(words(question)), about = material.about.some(w => asked.has(w));
  return material.scenarios.filter(s => s.own.some(w => asked.has(w)) || (about && s.mechanism.some(w => asked.has(w)))).slice(0, 4);
}
export function messages(question, lang, found) {
  const text = found.map(([f, h, n, t], i) => `[${i+1}] ${f} > ${h}\n${n ? `(start of this section: ${n})\n` : ""}${t}`).join("\n\n") || "(no passage found)";
  const data = [...material.simulation, ...named(question).map(s => s.line)].join("\n"), sent = `PASSAGES\n${text}\n\nSIMULATION DATA\n${data}`;
  return {sent, list: [{role: "system", content: material.rules[lang]}, {role: "user", content: `${sent}\n\nQUESTION\n${question}`}]};
}
const tidy = a => a.replace(/\u3010(\d+)[^\u3011]*\u3011/g, "[$1]").replaceAll("**", "").replace(/^#+ +/gm, "");
const sources = (found, lang) => found.map(([f, h, , t]) => ({title: material.titles[f] || f, section: h, url: `${material.repo}${lang === "pt" ? "pt-BR" : "en"}/${f}`, text: t.replace(/^#+.*\n+/, "").replace(/\[([^\]]+)\]\([^)]*\)/g, "$1").replace(/[*`]/g, "").slice(0, 420)}));

async function groq(env, list) {
  const model = env.MODEL || material.model, body = {model, messages: list, temperature: .2, max_completion_tokens: 1500}; if (model.startsWith("openai/gpt-oss")) body.reasoning_effort = "low";
  const r = await fetch(env.GROQ_URL || material.url, {method: "POST", redirect: "error", signal: AbortSignal.timeout(45000), headers: {Authorization: `Bearer ${env.GROQ_API_KEY}`, "Content-Type": "application/json"}, body: JSON.stringify(body)});
  if (!r.ok) { await r.body?.cancel(); throw Object.assign(Error("groq"), {code: r.status}) }
  const c = (await r.json()).choices[0]; if (!c.message.content) throw Error("empty"); return {answer: tidy(c.message.content), cut: c.finish_reason === "length"};
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "", allowed = (env.ORIGINS || "").split(",").map(x => x.trim()).filter(Boolean), head = {"Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff", Vary: "Origin"};
    const reply = (body, status = 200) => new Response(JSON.stringify(body), {status, headers: head});
    if (!allowed.includes(origin)) return reply({state: "refused"}, 403);
    head["Access-Control-Allow-Origin"] = origin;
    if (request.method === "OPTIONS") return new Response(null, {status: 204, headers: {...head, "Access-Control-Allow-Methods": "POST", "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Max-Age": "86400"}});
    if (request.method !== "POST") return reply({state: "bad"}, 405);
    let question, lang;
    try { const raw = await request.text(); if (raw.length > MAX_BODY) throw 0; ({question, lang} = JSON.parse(raw)); question = question.trim(); if (!question || question.length > MAX_QUESTION || !Object.hasOwn(material.passages, lang)) throw 0 } catch { return reply({state: "bad"}, 400) }
    const stays = check.stays(question, lang); if (stays) return reply(stays); // danger, someone's health or a trick: never sent to the AI
    const found = search(question, lang), read = sources(found, lang);
    if (!found.length && !named(question).length && !words(question).some(w => material.about.includes(w))) return reply({state: "nothing"}); // nothing to read: the AI would answer from memory
    const meter = env.METER.get(env.METER.idFromName("site")), limits = {site: +env.SITE_DAY || 90, person: +env.PERSON_DAY || 5, minute: +env.SITE_MINUTE || 2}, turn = await meter.take(request.headers.get("CF-Connecting-IP") || "?", limits);
    if (turn.state !== "ok") return reply({state: turn.state, sources: read});
    try {
      const {sent, list} = messages(question, lang, found), {answer, cut} = await groq(env, list);
      if (check.unsafe(answer)) return reply({state: "health", answer: material.guard.replies.judge[lang], instead: [material.guard.insteadAny[lang === "pt" ? 0 : 1]]}); // second barrier: the model judged someone, or saw that the question does
      if (check.nothing(answer)) return reply({state: "nothing", left: turn.left}); // what has no source is not shown
      return reply({state: "ok", answer, cut, left: turn.left, sources: read, notices: [...check.level(question) === "care" ? [material.guard.careNote[lang]] : [], ...named(question).map(s => s.caveat[lang]), ...check.notices(question, answer, sent, found.map(([, h, n, t]) => `${h}\n${n}\n${t}`), lang)]});
    } catch (e) { if (e.code !== 429) await meter.back(turn.who); return reply({state: e.code === 429 ? "minute" : "off", sources: read}) }
  }
};

// Counts for one day. The address of a visitor is kept only as a mark mixed with a random number that changes every day.
export function counter(sql, now = Date.now) {
  sql.exec("CREATE TABLE IF NOT EXISTS used (day TEXT, who TEXT, n INTEGER, PRIMARY KEY (day, who))"); sql.exec("CREATE TABLE IF NOT EXISTS salt (day TEXT PRIMARY KEY, value TEXT)"); let recent = [];
  const count = (day, who) => [...sql.exec("SELECT n FROM used WHERE day = ? AND who = ?", day, who)][0]?.n || 0, add = (day, who, n) => sql.exec("INSERT INTO used VALUES (?, ?, max(0, ?)) ON CONFLICT (day, who) DO UPDATE SET n = max(0, n + ?)", day, who, n, n);
  const today = () => new Date(now()).toISOString().slice(0, 10);
  const mark = async (day, address) => { if (address.includes(":")) address = address.split(":").slice(0, 4).join(":"); // one home has many IPv6 addresses
    let salt = [...sql.exec("SELECT value FROM salt WHERE day = ?", day)][0]?.value; if (!salt) { salt = crypto.randomUUID(); sql.exec("DELETE FROM salt"); sql.exec("DELETE FROM used WHERE day <> ?", day); sql.exec("INSERT INTO salt VALUES (?, ?)", day, salt) } const h = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(salt + address)); return [...new Uint8Array(h).slice(0, 12)].map(x => x.toString(16).padStart(2, "0")).join("") };
  return {
    async take(address, limits) {
      const day = today(), who = await mark(day, address), mine = count(day, who); recent = recent.filter(x => now() - x < 60000);
      if (mine >= limits.person) return {state: "person"}; if (count(day, "all") >= limits.site) return {state: "site"}; if (recent.length >= limits.minute) return {state: "minute"};
      recent.push(now()); add(day, who, 1); add(day, "all", 1); return {state: "ok", who, left: limits.person - mine - 1};
    },
    async back(who) { const day = today(); add(day, who, -1); add(day, "all", -1) }
  };
}
