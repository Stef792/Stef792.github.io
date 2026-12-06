"""Bouwt snpowersolutions.be. Uitvoeren met: python3 _bron/build.py (vanuit eender welke map).
Pas teksten hier aan, niet in de html-bestanden zelf."""
#!/usr/bin/env python3
"""Bouwt de pagina's van SN PowerSolutions. Basis-URL wijzigen bij overstap naar snpowersolutions.be."""
import json, os, urllib.parse

BASE = "https://snpowersolutions.be/"
PHONE_TXT = "0456 98 28 15"
PHONE_TEL = "+32456982815"
MAIL = "power@sninfrasolutions.be"
INSTA = "https://www.instagram.com/snpowersolutions"
WA_TEXT = "Hallo Stef, ik heb een vraag over elektriciteitswerken. Hierbij wat foto's of plannen."
WA = "https://wa.me/32456982815?text=" + urllib.parse.quote(WA_TEXT)
BTW = "BE 1018.747.250"
import hashlib as _h
import os as _os
BRON = _os.path.dirname(_os.path.abspath(__file__))
ROOT = _os.path.dirname(BRON)
_os.chdir(ROOT)  # uitvoer komt in de hoofdmap van de repository
CSS_V = _h.md5(open(_os.path.join(ROOT, "assets", "site.css"), "rb").read()).hexdigest()[:8]
MENU_JS = '<script>\ndocument.querySelectorAll(".jaar").forEach(e=>e.textContent=new Date().getFullYear());\n(function(){const bs=document.querySelectorAll(".menu-btn"),m=document.getElementById("mmenu");if(!bs.length||!m)return;\nfunction set(o){bs.forEach(b=>b.setAttribute("aria-expanded",o));m.hidden=!o;document.body.classList.toggle("menu-open",o);}\nbs.forEach(b=>b.addEventListener("click",()=>set(m.hidden)));m.querySelectorAll("a").forEach(a=>a.addEventListener("click",()=>set(false)));\ndocument.addEventListener("keydown",e=>{if(e.key==="Escape")set(false);});})();\n</script>'
GBP = "https://maps.app.goo.gl/k4v1STGxnq5Dhb7JA"
STREET = "Witte Weg 40"
ZIP_CITY = "3582 Beringen"
I_G = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'

TOWNS = ["Beringen", "Heusden-Zolder", "Lummen", "Ham", "Tessenderlo", "Leopoldsburg", "Houthalen-Helchteren", "Hasselt", "Diepenbeek", "Genk", "Balen", "Mol", "Meerhout", "Laakdal", "Geel", "Westerlo", "Herentals", "Diest", "Scherpenheuvel-Zichem", "Bekkevoort", "Tielt-Winge", "Aarschot"]

SERVICES = [
    ("elektriciteitswerken", "Renovatie & nieuwbouw", "Volledige installaties, nieuwe zekeringkast, extra kringen."),
    ("keuring-arei", "Keuringen & AREI", "Afgekeurd of woning verkopen? Ik breng het in orde."),
    ("laadpaal-thuisbatterij", "Laadpalen & thuisbatterijen", "Laadpaal en thuisbatterij, slim op elkaar afgestemd."),
    ("loxone-domotica", "Loxone domotica", "Slimme woning als Loxone Silver Partner."),
    ("zelfbouwers", "Begeleiding zelfbouwers", "U legt zelf aan, ik zorg voor advies, materiaal, controle en schema's."),
]

SVC_ICON = {
    "elektriciteitswerken": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
    "keuring-arei": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3h6v3H9z"/><path d="M8.5 13l2.5 2.5 4.5-5"/>',
    "laadpaal-thuisbatterij": '<rect x="5" y="3" width="10" height="18" rx="2"/><path d="M11 7l-3 5h4l-3 5"/><path d="M15 9h2a2 2 0 0 1 2 2v5a1.5 1.5 0 0 0 3 0V8l-2-2"/>',
    "loxone-domotica": '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M8.5 12l3.5-3 3.5 3"/><path d="M9.5 11.2V15h5v-3.8"/><path d="M11 19h2"/>',
    "zelfbouwers": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
}
# Foto bovenaan een dienstpagina: slug -> (bestandsnaam zonder extensie, alt-tekst, hoogte bij 800 breed)
HERO_FOTO = {
    "elektriciteitswerken": ("zekeringkast-renovatie", "Zekeringkast in uitvoering bij een renovatie, door SN PowerSolutions", 1067),
    "laadpaal-thuisbatterij": ("laadpaal-gevel", "Laadpaal aan de gevel van een woning, geplaatst door SN PowerSolutions", 819, "60% 50%"),
}
def svc_icon(slug):
    return f'<svg class="svc-ico" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{SVC_ICON[slug]}</svg>'

SIG_SVG = open(_os.path.join(BRON, "handtekening.svg")).read().replace('<svg ','<svg aria-hidden="true" ')

I_PHONE = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/></svg>'
I_WA = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3a.5.5 0 0 0 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>'


def head(r, title, desc, path, extra_ld=(), robots="index, follow"):
    url = BASE + path
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False, indent=1)}</script>\n' for x in extra_ld)
    return f'''<!DOCTYPE html>
<html lang="nl-BE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline' https://cloud.umami.is; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self' https://sn-formulier.stef-neuteleers.workers.dev https://gateway.umami.is https://cloud.umami.is; form-action 'self'; base-uri 'self'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#060808">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_BE">
<meta property="og:site_name" content="SN PowerSolutions">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}og-image.png">
<link rel="icon" type="image/png" href="{r}favicon.png">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="preload" href="{r}assets/fonts/montserrat-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/site.css?v={CSS_V}">
<script defer src="https://cloud.umami.is/script.js" data-website-id="2ccbaeea-86df-45ed-b9c5-fb696b8682c1" data-domains="snpowersolutions.be"></script>
{lds}</head>
<body>
'''


