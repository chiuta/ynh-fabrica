#!/usr/bin/env python3
"""Clasifică aplicațiile `pending` pe arhetip și complexitate (simplu -> complex).

Folosește 3 apeluri API per aplicație (limbi, fișierele din rădăcină, ultimul release; GitHub/GitLab/Gitea),
cu plafon per rulare (MAX_CLASSIFY, implicit 100) și rezultat păstrat în queue.json.
"""
import os
import re
import sys

import forge
from common import load_queue, save_queue

COMPLEXITY = {"static": 1, "binary": 2, "php": 3, "python": 4, "node": 5,
              "source-build": 6, "other": 7, "docker": 9}

STATIC_ASSET = re.compile(r"(dist|static|web|www|html|build|site)[^/]*\.(zip|tar\.gz|tgz)$", re.I)
LINUX_AMD64 = re.compile(r"linux.*(amd64|x86[_-]64|x64)|(amd64|x86[_-]64|x64).*linux", re.I)
ARCHIVE = re.compile(r"\.(tar\.gz|tgz|tar\.xz|zip)$|^[^.]+$", re.I)  # arhivă sau binar fără extensie
NATIVE_LANGS = {"Go", "Rust", "C", "C++", "Zig", "Nim", "Crystal"}
WEB_LANGS = {"HTML", "CSS", "JavaScript", "TypeScript", "Vue", "Svelte", "SCSS"}


def classify(langs, files, assets):
    """langs: {limbă: octeți}; files: nume din rădăcină; assets: nume de artefacte din ultimul release."""
    top = max(langs, key=langs.get) if langs else ""
    fl = {f.lower() for f in files}
    has_docker = "dockerfile" in fl or any(f.startswith("docker-compose") for f in fl)
    linux_bins = [a for a in assets if LINUX_AMD64.search(a) and ARCHIVE.search(a)]

    if assets and any(STATIC_ASSET.search(a) for a in assets) and top in WEB_LANGS \
            and not ({"composer.json", "requirements.txt", "pyproject.toml"} & fl):
        return "static"
    if linux_bins and top in NATIVE_LANGS:
        return "binary"
    if top == "PHP" or "composer.json" in fl:
        return "php"
    if top == "Python" or {"pyproject.toml", "requirements.txt", "setup.py"} & fl:
        return "python"
    if "package.json" in fl or top in WEB_LANGS:
        return "node"
    if top in NATIVE_LANGS:
        return "source-build"
    if has_docker:
        return "docker"
    return "other"


def main():
    q = load_queue()
    cap = int(os.environ.get("MAX_CLASSIFY", "100"))
    done = 0
    for app_id, e in sorted(q.items(), key=lambda kv: kv[1].get("added_date", 0)):
        if done >= cap:
            break
        if e["status"] != "pending" or e.get("archetype"):
            continue
        if not forge.parse(e.get("upstream", "")):
            continue
        try:
            snap = forge.snapshot(e["upstream"])
        except Exception as ex:
            e["classify_note"] = str(ex)[:120]
            done += 1
            continue
        done += 1
        langs, files, assets, tag = snap["langs"], snap["files"], snap["assets"], snap["tag"]
        arch = classify(langs, files, assets)
        e["archetype"], e["complexity"], e["latest_release"] = arch, COMPLEXITY[arch], tag
        if arch == "docker":
            e["status"], e["reason"] = "needs-review", "upstream doar Docker: nu se poate împacheta automat"
    save_queue(q)
    print(f"{done} aplicații clasificate")


if __name__ == "__main__":
    sys.exit(main())
