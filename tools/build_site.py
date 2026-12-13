#!/usr/bin/env python3
"""Generează README-urile (27 limbi) și pagina de prezentare docs/index.html din tools/site_strings.py.
Uz: python3 tools/build_site.py   (idempotent; fișierele generate se comit)"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from site_strings import KEYS, LANGS, T  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPO = "https://github.com/chiuta/ynh-fabrica"
PAGES = "https://chiuta.ro/ynh-fabrica/"   # chiuta.github.io are domeniul propriu chiuta.ro
SUPPORT = "https://buymeacoffee.com/echo.of.the.strings"
COPYRIGHT = "Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)"
INSTALL_CMD = "sudo yunohost app install https://github.com/ORG/ID_ynh"
UNREVIEWED = [c for c in LANGS if c not in ("ro", "en")]


def readme_path(code):
    return ROOT / ("README.md" if code == "ro" else f"docs/lang/README.{code}.md")


def link_to(frm, to):
    """Cale relativă de la README-ul limbii `frm` la cel al limbii `to`."""
    at_root = readme_path(frm).parent == ROOT
    if to == "ro":
        return "README.md" if at_root else "../../README.md"
    return f"docs/lang/README.{to}.md" if at_root else f"README.{to}.md"


def bar(code):
    parts = []
    for c, (name, _) in LANGS.items():
        parts.append(f"**{name}**" if c == code else f"[{name}]({link_to(code, c)})")
    return " · ".join(parts)


def tehnic_link(code):
    return "docs/TEHNIC.md" if readme_path(code).parent == ROOT else "../TEHNIC.md"


def render_readme(code):
    t = T[code]
    out = ["# ynh-fabrica", "", bar(code), "", f"> {t['tag']}", "", t["what"], "",
           f"**{t['status']}**", "", f"> ⚠️ {t['warn']}", "",
           f"## {t['how']}", "",
           f"1. {t['s1']}", f"2. {t['s2']}", f"3. {t['s3']}", f"4. {t['s4']}", "",
           f"## {t['install']}", "", "```", INSTALL_CMD, "```", "",
           f"- [{t['catalog']}]({PAGES}catalog/)",
           f"- [{t['docs']}]({tehnic_link(code)})", ""]
    out += [t["license"], "", f"[{t['support']}]({SUPPORT})", ""]
    if code in UNREVIEWED:
        out += [f"_{t['mt']}_", ""]
    out += [COPYRIGHT, ""]
    return "\n".join(out)


def render_page():
    return add_script_hashes(_render_page())


def _render_page():
    data = {c: {k: T[c][k] for k in KEYS} | {"name": LANGS[c][0], "dir": LANGS[c][1]} for c in LANGS}
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    unrev = json.dumps(UNREVIEWED)
    en = T["en"]
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>ynh-fabrica — automated YunoHost packaging from the wishlist</title>
<meta name="description" content="ynh-fabrica is an automated factory that packages the free-software apps from the YunoHost wishlist and tests them with package_check.">
<link rel="canonical" href="https://ynh-fabrica.chiuta.ro/">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta property="og:type" content="website"><meta property="og:site_name" content="ynh-fabrica"><meta property="og:title" content="ynh-fabrica — automated YunoHost packaging from the wishlist">
<meta property="og:description" content="ynh-fabrica is an automated factory that packages the free-software apps from the YunoHost wishlist and tests them with package_check."><meta property="og:url" content="https://ynh-fabrica.chiuta.ro/"><meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{{"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "ynh-fabrica", "description": "ynh-fabrica is an automated factory that packages the free-software apps from the YunoHost wishlist and tests them with package_check.", "url": "https://ynh-fabrica.chiuta.ro/", "applicationCategory": "DeveloperApplication", "operatingSystem": "Linux", "inLanguage": "en", "isAccessibleForFree": true, "offers": {{"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}, "license": "https://github.com/chiuta/ynh-fabrica/blob/main/LICENSE", "author": {{"@type": "Person", "name": "Alexandru-Ionuț Chiuță", "alternateName": "Alexio", "url": "https://chiuta.ro/"}}}}</script>
<style>
:root{{color-scheme:light dark;--bg:#fafafa;--fg:#1b1b1f;--mut:#5b5b66;--acc:#1f5fbf;--card:#fff;--bd:#d9d9e0;--warn:#fff4d6;--warnbd:#e0b000}}
@media(prefers-color-scheme:dark){{:root{{--bg:#16161a;--fg:#ececf1;--mut:#a8a8b3;--acc:#7fb0ff;--card:#202026;--bd:#3a3a44;--warn:#3a3217;--warnbd:#c9a227}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
main{{max-width:46rem;margin:0 auto;padding:1.5rem 1rem 4rem}}
h1{{font-size:2.2rem;margin:.4em 0 .1em}}
h2{{font-size:1.25rem;margin:1.8em 0 .5em}}
.tag{{font-size:1.15rem;color:var(--mut);margin:0 0 1.2rem}}
nav{{display:flex;flex-wrap:wrap;gap:.35rem;margin:1rem 0 1.5rem}}
nav button{{font:inherit;font-size:.85rem;padding:.25rem .6rem;border:1px solid var(--bd);border-radius:999px;background:var(--card);color:var(--fg);cursor:pointer}}
nav button[aria-pressed=true]{{background:var(--acc);color:#fff;border-color:var(--acc)}}
nav button:focus-visible,a:focus-visible{{outline:3px solid var(--acc);outline-offset:2px}}
.warn{{background:var(--warn);border-left:5px solid var(--warnbd);padding:.7rem 1rem;border-radius:6px}}
pre{{background:var(--card);border:1px solid var(--bd);border-radius:6px;padding:.8rem 1rem;overflow:auto;font-size:.95rem}}
ol{{padding-left:1.4rem}} li{{margin:.4rem 0}}
a{{color:var(--acc)}}
.links a{{display:inline-block;margin:.2rem 1rem .2rem 0}}
footer{{margin-top:2.5rem;color:var(--mut);font-size:.9rem}}
#mt{{font-style:italic;color:var(--mut)}}
</style>
</head>
<body>
<main>
<h1>ynh-fabrica</h1>
<p class="tag" id="tag">{en['tag']}</p>
<nav id="langs" aria-label="Languages"></nav>
<noscript><p>{en['what']}</p><p>{en['warn']}</p><p><a href="{REPO}">GitHub</a></p></noscript>
<p id="what">{en['what']}</p>
<p><strong id="status">{en['status']}</strong></p>
<p class="warn" id="warn">{en['warn']}</p>
<h2 id="how">{en['how']}</h2>
<ol><li id="s1">{en['s1']}</li><li id="s2">{en['s2']}</li><li id="s3">{en['s3']}</li><li id="s4">{en['s4']}</li></ol>
<h2 id="install">{en['install']}</h2>
<pre>{INSTALL_CMD}</pre>
<p class="links"><a id="catalog" href="catalog/">{en['catalog']}</a><a id="docs" href="{REPO}/blob/main/docs/TEHNIC.md">{en['docs']}</a><a href="{REPO}">GitHub</a><a id="support" href="{SUPPORT}">{en['support']}</a></p>
<p id="license">{en['license']}</p>
<p id="mt" hidden>{en['mt']}</p>
<footer>{COPYRIGHT}</footer>
</main>
<script>
(function(){{
var D={blob},UNREV={unrev},IDS=["tag","what","status","warn","how","s1","s2","s3","s4","install","catalog","docs","license","support","mt"];
var nav=document.getElementById("langs");
function set(c){{
  var t=D[c]; if(!t) c="en", t=D.en;
  IDS.forEach(function(k){{document.getElementById(k).textContent=t[k]}});
  document.documentElement.lang=c; document.documentElement.dir=t.dir;
  document.getElementById("mt").hidden=UNREV.indexOf(c)<0;
  nav.setAttribute("aria-label",t.langs);
  Array.prototype.forEach.call(nav.children,function(b){{b.setAttribute("aria-pressed",String(b.dataset.c===c))}});
  try{{history.replaceState(null,"","#"+c)}}catch(e){{}}
}}
Object.keys(D).forEach(function(c){{
  var b=document.createElement("button"); b.type="button"; b.dataset.c=c; b.textContent=D[c].name; b.lang=c; b.dir=D[c].dir;
  b.addEventListener("click",function(){{set(c)}}); nav.appendChild(b);
}});
var h=(location.hash||"").slice(1), nl=(navigator.language||"en").toLowerCase().split("-")[0];
set(D[h]?h:(D[nl]?nl:"en"));
}})();
</script>
</body>
</html>
"""


def add_script_hashes(page):
    """script-src pe hash-uri SHA-256 în loc de 'unsafe-inline' (scripturile type=ld+json sunt date, nu cod)."""
    import base64
    import hashlib
    import re
    hs = [
        "'sha256-" + base64.b64encode(hashlib.sha256(m.encode("utf-8")).digest()).decode() + "'"
        for m in re.findall(r"<script>(.*?)</script>", page, re.S)
    ]
    return page.replace("script-src 'unsafe-inline'", "script-src " + " ".join(hs), 1)


def main():
    for code in LANGS:
        p = readme_path(code)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(render_readme(code), encoding="utf-8")
    (ROOT / "docs" / "index.html").write_text(render_page(), encoding="utf-8")
    print(f"generate: {len(LANGS)} README-uri + docs/index.html")


if __name__ == "__main__":
    main()