def header(r, home):
    h = "" if home else f"{r}index.html"
    return f'''<header>
  <div class="wrap bar">
    <a class="logo" href="{h or '#top'}" aria-label="SN PowerSolutions, naar de startpagina">
      <img src="{r}logo-mark.svg" alt="" width="77" height="42">
      <span class="logo-text">Power<br>Solutions</span>
    </a>
    <nav aria-label="Hoofdmenu">
      <ul>
        <li class="hide-sm"><a href="{h}#diensten">Diensten</a></li>
        <li class="hide-sm"><a href="{r}loxone-domotica/">Loxone</a></li>
        <li class="hide-sm"><a href="{h}#over-mij">Over mij</a></li>
        <li><a class="call" href="tel:{PHONE_TEL}" aria-label="Bel {PHONE_TXT}">{I_PHONE}<span>{PHONE_TXT}</span></a></li>
        <li><a class="btn" href="{h}#offerte">Contact</a></li>
        <li class="menu-li"><button class="menu-btn" type="button" aria-expanded="false" aria-controls="mmenu"><span class="burger" aria-hidden="true"><i></i><i></i><i></i></span>Menu</button></li>
      </ul>
    </nav>
  </div>
  <nav id="mmenu" class="mmenu" aria-label="Menu" hidden>
    <a href="{h or '#top'}">Home</a>
    <a href="{h}#diensten">Diensten</a>
    <a class="mm-svc" href="{r}elektriciteitswerken/">{svc_icon("elektriciteitswerken")}Renovatie &amp; nieuwbouw</a>
    <a class="mm-svc" href="{r}keuring-arei/">{svc_icon("keuring-arei")}Keuringen &amp; AREI</a>
    <a class="mm-svc" href="{r}laadpaal-thuisbatterij/">{svc_icon("laadpaal-thuisbatterij")}Laadpalen &amp; thuisbatterijen</a>
    <a class="mm-svc" href="{r}loxone-domotica/">{svc_icon("loxone-domotica")}Loxone domotica</a>
    <a class="mm-svc" href="{r}zelfbouwers/">{svc_icon("zelfbouwers")}Begeleiding zelfbouwers</a>
    <a href="{h}#over-mij">Over mij</a>
    <a href="{h}#offerte">Contact</a>
  </nav>
  <div class="wires" aria-hidden="true"><span></span><span></span><span></span></div>
</header>
'''


def footer(r, home):
    h = "" if home else f"{r}index.html"
    links = "".join(f'<a href="{r}{s}/">{n}</a>' for s, n, _ in SERVICES)
    return f'''<footer>
  <div class="wires" aria-hidden="true"><span></span><span></span><span></span></div>
  <div class="wrap foot">
    <img class="foot-logo" src="{r}logo.svg" alt="SN PowerSolutions, algemene elektriciteitswerken" width="131" height="110">
    <div class="foot-info">
      <p>SN PowerSolutions is een handelsnaam van SN InfraSolutions, zaakvoerder Stef Neuteleers</p>
      <p>{STREET}, {ZIP_CITY} · Ondernemingsnummer {BTW}</p>
      <p><a href="tel:{PHONE_TEL}">{PHONE_TXT}</a> · <a href="mailto:{MAIL}">{MAIL}</a></p>
      <div class="foot-links">{links}<a href="{GBP}" rel="noopener" target="_blank">Google</a><a href="{r}privacy/">Privacyverklaring</a></div>
      <p class="foot-area">Actief in Beringen, Heusden-Zolder, Lummen, Ham, Tessenderlo, Leopoldsburg, Hasselt, Diest en omgeving · © <span class="jaar">2026</span></p>
    </div>
  </div>
</footer>
<nav class="mbar" aria-label="Snel contact">
  <a href="tel:{PHONE_TEL}">{I_PHONE}Bel</a>
  <a class="wa" href="{WA}" rel="noopener">{I_WA}WhatsApp</a>
  <a class="off" href="{h}#offerte">Contact</a>
</nav>
{MENU_JS}
'''


BUSINESS = {
    "@context": "https://schema.org",
    "@type": "Electrician",
    "@id": BASE + "#bedrijf",
    "name": "SN PowerSolutions",
    "legalName": "SN InfraSolutions",
    "url": BASE,
    "logo": BASE + "logo.svg",
    "image": BASE + "og-image.png",
    "slogan": "Algemene elektriciteitswerken",
    "telephone": PHONE_TEL,
    "email": MAIL,
    "vatID": "BE1018747250",
    "priceRange": "€€",
    "founder": {"@type": "Person", "name": "Stef Neuteleers", "jobTitle": "Zaakvoerder en elektricien", "image": BASE + "stef-neuteleers.jpg"},
    "award": "Loxone Silver Partner",
    "knowsAbout": ["AREI", "Loxone", "Domotica", "Laadpalen", "Thuisbatterij", "Keuring elektriciteit"],
    "address": {"@type": "PostalAddress", "streetAddress": STREET, "postalCode": "3582", "addressLocality": "Beringen", "addressRegion": "Limburg", "addressCountry": "BE"},
    "areaServed": [{"@type": "AdministrativeArea", "name": n} for n in ["Limburg", "Kempen", "Vlaams-Brabant"]]
    + [{"@type": "City", "name": n} for n in TOWNS],
    "sameAs": [GBP],
    "hasMap": GBP,
}


