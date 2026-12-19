// Warteliste mit Empfehlungs-Link. Alles privat im Vercel-Blob-Store (Frankfurt):
//   warteliste/<datum>/<id>.json   Anmeldung (E-Mail, Sprache, Land, Einwilligung, Code, geworben von)
//   mitglieder/<id>.json           Code je E-Mail (für erneute Anmeldung)
//   codes/<code>.json              Code -> id
//   empfehlungen/<code>/<id>.json  wer über welchen Code kam
// <id> = E-Mail als base64url. Rabatt: 10 % Start, +5 % je Freund, höchstens 20 %.
import { put, get, list } from "@vercel/blob";
import { randomInt } from "node:crypto";

const MAIL = /^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,24}$/i;
const CODE = /^[a-z2-9]{6}$/;
const ABC = "abcdefghjkmnpqrstuvwxyz23456789";
const OPT = { access: "private", contentType: "application/json", addRandomSuffix: false, allowOverwrite: true };
export const BASE = 10, STEP = 5, MAX = 20;

const newCode = () => Array.from({ length: 6 }, () => ABC[randomInt(ABC.length)]).join("");
async function readJson(path) {
  try {
    const r = await get(path, { access: "private" });
    if (!r || r.statusCode !== 200) return null;
    return JSON.parse(await new Response(r.stream).text());
  } catch { return null; }
}
async function friends(code) {
  const r = await list({ prefix: `empfehlungen/${code}/`, limit: 100 });
  return r.blobs.length;
}
// Willkommens-Mail über Resend. Läuft nur, wenn RESEND_API_KEY gesetzt und monobiss.at bei Resend bestätigt ist.
const FROM = process.env.MAIL_FROM || "Monobiss <hallo@monobiss.at>";
function welcome(lang, code) {
  const link = `https://monobiss.at/?ref=${code}`;
  const en = lang === "en";
  const subject = en ? "You're on the Monobiss waitlist" : "Du bist auf der Monobiss-Warteliste";
  const p = en ? [
    "Hi,", "thanks for joining! Monobiss makes dog treats with just one ingredient: one protein, air-dried, no grain, no sugar.",
    "We launch in January. You'll be the first to know and get <b>10% off</b> your first order.",
    `<b>Want more?</b> Share your personal link. Every friend who joins adds 5%, up to 20%:<br><a href="${link}">${link}</a>`,
    "Woof,<br>your Monobiss team"
  ] : [
    "Hallo,", "danke fürs Eintragen! Monobiss macht Hundesnacks aus nur einer Zutat: eine Proteinquelle, luftgetrocknet, ohne Getreide und ohne Zucker.",
    "Wir starten im Jänner. Du erfährst es als Erstes und bekommst <b>10 %</b> auf deine erste Bestellung.",
    `<b>Mehr Rabatt?</b> Teile deinen persönlichen Link. Jeder Freund, der sich einträgt, bringt dir 5 % mehr, bis zu 20 %:<br><a href="${link}">${link}</a>`,
    "Wuff,<br>dein Monobiss-Team"
  ];
  const foot = en ? "Don't want these emails? Just reply with \"unsubscribe\" and we'll delete your data."
                  : "Keine Mails mehr? Antworte einfach mit \"Abmelden\", dann löschen wir deine Daten.";
  const html = `<div style="font-family:Arial,sans-serif;max-width:560px;margin:auto;color:#1d1a16;line-height:1.55">
<div style="background:#ffd23f;padding:22px 26px;border-radius:18px 18px 0 0;font-size:26px;font-weight:bold">Monobiss</div>
<div style="border:2px solid #ffd23f;border-top:0;padding:8px 26px 20px;border-radius:0 0 18px 18px">${p.map(x => `<p>${x}</p>`).join("")}</div>
<p style="font-size:12px;color:#5d574c">${foot}<br>DKS Enterprise GmbH (in Gründung), Schwendergasse 33, 1150 Wien, Österreich · monobiss.at</p></div>`;
  const text = p.join("\n\n").replace(/<br>/g, "\n").replace(/<[^>]+>/g, "") + "\n\n" + foot;
  return { subject, html, text };
}
async function sendWelcome(email, lang, code) {
  const key = process.env.RESEND_API_KEY;
  if (!key) return;
  const m = welcome(lang, code);
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST", headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify({ from: FROM, to: [email], reply_to: process.env.MAIL_REPLY_TO || "severin@dks-partner.at", subject: m.subject, html: m.html, text: m.text })
  });
  if (!r.ok) console.error("welcome mail", r.status, (await r.text()).slice(0, 200));
}

const status = n => ({ friends: n, discount: Math.min(MAX, BASE + STEP * n) });

export default async function handler(req, res) {
  try {
    if (req.method === "GET") {
      const code = String(req.query?.code || "").toLowerCase();
      if (!CODE.test(code) || !(await readJson(`codes/${code}.json`))) return res.status(404).json({ ok: false });
      return res.status(200).json({ ok: true, code, ...status(await friends(code)) });
    }
    if (req.method !== "POST") return res.status(405).json({ ok: false });
    let b = req.body;
    if (typeof b === "string") { try { b = JSON.parse(b); } catch { b = {}; } }
    b = b || {};
    if (b.website) return res.status(200).json({ ok: true }); // Spam-Falle
    const email = String(b.email || "").trim().toLowerCase();
    if (!MAIL.test(email) || email.length > 254) return res.status(400).json({ ok: false, error: "email" });
    if (b.consent !== true) return res.status(400).json({ ok: false, error: "consent" });
    const id = Buffer.from(email).toString("base64url");

    const known = await readJson(`mitglieder/${id}.json`);
    if (known?.code) return res.status(200).json({ ok: true, code: known.code, again: true, ...status(await friends(known.code)) });

    let code = newCode();
    for (let i = 0; i < 4 && (await readJson(`codes/${code}.json`)); i++) code = newCode();
    let ref = String(b.ref || "").toLowerCase();
    if (!CODE.test(ref) || ref === code || !(await readJson(`codes/${ref}.json`))) ref = null;

    const entry = {
      email,
      lang: b.lang === "en" ? "en" : "de",
      country: b.country === "DE" ? "DE" : "AT",
      consent: "Warteliste + Rabattcode + Empfehlungs-Code, Datenschutzerklärung akzeptiert",
      code, ref,
      at: new Date().toISOString()
    };
    await put(`warteliste/${entry.at.slice(0, 10)}/${id}.json`, JSON.stringify(entry), OPT);
    await put(`mitglieder/${id}.json`, JSON.stringify({ code, at: entry.at }), OPT);
    await put(`codes/${code}.json`, JSON.stringify({ id }), OPT);
    if (ref) await put(`empfehlungen/${ref}/${id}.json`, JSON.stringify({ at: entry.at }), OPT);
    try { await sendWelcome(email, entry.lang, code); } catch (e) { console.error("welcome mail", e?.message); }
    return res.status(200).json({ ok: true, code, ...status(0) });
  } catch (e) {
    console.error("waitlist", e?.message);
    return res.status(500).json({ ok: false });
  }
}
