// SN PowerSolutions, formulier van snpowersolutions.be
// Ontvangt de aanvraag met foto's en stuurt ze via Resend door naar power@sninfrasolutions.be

const TO = "power@sninfrasolutions.be";
const FROM = "Website SN PowerSolutions <formulier@snpowersolutions.be>";
const ALLOWED_ORIGINS = ["https://snpowersolutions.be", "https://www.snpowersolutions.be"];
const MAX_FILES = 5;
const MAX_FILE = 8 * 1024 * 1024;   // per bestand
const MAX_TOTAL = 15 * 1024 * 1024; // alles samen
const FIELDS = [
  ["naam", "Naam"],
  ["gemeente", "Gemeente"],
  ["email", "E-mail"],
  ["telefoon", "Telefoon"],
  ["type", "Soort werk"],
  ["ouder_dan_10_jaar", "Woning ouder dan 10 jaar"],
  ["omschrijving", "Omschrijving"],
];

function cors(origin) {
  const ok = ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0];
  return {
    "Access-Control-Allow-Origin": ok,
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Vary": "Origin",
  };
}

function reply(origin, status, body) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json", ...cors(origin) },
  });
}

function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

function toBase64(buf) {
  const bytes = new Uint8Array(buf);
  let bin = "";
  for (let i = 0; i < bytes.length; i += 0x8000) {
    bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
  }
  return btoa(bin);
}

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";

    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(origin) });
    if (request.method !== "POST") return reply(origin, 405, { ok: false, error: "method" });

    const isTest = env.TEST_KEY && request.headers.get("X-Test-Key") === env.TEST_KEY;
    if (!isTest && !ALLOWED_ORIGINS.includes(origin)) return reply(origin, 403, { ok: false, error: "origin" });

    let form;
    try { form = await request.formData(); } catch { return reply(origin, 400, { ok: false, error: "form" }); }

    // spamval: verborgen veld moet leeg zijn, en het formulier moet minstens 3 seconden open staan
    if (form.get("botcheck")) return reply(origin, 200, { ok: true });
    const started = Number(form.get("t") || 0);
    if (!isTest && (!started || Date.now() - started < 3000)) return reply(origin, 200, { ok: true });

    const val = (k) => String(form.get(k) || "").trim().slice(0, 4000);
    for (const k of ["naam", "gemeente", "email", "type", "omschrijving"]) {
      if (!val(k)) return reply(origin, 400, { ok: false, error: "verplicht" });
    }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val("email"))) return reply(origin, 400, { ok: false, error: "email" });

    const files = form.getAll("bijlage").filter((f) => f && typeof f === "object" && f.size > 0);
    if (files.length > MAX_FILES) return reply(origin, 400, { ok: false, error: "teveel" });
    let total = 0;
    const attachments = [];
    for (const f of files) {
      const okType = f.type.startsWith("image/") || f.type === "application/pdf";
      if (!okType || f.size > MAX_FILE) return reply(origin, 400, { ok: false, error: "bestand" });
      total += f.size;
      if (total > MAX_TOTAL) return reply(origin, 400, { ok: false, error: "groot" });
      attachments.push({ filename: f.name.replace(/[^\w.\- ]/g, "_").slice(0, 80) || "bijlage", content: toBase64(await f.arrayBuffer()) });
    }

    const rows = FIELDS.filter(([k]) => val(k))
      .map(([k, label]) => `<tr><td style="padding:6px 12px 6px 0;color:#666;vertical-align:top">${label}</td><td style="padding:6px 0">${esc(val(k)).replace(/\n/g, "<br>")}</td></tr>`)
      .join("");
    const html = `<div style="font-family:Arial,sans-serif;font-size:15px">
      <p><strong>${isTest ? "Maandtest van het formulier, alles werkt." : "Nieuwe aanvraag via snpowersolutions.be"}</strong></p>
      <table style="border-collapse:collapse">${rows}</table>
      <p style="color:#666">${attachments.length} bijlage(n). Antwoorden op deze mail gaat rechtstreeks naar de klant.</p></div>`;

    const subject = isTest
      ? "Maandtest formulier, alles werkt"
      : `Aanvraag ${val("type")} | ${val("naam")}, ${val("gemeente")}`;

    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({ from: FROM, to: [TO], reply_to: val("email"), subject, html, attachments }),
    });

    if (!res.ok) return reply(origin, 502, { ok: false, error: "verzenden" });
    return reply(origin, 200, { ok: true });
  },
};