def faq_ld(qas):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}


def faq_html(qas, first_open=True):
    out = []
    for i, (q, a) in enumerate(qas):
        op = " open" if (i == 0 and first_open) else ""
        out.append(f'<details{op}><summary>{q}</summary><p>{a}</p></details>')
    return '<div class="faq">' + "".join(out) + "</div>"


def write(path, html):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w").write(html)


# ---------------------------------------------------------------- HOME
HOME_FAQ = [
    ("Hoe verloopt een offerte?",
     "Na een plaatsbezoek of op basis van uw plannen krijgt u een gedetailleerde offerte. Zo weet u vooraf waar u aan toe bent."),
    ("Betaal ik 6% of 21% btw?",
     "Voor renovatie van een privéwoning ouder dan 10 jaar geldt in de meeste gevallen 6% btw. Voor nieuwbouw is dat 21%. Het juiste tarief staat in de offerte."),
    ("In welke regio werkt u?",
     "In Limburg, de Kempen en Vlaams-Brabant, vanuit Beringen. Onder meer in Beringen, Heusden-Zolder, Lummen, Ham, Tessenderlo, Leopoldsburg, Hasselt en Diest."),
]


def home():
    r = ""
    cards = "".join(f'''<article class="service"><h3>{svc_icon(s)}{n}</h3><p>{d}</p><a class="more" href="{s}/">Meer over {n.split(" &")[0].lower() if s!="loxone-domotica" else "Loxone"}</a></article>''' for s, n, d in SERVICES)
    html = head(r, "Elektricien Beringen, Heusden-Zolder en Kempen | SN PowerSolutions",
                f"Elektricien Stef Neuteleers, Loxone Silver Partner in Beringen en omgeving. Renovatie, nieuwbouw, keuring AREI, laadpalen en domotica. Duidelijke offerte vooraf. Bel {PHONE_TXT}.",
                "", [BUSINESS, faq_ld(HOME_FAQ)])
    html += header(r, True)
    html += f'''<main id="top">
  <div class="hero">
    <div class="wrap hero-grid">
      <div>
        <p class="kicker">Algemene elektriciteitswerken</p>
        <h1>Uw elektricien in <em>Beringen<span class="h-hz">, Heusden-Zolder</span></em> en omgeving</h1>
        <p class="lead">Renovatie, nieuwbouw, keuringen, laadpalen en Loxone domotica.</p>
        <div class="hero-actions">
          <a class="btn" href="#offerte">Vraag uw offerte aan</a>
          <a class="btn btn-wa" href="{WA}" rel="noopener">{I_WA}Stuur een WhatsApp</a>
        </div>
      </div>
      <div class="facts" aria-label="Waarom SN PowerSolutions">
        <div class="fact"><div class="num">1</div><div><strong>Eén aanspreekpunt</strong><span>Eén gezicht van start tot oplevering.</span></div></div>
        <div class="fact"><div class="num">6%</div><div><strong>Btw bij renovatie</strong><span>Voor woningen ouder dan 10 jaar.</span></div></div>
        <div class="fact"><div class="num">AREI</div><div><strong>Keuringsklaar</strong><span>Met eendraad- en situatieschema.</span></div></div>
        <a class="fact fact-link" href="zelfbouwers/"><div class="num">Zelf</div><div><strong>Zelf bouwen?</strong><span>Ik begeleid u tot de keuring.</span><em>Meer info</em></div></a>
      </div>
    </div>
  </div>

  <section id="diensten">
    <div class="wrap">
      <div class="sec-head"><h2>Elektriciteitswerken</h2><p>Alles rond de elektriciteit van uw woning.</p></div>
      <div class="services">{cards}</div>
    </div>
  </section>

  <section id="over-mij" class="about">
    <div class="wrap about-grid">
      <div class="about-photo">
        <picture><source srcset="stef-neuteleers.webp" type="image/webp"><img src="stef-neuteleers.jpg" alt="Stef Neuteleers, elektricien bij SN PowerSolutions in Beringen" width="640" height="800" loading="lazy"></picture>
      </div>
      <div class="about-text">
        <p class="kicker">Over mij</p>
        <h2>Stef Neuteleers, uw elektricien</h2>
        <p>Ik ben Stef Neuteleers, zaakvoerder van SN PowerSolutions. Al van kleins af ben ik met techniek bezig, en van die passie heb ik mijn vak gemaakt. Ik sta zelf op de werf en hou het graag eenvoudig: duidelijke afspraken, een nette afwerking en geen verrassingen achteraf.</p>
        <p>Ik denk graag mee over uw plannen, ook die voor later, zoals een laadpaal, thuisbatterij of domotica. En ik geef eerlijk advies, ook als dat betekent dat iets niet nodig is.</p>
        <div class="handtekening" role="img" aria-label="Handtekening Stef">{SIG_SVG}</div>
      </div>
    </div>
  </section>

  <section id="loxone" class="lox">
    <div class="wrap lox-grid">
      <div class="lox-intro">
        <a class="lox-badge" href="https://www.loxone.com/" rel="noopener" target="_blank" title="Naar de website van Loxone"><img src="loxone-silver-partner.svg" alt="Loxone Silver Partner" width="230" height="72"></a>
        <h2>Slim wonen met Loxone</h2>
        <p>Eén Miniserver regelt verlichting, zonwering, verwarming en energie. Als elektricien voorzie ik het meteen mee in de installatie.</p>
        <div class="hero-actions"><a class="btn" href="loxone-domotica/">Meer over Loxone</a></div>
      </div>
      <ul class="lox-list"><li>Verlichting</li><li>Zonwering</li><li>Verwarming &amp; koeling</li><li>Energiebeheer</li><li>Veiligheid &amp; toegang</li><li>Nieuwbouw of renovatie</li></ul>
    </div>
  </section>

  <section id="werkwijze">
    <div class="wrap">
      <div class="sec-head"><h2>Werkwijze</h2></div>
      <ol class="steps">
        <li><h3>Plaatsbezoek</h3><p>We bekijken samen de situatie.</p></li>
        <li><h3>Offerte</h3><p>Duidelijk en gedetailleerd.</p></li>
        <li><h3>Uitvoering</h3><p>Planning in overleg, nette werf.</p></li>
        <li><h3>Schema's &amp; keuring</h3><p>Alle schema's bij de oplevering.</p></li>
      </ol>
    </div>
  </section>

  <section id="vragen">
    <div class="wrap">
      <div class="sec-head"><h2>Veelgestelde vragen</h2></div>
      {faq_html(HOME_FAQ)}
    </div>
  </section>

  <section id="offerte" class="quote">
    <div class="wrap">
      <div class="sec-head"><h2>Offerte aanvragen</h2><p>Vertel kort wat u nodig hebt. U krijgt binnen twee werkdagen antwoord.</p></div>
      <div class="quote-grid">
        <form id="quote-form" novalidate>
          <div class="field"><label for="naam">Naam</label><input id="naam" name="naam" autocomplete="name" required></div>
          <div class="field"><label for="gemeente">Gemeente</label><input id="gemeente" name="gemeente" autocomplete="address-level2" required></div>
          <div class="field"><label for="email">E-mail</label><input id="email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="telefoon">Telefoon <span class="opt">(optioneel)</span></label><input id="telefoon" name="telefoon" type="tel" autocomplete="tel"></div>
          <div class="field full"><label for="type">Soort werk</label>
            <select id="type" name="type" required>
              <option value="">Kies een dienst</option><option>Renovatie</option><option>Nieuwbouw</option><option>Keuring of AREI in orde brengen</option><option>Laadpaal</option><option>Thuisbatterij</option><option>Domotica / Loxone</option><option>Begeleiding zelfbouw</option><option>Iets anders</option>
            </select></div>
          <div class="field full"><fieldset><legend>Is de woning ouder dan 10 jaar?</legend>
            <label class="radio" for="ouder-ja"><input type="radio" id="ouder-ja" name="ouder_dan_10_jaar" value="ja"> Ja</label>
            <label class="radio" for="ouder-nee"><input type="radio" id="ouder-nee" name="ouder_dan_10_jaar" value="nee"> Nee</label>
            <label class="radio" for="ouder-weet"><input type="radio" id="ouder-weet" name="ouder_dan_10_jaar" value="weet niet"> Weet ik niet</label>
          </fieldset></div>
          <div class="field full"><label for="omschrijving">Omschrijving</label><textarea id="omschrijving" name="omschrijving" placeholder="Bijvoorbeeld: badkamer renoveren, 6 stopcontacten en 3 lichtpunten, nieuwe kring voor de wasmachine." required></textarea></div>
          <div class="field full"><label for="fotos">Foto's of plannen <span class="opt">(optioneel)</span></label>
            <input id="fotos" type="file" accept="image/*,application/pdf" multiple>
            <small class="hint">Bijvoorbeeld van uw zekeringkast of het keuringsverslag. Tot 5 bestanden.</small></div>
          <input type="checkbox" name="botcheck" id="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">
          <p id="form-status" role="status" aria-live="polite"></p>
          <div class="form-foot">
            <small>Uw gegevens worden enkel gebruikt om uw aanvraag te beantwoorden. Zie de <a href="privacy/">privacyverklaring</a>.</small>
            <button class="btn" type="submit">Aanvraag versturen</button>
          </div>
        </form>

        <aside id="contact" class="contact-card" aria-label="Contactgegevens">
          <div class="wa-card">
            <h3>Foto's of plannen?</h3>
            <p>Stuur een foto van uw zekeringkast, het keuringsverslag of uw plannen via WhatsApp.</p>
            <a class="btn btn-wa" href="{WA}" rel="noopener">{I_WA}Stuur een WhatsApp</a>
          </div>
          <div><h3>Liever bellen?</h3><p><a href="tel:{PHONE_TEL}">{PHONE_TXT}</a></p></div>
          <div><h3>Adres</h3><p>{STREET}, {ZIP_CITY}<br>Bezoek op afspraak · <a href="{GBP}" rel="noopener" target="_blank">Route en Google-profiel</a></p></div>
          <div><h3>Mailen</h3><p><a href="mailto:{MAIL}">{MAIL}</a></p></div>
        </aside>
      </div>
    </div>
  </section>
</main>
'''
    html += footer(r, True)
    html += FORM_JS + "</body>\n</html>\n"
    write("index.html", html)


