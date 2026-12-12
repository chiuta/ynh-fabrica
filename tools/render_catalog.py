#!/usr/bin/env python3
"""Generează catalogul public: docs/catalog/apps.json + docs/catalog/index.html (fără dependențe externe).

Activează GitHub Pages pe ramura main, folderul /docs.
"""
import html
import json
import os

from common import ROOT, load_queue

ORG = os.environ.get("FABRICA_ORG", "ORG")


def main():
    q = load_queue()
    apps = []
    for k, v in sorted(q.items()):
        if v["status"] != "passed":
            continue
        repo = v.get("repo_url") or f"https://github.com/{ORG}/{k}_ynh"
        apps.append({
            "id": k, "name": v["name"], "description": v.get("description", ""),
            "license": v.get("license") or "", "level": v.get("level"),
            "version": v.get("pkg_version", ""), "outdated": bool(v.get("outdated")),
            "repo": repo, "install": f"yunohost app install {repo}",
        })
    d = ROOT / "docs" / "catalog"   # docs/index.html este pagina de prezentare
    d.mkdir(parents=True, exist_ok=True)
    (d / "apps.json").write_text(json.dumps(apps, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    rows = "\n".join(
        '<article data-q="{q}"><h2>{n}</h2><p>{d}</p>'
        '<p class="m">Licență upstream: {l} · nivel {lv} · versiune {ver}{o}</p>'
        '<pre>{i}</pre><p><a href="{r}">Depozit</a></p></article>'.format(
            q=html.escape((a["name"] + " " + a["description"]).lower(), quote=True),
            n=html.escape(a["name"]), d=html.escape(a["description"]),
            l=html.escape(a["license"] or "?"), lv=a["level"] if a["level"] is not None else "?",
            ver=html.escape(a["version"] or "?"),
            o=" · <strong>există versiune upstream mai nouă</strong>" if a["outdated"] else "",
            i=html.escape(a["install"]), r=html.escape(a["repo"], quote=True))
        for a in apps
    ) or "<p>Încă nu sunt pachete publicate.</p>"

    page = f"""<!doctype html>
<html lang="ro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pachete YunoHost neoficiale</title>
<style>
body{{font:16px/1.5 system-ui,sans-serif;max-width:52rem;margin:1rem auto;padding:0 1rem}}
article{{border:1px solid #8884;border-radius:8px;padding:.5rem 1rem;margin:1rem 0}}
h2{{margin:.2rem 0}} .m{{color:#666;font-size:.9rem}} pre{{overflow:auto;background:#8881;padding:.5rem}}
input{{width:100%;padding:.6rem;font-size:1rem}}
</style></head><body>
<h1>Pachete YunoHost neoficiale</h1>
<p>Generate automat din <a href="https://apps.yunohost.org/wishlist">wishlist</a> și publicate doar după ce trec
package_linter și package_check. Nu sunt susținute de proiectul YunoHost; folosește-le pe propria răspundere.</p>
<input id="q" type="search" placeholder="Caută o aplicație…" aria-label="Caută">
<div id="list">
{rows}
</div>
<script>
document.getElementById('q').addEventListener('input',function(e){{
  var t=e.target.value.toLowerCase();
  document.querySelectorAll('article').forEach(function(a){{
    a.style.display=a.dataset.q.indexOf(t)>-1?'':'none';
  }});
}});
</script>
</body></html>
"""
    (d / "index.html").write_text(page, encoding="utf-8")
    print(f"catalog: {len(apps)} pachete")


if __name__ == "__main__":
    main()
