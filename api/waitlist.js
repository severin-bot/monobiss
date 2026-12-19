// Warteliste: speichert jede Anmeldung als eigene private Datei im Vercel-Blob-Store (Frankfurt).
import { put } from "@vercel/blob";

const MAIL = /^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,24}$/i;

export default async function handler(req, res) {
  if (req.method !== "POST") return res.status(405).json({ ok: false });
  let b = req.body;
  if (typeof b === "string") { try { b = JSON.parse(b); } catch { b = {}; } }
  b = b || {};
  if (b.website) return res.status(200).json({ ok: true }); // Spam-Falle
  const email = String(b.email || "").trim().toLowerCase();
  if (!MAIL.test(email) || email.length > 254) return res.status(400).json({ ok: false, error: "email" });
  if (b.consent !== true) return res.status(400).json({ ok: false, error: "consent" });
  const entry = {
    email,
    lang: b.lang === "en" ? "en" : "de",
    country: b.country === "DE" ? "DE" : "AT",
    consent: "Warteliste + Rabattcode, Datenschutzerklärung akzeptiert",
    at: new Date().toISOString()
  };
  const key = `warteliste/${entry.at.slice(0, 10)}/${Buffer.from(email).toString("base64url")}.json`;
  try {
    await put(key, JSON.stringify(entry), { access: "private", contentType: "application/json", addRandomSuffix: false, allowOverwrite: true });
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error("waitlist", e?.message);
    return res.status(500).json({ ok: false });
  }
}