FORM_JS = r'''<script>
/* Offerteformulier: aanvraag en foto's gaan via de eigen Cloudflare Worker naar power@sninfrasolutions.be */
const FORM_ENDPOINT = "https://sn-formulier.stef-neuteleers.workers.dev/";
const form = document.getElementById("quote-form");
const statusEl = document.getElementById("form-status");
const submitBtn = form.querySelector('button[type="submit"]');
const picker = document.getElementById("fotos");
const startedAt = Date.now();
const MAX_FILES = 5, MAX_TOTAL = 14 * 1024 * 1024;
function showStatus(type, text){ statusEl.className = type; statusEl.textContent = text; }
function shrink(file){
  return new Promise((resolve) => {
    if (!file.type.startsWith("image/")) return resolve(file);
    const url = URL.createObjectURL(file);
    const img = new Image();
    img.onload = () => {
      const sc = Math.min(1, 1600 / Math.max(img.width, img.height));
      const c = document.createElement("canvas");
      c.width = Math.round(img.width * sc); c.height = Math.round(img.height * sc);
      c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
      c.toBlob((b) => {
        URL.revokeObjectURL(url);
        resolve(b ? new File([b], file.name.replace(/\.[^.]+$/, "") + ".jpg", {type: "image/jpeg"}) : file);
      }, "image/jpeg", 0.8);
    };
    img.onerror = () => { URL.revokeObjectURL(url); resolve(file); };
    img.src = url;
  });
}
form.addEventListener("submit", async (e) => {
  e.preventDefault();
  if (form.botcheck && form.botcheck.checked) return;
  const missing = [...form.querySelectorAll("[required]")].filter(el => !el.value.trim());
  if (missing.length){ showStatus("warn", "Vul nog even alle verplichte velden in: naam, gemeente, e-mail, soort werk en omschrijving."); missing[0].focus(); return; }
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email.value.trim())){ showStatus("warn", "Dat e-mailadres lijkt niet te kloppen. Kijkt u het even na?"); form.email.focus(); return; }
  const files = [...picker.files];
  if (files.length > MAX_FILES){ showStatus("warn", "Maximaal " + MAX_FILES + " bestanden. Stuur de rest gerust via WhatsApp."); return; }
  submitBtn.disabled = true; submitBtn.textContent = files.length ? "Foto's verkleinen..." : "Bezig met versturen...";
  try{
    const data = new FormData(form);
    data.delete("botcheck");
    data.append("t", String(startedAt));
    let total = 0;
    for (const f of files){ const s = await shrink(f); total += s.size; data.append("bijlage", s, s.name); }
    if (total > MAX_TOTAL){ showStatus("warn", "De bestanden zijn samen te groot. Stuur grote plannen gerust via WhatsApp of mail."); return; }
    submitBtn.textContent = "Bezig met versturen...";
    const res = await fetch(FORM_ENDPOINT, {method: "POST", body: data});
    const json = await res.json().catch(() => ({}));
    if (!res.ok || !json.ok) throw new Error();
    form.reset();
    showStatus("ok", "Bedankt, uw aanvraag is goed ontvangen. U hoort binnen twee werkdagen van mij.");
  }catch{
    showStatus("warn", "Versturen lukte niet. Probeer het later opnieuw, of bel of WhatsApp mij op 0456 98 28 15.");
  }finally{ submitBtn.disabled = false; submitBtn.textContent = "Aanvraag versturen"; }
});
</script>
'''




