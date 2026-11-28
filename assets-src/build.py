"""Genera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml da index.src.html.
Uso: python3 assets-src/build.py   (dentro di glamour-termoli/site)
Il _ferramentas/publicar.py sostituisce SITE con il dominio reale di Vercel."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
sys.path.insert(0, str(HERE))
from simbolo import simbolo, schegge, FOGLIA  # noqa: E402
SITE = "https://glamourtermoli.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex finché è un'anteprima

# Logo ridisegnato in vettoriale dal reel "Svelato il nostro logo" (simbolo.py). Mai ritagliare l'immagine di Instagram.
MARCA = simbolo('aria-hidden="true" class="marca"', uid="m")
I = {
 "MARCA": MARCA,
 "MARCA2": simbolo('aria-hidden="true" class="marca"', uid="m2"),
 "MARCA3": simbolo('aria-hidden="true" class="marca"', uid="m3"),
 "ANELLO": f'<svg viewBox="7 15 78 78" aria-hidden="true" class="anello"><g style="fill:#fff">{schegge()}</g></svg>',
 "FOGLIA": f'<svg viewBox="40 10 50 50" aria-hidden="true" class="foglia"><defs><linearGradient id="fO" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#a88a5a"/><stop offset=".6" stop-color="#c9ae7c"/><stop offset="1" stop-color="#e8d6a8"/></linearGradient></defs><g style="fill:url(#fO)">{FOGLIA}</g></svg>',
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
 "FRECCIA_S": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>',
 "FRECCIA_D": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcatore senza valore: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
fav = simbolo('xmlns="http://www.w3.org/2000/svg"', uid="f").replace('<svg viewBox="0 0 100 100" ', '<svg viewBox="-4 -4 108 108" ', 1)
fav = fav.replace("<defs>", '<rect x="-4" y="-4" width="108" height="108" rx="22" fill="#14171d"/><defs>', 1)
(SITE_DIR / "favicon.svg").write_text(fav, encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(simbolo('xmlns="http://www.w3.org/2000/svg"', bianco="#14171d", uid="l"), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
