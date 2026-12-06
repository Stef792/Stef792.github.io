# Bron van snpowersolutions.be

- `build.py` maakt alle pagina's. Teksten aanpassen gebeurt hier, daarna `python3 _bron/build.py` uitvoeren en committen.
- `assets/site.css` (in de hoofdmap) is de opmaak.
- `handtekening.svg` is de handtekening bij "Over mij".
- `cloudflare-worker-sn-formulier.js` is een kopie van de code in Cloudflare (worker `sn-formulier`). Het formulier stuurt aanvragen met foto's via Resend naar power@sninfrasolutions.be.
- `.github/workflows/maandtest.yml` stuurt op de 1ste van elke maand een testaanvraag.

Diensten: GitHub Pages (site), Hostyou (domein en DNS), Cloudflare (formulier), Resend (mail), Umami (bezoekers), Google Search Console en Bedrijfsprofiel.

## Cloudflare Pages
- Build command: `python3 _bron/cloudflare_build.py`, output directory: `dist`.
- Het script zet enkel de publieke site in dist/, zonder `_bron/`, `.github/` en `CNAME`.
- Beveiligingsheaders en cache staan in `_headers` (hoofdmap).
- Als Worker (nieuwe Cloudflare-flow "Create application, From Git repository"): build command `python3 _bron/cloudflare_build.py`, deploy command `npx wrangler deploy`. `wrangler.jsonc` wijst naar dist/.