# ---------------------------------------------------------------- DIENSTPAGINA'S
def service_page(slug, name, title, desc, h1, lead, body, faqs, service_type):
    r = "../"
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": name, "item": BASE + slug + "/"}]}
    svc = {"@context": "https://schema.org", "@type": "Service", "serviceType": service_type, "name": name,
           "provider": {"@id": BASE + "#bedrijf"},
           "areaServed": TOWNS + ["Limburg", "Kempen"],
           "url": BASE + slug + "/"}
    biz = dict(BUSINESS)
    html = head(r, title, desc, slug + "/", [biz, svc, crumbs, faq_ld(faqs)])
    html += header(r, False)
    f = HERO_FOTO.get(slug)
    foto = (f'\n      <div class="hero-foto"><picture><source srcset="../assets/foto/{f[0]}.webp" type="image/webp">'
            f'<img src="../assets/foto/{f[0]}.jpg" alt="{f[1]}" width="800" height="{f[2]}"'
            + (f' style="object-position:{f[3]}"' if len(f) > 3 else '') + '></picture></div>') if f else ""
    others = "".join(f'<a href="../{s}/">{n}<span>{d}</span></a>' for s, n, d in SERVICES if s != slug)
    html += f'''<main id="top">
  <div class="page-hero{' met-foto' if foto else ''}">
    <div class="wrap">
      <div class="hero-tekst">
      <p class="crumb"><a href="../index.html">Home</a> / {name}</p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="hero-actions">
        <a class="btn" href="../index.html#offerte">Vraag uw offerte aan</a>
        <a class="btn btn-wa" href="{WA}" rel="noopener">{I_WA}Stuur een WhatsApp</a>
      </div>
      </div>{foto}
    </div>
  </div>
  <section>
    <div class="wrap content-grid">
      <div class="prose">
{body}
      </div>
      <aside class="side-card">
        <h2>Vraag het aan Stef</h2>
        <a class="btn btn-wa" href="{WA}" rel="noopener">{I_WA}WhatsApp</a>
        <a class="btn" href="tel:{PHONE_TEL}">{I_PHONE}{PHONE_TXT}</a>
        <a class="btn btn-ghost" href="../index.html#offerte">Offerteformulier</a>
      </aside>
    </div>
  </section>
  <section class="area">
    <div class="wrap">
      <div class="sec-head"><h2>Veelgestelde vragen</h2></div>
      {faq_html(faqs)}
    </div>
  </section>
  <section>
    <div class="wrap">
      <div class="sec-head"><h2>Andere diensten</h2></div>
      <div class="other">{others}</div>
    </div>
  </section>
</main>
'''
    html += footer(r, False) + "</body>\n</html>\n"
    write(f"{slug}/index.html", html)


