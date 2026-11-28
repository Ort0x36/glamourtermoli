"""Genera ../og-image.jpg (1200x630), l'anteprima del link su WhatsApp. Uso: python3 assets-src/make_og.py"""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE)); from simbolo import simbolo, schegge  # noqa
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Abril+Fatface&family=Sora:wght@400;500;600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:radial-gradient(700px 500px at 80% 40%,#262d39,#101318 70%);font-family:Sora,sans-serif;color:#fff;position:relative}}
.foto{{position:absolute;right:60px;top:50%;width:470px;height:470px;margin-top:-235px}}
.foto .o{{position:absolute;inset:11.5%;clip-path:polygon(50% 0,85.4% 14.6%,100% 50%,85.4% 85.4%,50% 100%,14.6% 85.4%,0 50%,14.6% 14.6%);background:url({IMG}/serata-terrazza.jpg) 50% 35%/cover}}
.foto svg{{position:absolute;inset:0;width:100%;height:100%}}
.sx{{position:absolute;left:70px;top:70px;width:600px}}
.logo{{display:flex;align-items:center;gap:18px}}
.logo svg{{width:96px;height:96px}}
.logo b{{display:block;font:500 46px/1 Sora;letter-spacing:.2em;color:#e5d2a3}}
.logo small{{display:block;font:400 18px/1 Sora;letter-spacing:.12em;margin-top:10px}}
h1{{font:400 70px/1.02 'Abril Fatface';margin:44px 0 22px}} h1 em{{font-style:normal;color:#c9ae7c}}
p{{font-size:24px;color:#d4d0c8;line-height:1.4}}
.sel{{display:flex;gap:12px;margin-top:30px}}
.sel span{{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:999px;padding:10px 18px;font:500 20px/1 Sora}}
.sel span:first-child{{background:#c9ae7c;color:#17140e;border:0}}
</style></head><body>
<div class="foto"><div class="o"></div><svg viewBox="7 15 78 78"><g style="fill:#fff">{schegge()}</g></svg></div>
<div class="sx"><div class="logo">{simbolo(uid='og')}<span><b>GLÀMOUR</b><small>cocktails, food &amp; more</small></span></div>
<h1>Cocktail &amp; Bistrot<br><em>a Termoli</em></h1>
<p>Caffè, pranzo al volo, aperitivo e serate.<br>Prenota il tavolo su WhatsApp.</p>
<div class="sel"><span>4,7 su Google</span><span>Via Abruzzi 7</span></div></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
