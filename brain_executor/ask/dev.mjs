// Runs the worker on this computer, without Cloudflare: node output/ask/dev.mjs
// Without GROQ_API_KEY in the environment it answers with a clearly marked test text, so no question is spent.
import http from "node:http";
import {DatabaseSync} from "node:sqlite";
import worker, {counter} from "./worker.js";

const port = +process.env.PORT || 8787, db = new DatabaseSync(":memory:"), meter = counter({exec: (q, ...a) => db.prepare(q).all(...a)}), key = process.env.GROQ_API_KEY || "";
const env = {ORIGINS: "http://localhost:8141,http://localhost:8143", GROQ_API_KEY: key || "test", GROQ_URL: key ? "" : `http://127.0.0.1:${port}/fake`, METER: {idFromName: n => n, get: () => meter}, SITE_MINUTE: process.env.SITE_MINUTE || "2", PERSON_DAY: process.env.PERSON_DAY || "5", SITE_DAY: "90"};
http.createServer(async (q, s) => {
  const parts = []; for await (const c of q) parts.push(c); const body = Buffer.concat(parts);
  if (q.url === "/fake") { s.writeHead(200, {"Content-Type": "application/json"}); return s.end(JSON.stringify({choices: [{finish_reason: "stop", message: {content: "[TEXTO DE TESTE, não é uma resposta da IA] Aqui entraria a resposta, com citações como [1] e [2].\n\nEla teria no máximo três parágrafos curtos."}}]})) }
  const r = await worker.fetch(new Request(`http://localhost:${port}${q.url}`, {method: q.method, headers: {...q.headers, "CF-Connecting-IP": q.socket.remoteAddress}, body: body.length ? body : undefined}), env);
  s.writeHead(r.status, Object.fromEntries(r.headers)); s.end(Buffer.from(await r.arrayBuffer()));
}).listen(port, "127.0.0.1", () => console.log(`http://127.0.0.1:${port} ${key ? "with the real Groq" : "with a test answer"}`));