def pages():
    service_page(
        "elektriciteitswerken", "Renovatie & nieuwbouw",
        "Elektriciteitswerken renovatie en nieuwbouw in Beringen | SN PowerSolutions",
        "Elektrische installatie bij renovatie of nieuwbouw in Beringen, Heusden-Zolder en omgeving. Nieuwe zekeringkast, extra kringen en een duidelijke offerte vooraf.",
        "Elektriciteitswerken bij <em>renovatie en nieuwbouw</em>",
        "Van een volledige installatie in een nieuwbouw tot het vernieuwen van een oude woning.",
        '''        <h2>Wat ik voor u doe</h2>
        <ul>
          <li>Volledige installatie bij nieuwbouw of renovatie</li>
          <li>Nieuwe zekeringkast, stopcontacten en lichtpunten</li>
          <li>Netwerkbekabeling voor wifi, tv en camera's</li>
        </ul>
        <h2>Duidelijke offerte</h2>
        <p>Na het plaatsbezoek krijgt u een gedetailleerde offerte, zodat u vooraf weet waar u aan toe bent.</p>
        <p>Renoveert u een privéwoning die ouder is dan 10 jaar, dan betaalt u in de meeste gevallen 6% btw in plaats van 21%.</p>
        <h2>Klaar voor de keuring</h2>
        <p>Elke installatie wordt aangelegd volgens het AREI. Bij oplevering krijgt u het eendraadschema en het situatieschema.</p>''',
        [("Moet bij een renovatie mijn hele installatie vernieuwd worden?",
          "Niet altijd. Ik bekijk ter plaatse wat nog in orde is en wat beter vervangen wordt. Soms volstaat een nieuwe zekeringkast en een paar extra kringen."),
         ("Wanneer is een nieuwe zekeringkast nodig?",
          "Bij oude smeltzekeringen, of als er geen plaats meer is voor extra kringen. Voor een laadpaal of warmtepomp volstaat vaak een uitbreiding van de bestaande kast. Ik kijk ter plaatse wat echt nodig is."),
         ("Wanneer neem ik best contact op?",
          "Zo vroeg mogelijk, liefst voor de afbraak of de ruwbouw start. Dan kan ik meedenken over de indeling en sluit mijn werk mooi aan bij dat van de andere aannemers.")],
        "Elektriciteitswerken")

    service_page(
        "keuring-arei", "Keuringen & AREI",
        "Elektrische installatie afgekeurd? Keuring in orde brengen in Beringen | SN PowerSolutions",
        "Installatie afgekeurd of woning verkopen? Ik werk de inbreuken uit het keuringsverslag weg en maak eendraadschema en situatieschema op. Beringen, Heusden-Zolder en omgeving.",
        "Installatie <em>afgekeurd</em>? Ik breng ze in orde",
        "Stuur mij uw keuringsverslag. Ik werk de opgesomde inbreuken weg en zorg dat uw installatie klaar is voor de herkeuring.",
        '''        <h2>Wanneer heeft u dit nodig?</h2>
        <ul>
          <li>Negatieve keuring bij verkoop of aankoop</li>
          <li>Schema's die ontbreken of niet meer kloppen</li>
          <li>U wil zeker zijn dat uw installatie veilig is</li>
        </ul>
        <h2>Wat ik doe</h2>
        <ul>
          <li>Inbreuken uit het keuringsverslag wegwerken</li>
          <li>Aarding meten en verbeteren met extra aardpennen</li>
          <li>Eendraadschema en situatieschema opmaken</li>
        </ul>
        <h2>Zo werkt het</h2>
        <p>Stuur eerst het keuringsverslag door, dan weet ik waar het om gaat. Voor ik een offerte maak, kom ik altijd ter plaatse kijken. Na de werken is de installatie klaar voor de herkeuring.</p>''',
        [("Hoeveel tijd heb ik na een negatieve keuring bij verkoop?",
          "Bij de verkoop van een woning moet de koper de inbreuken laten herstellen en de installatie opnieuw laten keuren binnen 18 maanden na de aankoop."),
         ("Kan ik het keuringsverslag gewoon doorsturen?",
          "Ja, een foto of pdf via WhatsApp of mail volstaat. Daarna plannen we een plaatsbezoek."),
         ("Wie doet de herkeuring?",
          "Een erkend keuringsorganisme naar keuze. Ik zorg dat de installatie en de schema's klaar zijn. Als u wil, regel ik de keuring ook voor u.")],
        "Elektrische installatie conform maken na keuring")

    service_page(
        "laadpaal-thuisbatterij", "Laadpalen & thuisbatterijen",
        "Laadpaal en thuisbatterij plaatsen in Beringen | SN PowerSolutions",
        "Laadpaal of thuisbatterij laten plaatsen in Beringen, Heusden-Zolder en omgeving. Correct aangesloten, AREI-conform en slim op elkaar afgestemd.",
        "Laadpaal en <em>thuisbatterij</em> plaatsen",
        "Uw woning klaarmaken voor elektrisch rijden en eigen stroom. Correct aangesloten, AREI-conform en slim op elkaar afgestemd.",
        '''        <h2>Laadpaal</h2>
        <ul>
          <li>Plaatsing of verplaatsing van laadpalen</li>
          <li>Slim laden, bijvoorbeeld op overschot van uw zonnepanelen</li>
        </ul>
        <h2>Thuisbatterij</h2>
        <ul>
          <li>Plaatsing van een thuisbatterij</li>
          <li>Energiebeheer, zodat u zoveel mogelijk eigen stroom verbruikt</li>
        </ul>
        <h2>Alles op elkaar afgestemd</h2>
        <p>Laadpaal, zonnepanelen, batterij en warmtepomp werken het best samen. Met Loxone kan dat volledig automatisch: de auto laadt wanneer de zon schijnt, zonder dat u er naar moet omkijken.</p>''',
        [("Is mijn aansluiting zwaar genoeg voor een laadpaal?",
          "Dat hangt af van uw aansluitvermogen en wat er nog meer draait in huis. Ik kijk het na en stel indien nodig dynamische lastverdeling voor."),
         ("Kan mijn laadpaal laden op zonne-energie?",
          "Ja, met een laadpaal die dat ondersteunt of via energiebeheer zoals Loxone."),
         ("Moet een nieuwe kring gekeurd worden?",
          "Een uitbreiding van de installatie moet gekeurd worden. Ik werk de schema's bij zodat dat vlot verloopt.")],
        "Installatie laadpaal en thuisbatterij")

    service_page(
        "loxone-domotica", "Loxone domotica",
        "Loxone installateur in Limburg, Silver Partner | SN PowerSolutions",
        "Loxone Silver Partner in Beringen. Ontwerp, installatie en programmatie van uw slimme woning: verlichting, zonwering, verwarming en energiebeheer. Nieuwbouw en renovatie.",
        "Loxone installateur in Limburg, <em>Silver Partner</em>",
        "Ontwerp, installatie en programmatie van uw slimme woning, door de elektricien die ook de rest van uw installatie legt.",
        '''        <p><a class="lox-badge" href="https://www.loxone.com/" rel="noopener" target="_blank" title="Naar de website van Loxone"><img src="../loxone-silver-partner.svg" alt="Loxone Silver Partner" width="230" height="72"></a></p>
        <h2>Wat Loxone voor u regelt</h2>
        <ul>
          <li>Verlichting die aangaat als u binnenkomt, met sferen per ruimte</li>
          <li>Screens en rolluiken die reageren op zon en wind</li>
          <li>Verwarming per kamer, afgestemd op uw warmtepomp</li>
          <li>Laadpaal en thuisbatterij die laden op uw eigen stroom</li>
          <li>Alarm, deurbel en toegang in één app</li>
        </ul>
        <h2>Een woning die zelf leert en energie bespaart</h2>
        <ul>
          <li>De verwarming leert hoe lang elke kamer nodig heeft om op temperatuur te komen</li>
          <li>Licht en verwarming gaan uit of omlaag als er niemand is</li>
          <li>Laadpaal en thuisbatterij gebruiken eerst uw eigen stroom</li>
        </ul>
        <h2>Loxone Silver Partner</h2>
        <ul>
          <li>Opgeleid en erkend door Loxone</li>
          <li>Rechtstreekse ondersteuning van Loxone</li>
        </ul>''',
        [("Kan Loxone ook in een bestaande woning?",
          "Ja, Loxone kan zowel in nieuwbouw als bij renovatie. In een bestaande woning kan veel draadloos, met weinig of geen breekwerk."),
         ("Moet ik alles in één keer kiezen?",
          "Nee. U kan starten met bijvoorbeeld verlichting en zonwering, en later uitbreiden.")],
        "Loxone domotica installatie")

    service_page(
        "zelfbouwers", "Begeleiding zelfbouwers",
        "Elektriciteit zelf aanleggen? Begeleiding tot de keuring in Beringen | SN PowerSolutions",
        "Uw elektriciteit zelf aanleggen met begeleiding van een erkend elektricien. Advies, materiaal, tussentijdse controle, zekeringkast, schema's en eindcontrole voor de keuring. Beringen en omgeving.",
        "Zelf uw elektriciteit leggen, <em>met een vakman erbij</em>",
        "U doet het werk, ik zorg dat het klopt. Zit u ergens vast? Voor klanten ben ik ook na de kantooruren bereikbaar.",
        '''        <h2>Wat ik voor u doe</h2>
        <ul>
          <li>Advies vooraf en levering van het juiste materiaal</li>
          <li>Tussentijdse controle en aansluiten van de zekeringkast</li>
          <li>Schema's en eindcontrole voor de keuring</li>
          <li>Bereikbaar voor vragen, ook na de kantooruren</li>
        </ul>
        <h2>Zo werkt het</h2>
        <p>Eerst overlopen we samen uw plannen en krijgt u het materiaal. Daarna kan u zelf aan de slag. Liggen de leidingen, dan kom ik nakijken voor er gepleisterd wordt. Op het einde sluit ik de zekeringkast aan en maak ik de schema's op.</p>''',
        [("Mag ik mijn elektriciteit zelf aanleggen?",
          "Ja. Een particulier mag zijn eigen installatie aanleggen, zolang ze voldoet aan het AREI en goedgekeurd is door een erkend keuringsorganisme voor ze in gebruik genomen wordt."),
         ("Levert u ook het materiaal?",
          "Ja. Zo weet ik precies wat er gebruikt wordt en kan ik de kwaliteit bewaken."),
         ("Wanneer komt u best controleren?",
          "Als de buizen, dozen en kabels liggen, maar voor er gepleisterd of de dekvloer geplaatst wordt. Dan kan er nog makkelijk iets aangepast worden.")],
        "Begeleiding zelfbouw elektrische installatie")


