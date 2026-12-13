"""Acces uniform la forje de cod: GitHub, GitLab (orice instanță) și Gitea/Forgejo (Codeberg etc.).

Doar API-uri publice, fără autentificare, cu excepția tokenului GitHub, care este trimis
EXCLUSIV către api.github.com (niciodată către alte gazde).
Gazdele necunoscute sunt detectate o singură dată prin probă (/api/v4/version, /api/v1/version).
Extindere manuală: FORGE_GITLAB_HOSTS / FORGE_GITEA_HOSTS (liste separate prin virgulă).
"""
import collections
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

Repo = collections.namedtuple("Repo", "kind host path")

GITLAB_HOSTS = {"gitlab.com", "framagit.org", "0xacab.org", "salsa.debian.org", "git.laquadrature.net"}
GITEA_HOSTS = {"codeberg.org", "forgejo.ellis.link", "git.lolcat.ca"}
GITLAB_HOSTS |= {h for h in os.environ.get("FORGE_GITLAB_HOSTS", "").split(",") if h}
GITEA_HOSTS |= {h for h in os.environ.get("FORGE_GITEA_HOSTS", "").split(",") if h}

_probe_cache = {}

# cheia de licență GitLab -> SPDX
GITLAB_LICENSES = {
    "agpl-3.0": "AGPL-3.0", "gpl-3.0": "GPL-3.0", "gpl-2.0": "GPL-2.0",
    "lgpl-3.0": "LGPL-3.0", "lgpl-2.1": "LGPL-2.1", "mit": "MIT", "apache-2.0": "Apache-2.0",
    "bsd-3-clause": "BSD-3-Clause", "bsd-2-clause": "BSD-2-Clause", "mpl-2.0": "MPL-2.0",
    "isc": "ISC", "unlicense": "Unlicense", "cc0-1.0": "CC0-1.0", "epl-2.0": "EPL-2.0",
    "eupl-1.2": "EUPL-1.2", "zlib": "Zlib", "artistic-2.0": "Artistic-2.0",
}


def _headers(url):
    h = {"User-Agent": "ynh-fabrica"}
    if urllib.parse.urlparse(url).netloc == "api.github.com":
        h["Accept"] = "application/vnd.github+json"
        tok = os.environ.get("GITHUB_TOKEN")
        if tok:
            h["Authorization"] = f"Bearer {tok}"
    return h


