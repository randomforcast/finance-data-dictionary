// Backend for community features on Cloudflare Pages Functions + D1.
// Needs: a D1 binding named DB, and a secret env var ADMIN_TOKEN (the owner's admin password, 12+ chars).
// Tables are created automatically on first request.

const J = (o, s = 200) => new Response(JSON.stringify(o), {
  status: s,
  headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
});

const SHORT = /^(bit\.ly|tinyurl\.com|t\.co|goo\.gl|ow\.ly|is\.gd|buff\.ly|rebrand\.ly|cutt\.ly|shorturl\.at|t\.cn|dwz\.cn|url\.cn|tiny\.cc|s\.id|rb\.gy)$/i;
const EXE = /\.(exe|msi|apk|bat|cmd|scr|dmg|pkg|jar|vbs|ps1|sh|com|app|iso)(\?|#|$)/i;
const LINK = /(https?:\/\/|www\.|\b[a-z0-9-]+\.(com|net|org|cn|io|xyz|top|ru|info|biz)\b)/i;

function badUrl(s) {
  let x;
  try { x = new URL(s); } catch { return true; }
  if (x.protocol !== "https:") return true;
  if (/^\d+\.\d+\.\d+\.\d+$/.test(x.hostname) || x.hostname.includes(":") || x.hostname === "localhost") return true;
  if (SHORT.test(x.hostname) || EXE.test(x.pathname) || x.username || x.password) return true;
  return s.length > 400;
}

const str = (v, n) => String(v ?? "").trim().slice(0, n);

let ready = false;
async function init(db) {
  if (ready) return;
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS subs(id TEXT PRIMARY KEY, ts TEXT, ip TEXT, name TEXT, url TEXT, descr TEXT, files TEXT, paper TEXT, author TEXT, countries TEXT, status TEXT DEFAULT 'pending', dts TEXT)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS comments(id TEXT PRIMARY KEY, e TEXT, name TEXT, t TEXT, k TEXT, ts TEXT, ip TEXT, status TEXT)`),
    db.prepare(`CREATE INDEX IF NOT EXISTS comments_e ON comments(e, status)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS hits(ip TEXT, kind TEXT, day TEXT, n INTEGER, PRIMARY KEY(ip, kind, day))`),
  ]);
  ready = true;
}

// One rate-limit bucket per IPv4 address, and per /64 for IPv6: a single IPv6 connection
// usually controls a whole /64, so counting each address separately would let one visitor
// rotate addresses and skip the per-visitor limits.
function ipKey(ip) {
  if (!ip.includes(":")) return ip;
  const [a, b = ""] = ip.split("::");
  const head = a ? a.split(":") : [], tail = b ? b.split(":") : [];
  const full = head.concat(Array(Math.max(0, 8 - head.length - tail.length)).fill("0"), tail);
  return full.slice(0, 4).map(h => (h || "0").toLowerCase().replace(/^0+(?=.)/, "")).join(":") + "::/64";
}

async function ipHash(req, env) {
  const ip = ipKey(req.headers.get("cf-connecting-ip") || "");
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(ip + "|" + (env.ADMIN_TOKEN || "fd")));
  return [...new Uint8Array(d)].slice(0, 8).map(b => b.toString(16).padStart(2, "0")).join("");
}

// Site-wide daily caps, whatever the number of visitors: they bound how many rows anyone can
// write to the database in a day, so a flood from many addresses cannot run up usage.
// Once a cap is reached, further requests that day are refused with a read only, no write.
const CAP = { submit: 50, comment: 300, broken: 300, adminfail: 100 };

async function capped(db, kind) {
  const day = new Date().toISOString().slice(0, 10);
  const r = await db.prepare("SELECT n FROM hits WHERE ip='*' AND kind=? AND day=?").bind(kind, day).first();
  return !!r && r.n >= CAP[kind];
}

async function allow(db, ip, kind, max) {
  const day = new Date().toISOString().slice(0, 10);
  if (await capped(db, kind)) return false;
  await db.prepare(
    "INSERT INTO hits(ip,kind,day,n) VALUES('*',?,?,1) ON CONFLICT(ip,kind,day) DO UPDATE SET n=n+1"
  ).bind(kind, day).run();
  const r = await db.prepare(
    "INSERT INTO hits(ip,kind,day,n) VALUES(?,?,?,1) ON CONFLICT(ip,kind,day) DO UPDATE SET n=n+1 RETURNING n"
  ).bind(ip, kind, day).first();
  return r.n <= max;
}

function isAdmin(req, env) {
  const want = env.ADMIN_TOKEN || "";
  const got = req.headers.get("x-admin-token") || "";
  if (want.length < 12 || got.length !== want.length) return false;
  let d = 0;
  for (let i = 0; i < want.length; i++) d |= want.charCodeAt(i) ^ got.charCodeAt(i);
  return d === 0;
}

const newId = p => p + Date.now().toString(36) + Math.random().toString(36).slice(2, 8);

export async function onRequest({ request, env, params }) {
  const db = env.DB;
  if (!db) return J({ error: "no_db" }, 503);
  await init(db);
  const path = (params.path || []).join("/");
  const url = new URL(request.url);
  const post = request.method === "POST";
  let body = {};
  if (post) {
    // Read at most 20 kB, whether or not the sender states a length.
    if ((request.headers.get("content-length") | 0) > 20000) return J({ error: "bad" }, 413);
    let raw = "";
    if (request.body) {
      const reader = request.body.getReader(), dec = new TextDecoder();
      let size = 0;
      for (;;) {
        const { done, value } = await reader.read();
        if (done) break;
        size += value.byteLength;
        if (size > 20000) { await reader.cancel(); return J({ error: "bad" }, 413); }
        raw += dec.decode(value, { stream: true });
      }
      raw += dec.decode();
    }
    try { body = JSON.parse(raw); } catch { return J({ error: "bad" }, 400); }
    if (!body || typeof body !== "object" || Array.isArray(body)) return J({ error: "bad" }, 400);
  }

  // ---- public
  if (path === "approved" && !post) {
    const { results } = await db.prepare("SELECT id,name,url,descr,files,paper,author,countries FROM subs WHERE status='ok' ORDER BY dts").all();
    return J({ items: results.map(r => ({ ...r, desc: r.descr, descr: undefined, countries: JSON.parse(r.countries || "[]") })) });
  }

  if (path === "status" && !post) {
    const ks = (url.searchParams.get("k") || "").split(",").filter(k => /^s[a-z0-9]{6,20}$/.test(k)).slice(0, 50);
    const s = {};
    if (ks.length) {
      const { results } = await db.prepare(`SELECT id,status FROM subs WHERE id IN (${ks.map(() => "?").join(",")})`).bind(...ks).all();
      for (const r of results) if (r.status !== "pending") s[r.id] = r.status;
    }
    return J({ s });
  }

  if (path === "comments" && !post) {
    const e = str(url.searchParams.get("e"), 80);
    const { results } = await db.prepare("SELECT name,t,ts FROM comments WHERE e=? AND k='comment' AND status='ok' ORDER BY ts LIMIT 200").bind(e).all();
    return J({ items: results });
  }

  if (path === "submit" && post) {
    if (body.hp) return J({ k: newId("s") }); // honeypot: pretend success
    const s = {
      name: str(body.name, 150), url: str(body.url, 400), desc: str(body.desc, 1500), files: str(body.files, 1500),
      paper: str(body.paper, 300), author: str(body.author, 200),
      countries: Array.isArray(body.countries) ? body.countries.filter(c => /^[A-Z]{2}$/.test(c)).slice(0, 20) : [],
    };
    if (!s.name || badUrl(s.url) || s.desc.length < 40 || (!s.paper && !s.author)) return J({ error: "bad" }, 400);
    const ip = await ipHash(request, env);
    if (!(await allow(db, ip, "submit", 5))) return J({ error: "rate" }, 429);
    const dup = await db.prepare("SELECT 1 FROM subs WHERE url=? AND status!='no'").bind(s.url).first();
    if (dup) return J({ error: "dup" }, 409);
    const k = newId("s");
    await db.prepare("INSERT INTO subs(id,ts,ip,name,url,descr,files,paper,author,countries,status) VALUES(?,?,?,?,?,?,?,?,?,?,'pending')")
      .bind(k, new Date().toISOString(), ip, s.name, s.url, s.desc, s.files, s.paper, s.author, JSON.stringify(s.countries)).run();
    return J({ k });
  }

  if (path === "comment" && post) {
    const k = body.k === "broken" ? "broken" : "comment";
    const e = str(body.e, 80), t = str(body.t, 1000), name = str(body.name, 40);
    if (body.hp) return J({ ok: true });
    if (!/^[\w.-]{1,80}$/.test(e) || !t) return J({ error: "bad" }, 400);
    const ip = await ipHash(request, env);
    if (!(await allow(db, ip, k, k === "broken" ? 20 : 15))) return J({ error: "rate" }, 429);
    // Link reports are private to the owner; comments with links wait for review.
    const status = k === "broken" ? "report" : (LINK.test(t) || LINK.test(name)) ? "held" : "ok";
    await db.prepare("INSERT INTO comments(id,e,name,t,k,ts,ip,status) VALUES(?,?,?,?,?,?,?,?)")
      .bind(newId("c"), e, name, t, k, new Date().toISOString(), ip, status).run();
    return J({ ok: true, held: status === "held" });
  }

  // ---- owner only
  if (path.startsWith("admin/")) {
    // Brute-force guard: at most 10 wrong passwords per visitor per day, and 100 site-wide.
    // If someone uses up the site-wide 100, sign-in pauses until the next day (UTC) for everyone, owner included.
    const ip = await ipHash(request, env), day = new Date().toISOString().slice(0, 10);
    const f = await db.prepare("SELECT n FROM hits WHERE ip=? AND kind='adminfail' AND day=?").bind(ip, day).first();
    if ((f && f.n >= 10) || (await capped(db, "adminfail"))) return J({ error: "rate" }, 429);
    if (!isAdmin(request, env)) { await allow(db, ip, "adminfail", 10); return J({ error: "auth" }, 401); }
    const act = path.slice(6);
    if (act === "queue" && !post) {
      const old = new Date(Date.now() - 7 * 864e5).toISOString().slice(0, 10);
      await db.prepare("DELETE FROM hits WHERE day < ?").bind(old).run();
      const subs = (await db.prepare("SELECT id,ts,name,url,descr,files,paper,author,countries FROM subs WHERE status='pending' ORDER BY ts").all()).results
        .map(r => ({ k: r.id, ts: r.ts, name: r.name, url: r.url, desc: r.descr, files: r.files, paper: r.paper, author: r.author, countries: JSON.parse(r.countries || "[]") }));
      const reports = (await db.prepare("SELECT id,e,t,ts FROM comments WHERE status='report' ORDER BY ts DESC LIMIT 200").all()).results;
      const comments = (await db.prepare("SELECT id,e,name,t,ts,status FROM comments WHERE k='comment' AND status IN ('ok','held') ORDER BY ts DESC LIMIT 100").all()).results;
      return J({ subs, reports, comments });
    }
    if (act === "decide" && post) {
      const k = str(body.k, 40);
      await db.prepare("UPDATE subs SET status=?, dts=? WHERE id=?").bind(body.ok ? "ok" : "no", new Date().toISOString(), k).run();
      return J({ ok: true });
    }
    if (act === "unpublish" && post) {
      const k = str(body.id, 40).replace(/^c-/, "");
      await db.prepare("UPDATE subs SET status='no', dts=? WHERE id=?").bind(new Date().toISOString(), k).run();
      return J({ ok: true });
    }
    if (act === "comment" && post) {
      const st = body.status === "ok" ? "ok" : "hidden";
      await db.prepare("UPDATE comments SET status=? WHERE id=?").bind(st, str(body.id, 40)).run();
      return J({ ok: true });
    }
    if (act === "export" && !post) {
      // Everything, for the monthly maintenance run (to fold approved entries into data.json).
      const subs = (await db.prepare("SELECT id,ts,name,url,descr,files,paper,author,countries,status,dts FROM subs ORDER BY ts").all()).results;
      const comments = (await db.prepare("SELECT id,e,name,t,k,ts,status FROM comments ORDER BY ts").all()).results;
      return J({ subs, comments });
    }
  }
  return J({ error: "not_found" }, 404);
}