def privacy():
    r = "../"
    html = head(r, "Privacyverklaring | SN PowerSolutions", "Hoe SN PowerSolutions omgaat met uw persoonsgegevens.", "privacy/")
    html += header(r, False)
    html += f'''<main id="top">
  <div class="page-hero"><div class="wrap"><p class="crumb"><a href="../index.html">Home</a> / Privacyverklaring</p><h1>Privacyverklaring</h1></div></div>
  <section><div class="wrap"><div class="prose">
    <h2>Wie ben ik</h2>
    <p>SN PowerSolutions is een handelsnaam van SN InfraSolutions, {STREET}, {ZIP_CITY}, ondernemingsnummer {BTW}, zaakvoerder Stef Neuteleers. Voor vragen over uw gegevens: <a href="mailto:{MAIL}">{MAIL}</a> of {PHONE_TXT}.</p>
    <h2>Welke gegevens</h2>
    <p>Als u het offerteformulier invult, ontvang ik uw naam, gemeente, e-mailadres, telefoonnummer (als u dat opgeeft), de omschrijving van uw vraag en de foto's of plannen die u meestuurt. Stuurt u een WhatsApp of mail, dan ontvang ik de gegevens die u daarin zelf deelt.</p>
    <h2>Waarvoor</h2>
    <p>Ik gebruik deze gegevens enkel om uw aanvraag te beantwoorden, een offerte op te maken en de werken uit te voeren. Ik verkoop of deel uw gegevens niet voor reclame.</p>
    <h2>Waarom dat mag</h2>
    <p>Ik verwerk uw gegevens omdat u zelf een offerte of informatie vraagt, en om de afgesproken werken uit te voeren. Voor de boekhouding bewaar ik gegevens omdat de wet dat verplicht.</p>
    <h2>Verwerkers</h2>
    <p>Het formulier en eventuele foto's worden via Cloudflare en Resend naar mijn mailbox gestuurd. Zij bewaren de inhoud niet langer dan nodig om de mail te bezorgen. De website wordt gehost via GitHub Pages. Anonieme bezoekersstatistieken verlopen via Umami. Berichten via WhatsApp verlopen via WhatsApp (Meta). Deze diensten kunnen gegevens buiten de Europese Unie verwerken, met de waarborgen die de Europese privacywet daarvoor vraagt.</p>
    <h2>Hoe lang</h2>
    <p>Aanvragen die niet tot een opdracht leiden, verwijder ik binnen 12 maanden. Gegevens van klanten bewaar ik zolang de wet dat vraagt, bijvoorbeeld voor de boekhouding.</p>
    <h2>Cookies</h2>
    <p>Deze website gebruikt geen cookies. Voor anonieme bezoekersstatistieken, zoals welke pagina's bekeken worden, gebruik ik Umami. Dat werkt zonder cookies en bewaart geen gegevens waarmee u herkend kan worden. Lettertypes worden vanop deze website zelf geladen.</p>
    <h2>Uw rechten</h2>
    <p>U kan altijd vragen welke gegevens ik van u heb, ze laten verbeteren of verwijderen, bezwaar maken tegen het gebruik ervan of ze in een bruikbaar formaat opvragen. Stuur daarvoor een mail naar <a href="mailto:{MAIL}">{MAIL}</a>. Bent u niet tevreden, dan kan u een klacht indienen bij de Gegevensbeschermingsautoriteit (gegevensbeschermingsautoriteit.be).</p>
  </div></div></section>
</main>
'''
    html += footer(r, False) + "</body>\n</html>\n"
    write("privacy/index.html", html)