class _NoAuthLeak(urllib.request.HTTPRedirectHandler):
    """urllib copiază antetele la redirecționare: tokenul nu trebuie să ajungă la altă gazdă decât api.github.com."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None and urllib.parse.urlparse(newurl).netloc != "api.github.com":
            for k in [k for k in new.headers if k.lower() == "authorization"]:
                del new.headers[k]
            for k in [k for k in new.unredirected_hdrs if k.lower() == "authorization"]:
                del new.unredirected_hdrs[k]
        return new


_opener = urllib.request.build_opener(_NoAuthLeak)


def http_get(url, timeout=60):
    """GET politicos: pauză între apeluri (FORGE_DELAY, implicit 0.3 s) și reîncercări la 429/5xx."""
    time.sleep(float(os.environ.get("FORGE_DELAY", "0.3")))
    req = urllib.request.Request(url, headers=_headers(url))
    for attempt in range(4):
        try:
            with _opener.open(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503) and attempt < 3:
                wait = e.headers.get("Retry-After", "")
                time.sleep(min(int(wait) if wait.isdigit() else 5 * (attempt + 1) ** 2, 60))
                continue
            raise


def get_json(url):
    return json.loads(http_get(url))


def _probe(host):
    if host in _probe_cache:
        return _probe_cache[host]
    kind = None
    for k, url, ok in (("gitlab", f"https://{host}/api/v4/version", (200, 401)),
                       ("gitea", f"https://{host}/api/v1/version", (200,))):
        try:
            code = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "ynh-fabrica"}), timeout=20).status
        except urllib.error.HTTPError as e:
            code = e.code
        except Exception:
            continue
        if code in ok:
            kind = k
            break
    _probe_cache[host] = kind
    return kind


def host_kind(host):
    if host == "github.com":
        return "github"
    if host in GITLAB_HOSTS:
        return "gitlab"
    if host in GITEA_HOSTS:
        return "gitea"
    return _probe(host)


def parse(url):
    """URL de upstream -> Repo(kind, host, path) sau None dacă gazda nu are API suportat."""
    u = urllib.parse.urlparse((url or "").strip())
    host = u.netloc.lower().removeprefix("www.")
    if not host or u.scheme not in ("http", "https"):
        return None
    segs = [s for s in u.path.split("/") if s]
    if "-" in segs:                      # GitLab: .../-/tree/...
        segs = segs[:segs.index("-")]
    kind = host_kind(host)
    if kind is None:
        return None
    if kind in ("github", "gitea"):
        segs = segs[:2]
    if len(segs) < 2:
        return None
    return Repo(kind, host, re.sub(r"\.git$", "", "/".join(segs)))


def spdx_from_text(t):
    """Euristică pe textul fișierului de licență (doar licențe standard, recunoscute prin fraze)."""
    t = " ".join(t.split()).lower()
    if "gnu affero general public license" in t:
        return "AGPL-3.0"
    if "gnu lesser general public license" in t:
        return "LGPL-3.0" if "version 3" in t else "LGPL-2.1"
    if "gnu general public license" in t:
        return "GPL-3.0" if "version 3" in t else ("GPL-2.0" if "version 2" in t else None)
    if "apache license" in t and "version 2.0" in t:
        return "Apache-2.0"
    if "mozilla public license" in t and "2.0" in t:
        return "MPL-2.0"
    if "permission to use, copy, modify, and/or distribute this software" in t:
        return "ISC"
    if "permission is hereby granted, free of charge" in t:
        return "MIT"
    if "redistribution and use in source and binary forms" in t:
        return "BSD-3-Clause" if "neither the name" in t else "BSD-2-Clause"
    return None


def license_of(url):
    """-> (spdx | None, notă). Cele din euristică sunt marcate în notă."""
    r = parse(url)
    if not r:
        return None, "upstream pe gazdă fără API suportat"
    try:
        if r.kind == "github":
            lic = (get_json(f"https://api.github.com/repos/{r.path}").get("license") or {}).get("spdx_id")
            return (lic, None) if lic not in (None, "NOASSERTION", "NONE", "OTHER") else (None, "licență nedetectată/non-standard")
        if r.kind == "gitlab":
            key = ((get_json(f"https://{r.host}/api/v4/projects/{urllib.parse.quote(r.path, safe='')}?license=true")
                    .get("license")) or {}).get("key", "")
            lic = GITLAB_LICENSES.get(key.lower())
            return (lic, None) if lic else (None, f"licență GitLab nerecunoscută: {key or 'lipsă'}")
        # gitea / forgejo: fără câmp de licență în API -> euristică pe fișierul din rădăcină
        for name in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "COPYING.md"):
            try:
                txt = http_get(f"https://{r.host}/api/v1/repos/{r.path}/raw/{name}").decode("utf-8", "replace")
            except urllib.error.HTTPError:
                continue
            lic = spdx_from_text(txt)
            return (lic, "detectată euristic din " + name) if lic else (None, f"{name} nerecunoscut")
        return None, "fișier de licență negăsit"
    except Exception as e:
        return None, f"API {r.kind}: {e}"


def _release(r):
    """-> (tag, [nume artefacte]); gol dacă nu există release-uri."""
    try:
        if r.kind == "github":
            d = get_json(f"https://api.github.com/repos/{r.path}/releases/latest")
            return d.get("tag_name", ""), [a["name"] for a in d.get("assets", [])]
        if r.kind == "gitlab":
            lst = get_json(f"https://{r.host}/api/v4/projects/{urllib.parse.quote(r.path, safe='')}/releases?per_page=1")
            if not lst:
                return "", []
            return lst[0].get("tag_name", ""), [l["name"] for l in lst[0].get("assets", {}).get("links", [])]
        d = get_json(f"https://{r.host}/api/v1/repos/{r.path}/releases/latest")
        return d.get("tag_name", ""), [a["name"] for a in d.get("assets", [])]
    except Exception:
        return "", []


def latest_tag(url):
    r = parse(url)
    return _release(r)[0] if r else ""


def snapshot(url):
    """Date pentru clasificare: {kind, langs, files, assets, tag}. Aruncă excepție la eroare API."""
    r = parse(url)
    if not r:
        raise ValueError("upstream pe gazdă fără API suportat")
    if r.kind == "github":
        base = f"https://api.github.com/repos/{r.path}"
        langs = get_json(base + "/languages")
        files = [x["name"] for x in get_json(base + "/contents")]
    elif r.kind == "gitlab":
        base = f"https://{r.host}/api/v4/projects/{urllib.parse.quote(r.path, safe='')}"
        langs = get_json(base + "/languages")
        files = [x["name"] for x in get_json(base + "/repository/tree?per_page=100")]
    else:
        base = f"https://{r.host}/api/v1/repos/{r.path}"
        langs = get_json(base + "/languages")
        files = [x["name"] for x in get_json(base + "/contents")]
    tag, assets = _release(r)
    return {"kind": r.kind, "langs": langs, "files": files, "assets": assets, "tag": tag}