def notfound():
    r = "/"
    html = head(r, "Pagina niet gevonden | SN PowerSolutions", "Deze pagina bestaat niet.", "404.html", robots="noindex")
    html += header(r, False)
    html += '''<main id="top">
  <div class="page-hero"><div class="wrap">
    <h1>Deze pagina <em>bestaat niet</em></h1>
    <p class="lead">Misschien is de link veranderd of zit er een tikfout in het adres.</p>
    <div class="hero-actions"><a class="btn" href="/">Naar de startpagina</a><a class="btn btn-ghost" href="/#offerte">Offerte aanvragen</a></div>
  </div></div>
</main>
'''
    html += footer(r, False) + "</body>\n</html>\n"
    write("404.html", html)

def thanks():
    r = "/"
    html = head(r, "Bedankt voor uw aanvraag | SN PowerSolutions", "Uw aanvraag is goed ontvangen.", "bedankt/", robots="noindex")
    html += header(r, False)
    html += '''<main id="top">
  <div class="page-hero"><div class="wrap">
    <h1>Bedankt, uw aanvraag is <em>goed ontvangen</em></h1>
    <p class="lead">U hoort binnen twee werkdagen van mij. Dringend? Bel of stuur gerust een WhatsApp.</p>
    <div class="hero-actions"><a class="btn" href="/">Terug naar de startpagina</a><a class="btn btn-wa" href="''' + WA + '''" rel="noopener">''' + I_WA + '''Stuur een WhatsApp</a></div>
  </div></div>
</main>
'''
    html += footer(r, False) + "</body>\n</html>\n"
    write("bedankt/index.html", html)

def sitemap():
    urls = [""] + [s + "/" for s, _, _ in SERVICES] + ["privacy/"]
    body = "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>2026-12-05</lastmod></url>\n" for u in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n')


def redirect(old, new):
    write(f"{old}/index.html", f'''<!DOCTYPE html>
<html lang="nl-BE"><head><meta charset="utf-8"><title>Doorverwijzing</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{BASE}{new}/">
<meta http-equiv="refresh" content="0; url=../{new}/">
</head><body><p><a href="../{new}/">Ga naar de nieuwe pagina</a></p></body></html>
''')

home(); pages(); privacy(); notfound(); sitemap(); redirect("laadpaal-zonnepanelen", "laadpaal-thuisbatterij")
print("ok")
