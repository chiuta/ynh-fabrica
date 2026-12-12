#!/usr/bin/env python3
"""Validare rapidă a manifest.toml (packaging v2), fără rețea și fără LXD.
Cheile permise vin din schema oficială YunoHost/apps (manifest.v2.schema.json).
Uz: manifest_check.py DIR_PACHET   (exit 0 = ok, 1 = erori listate pe stdout)"""
import re
import sys
import tomllib
from pathlib import Path

TOP = {"packaging_format", "id", "name", "version", "description", "maintainers", "upstream",
       "integration", "antifeatures", "install", "resources"}
UPSTREAM = {"license", "license_url", "website", "demo", "admindoc", "userdoc", "code", "fund", "cpe"}
INTEGRATION = {"yunohost", "helpers_version", "architectures", "multi_instance", "ldap", "sso", "disk", "ram"}
RESOURCES = {"apt", "data_dir", "database", "install_dir", "permissions", "ports", "sources",
             "system_user", "nodejs", "ruby", "go", "composer"}
DB_TYPES = {"mysql", "postgresql"}
SOURCE_FORMATS = {"tar.bz2", "tar.gz", "tar.xz", "tar.zst", "xz", "zip", "zst", "docker", "whatever"}
SHA = re.compile(r"^[0-9a-f]{64}$")


def _sha_values(src):
    """Colectează câmpurile sha256 dintr-o sursă (inclusiv cele per arhitectură)."""
    if not isinstance(src, dict):
        return
    for k, v in src.items():
        if k == "sha256":
            yield v
        elif isinstance(v, dict):
            yield from _sha_values(v)


def check(pkg: Path) -> list[str]:
    f = pkg / "manifest.toml"
    if not f.is_file():
        return ["lipsește manifest.toml"]
    try:
        m = tomllib.loads(f.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as e:
        return [f"manifest.toml nu este TOML valid: {e}"]
    errs = []
    if m.get("packaging_format") != 2:
        errs.append("packaging_format trebuie să fie 2")
    for k in sorted(set(m) - TOP):
        errs.append(f"cheie necunoscută la nivel superior: {k}")
    for k in ("id", "name", "version", "description", "upstream", "integration", "resources"):
        if k not in m:
            errs.append(f"lipsește secțiunea/cheia obligatorie: {k}")
    for k in sorted(set(m.get("upstream", {})) - UPSTREAM):
        errs.append(f"cheie necunoscută în [upstream]: {k}")
    for k in sorted(set(m.get("integration", {})) - INTEGRATION):
        errs.append(f"cheie necunoscută în [integration]: {k}")
    res = m.get("resources", {})
    for k in sorted(set(res) - RESOURCES):
        errs.append(f"resursă inexistentă în schemă: resources.{k}")
    db = res.get("database")
    if isinstance(db, dict) and db.get("type") not in DB_TYPES:
        errs.append(f"resources.database.type trebuie să fie mysql sau postgresql (este {db.get('type')!r})")
    for name, src in (res.get("sources") or {}).items():
        fmt = src.get("format") if isinstance(src, dict) else None
        if fmt is not None and fmt not in SOURCE_FORMATS:
            errs.append(f"resources.sources.{name}.format necunoscut: {fmt}")
        for sha in _sha_values(src):
            if not isinstance(sha, str) or not SHA.match(sha) or len(set(sha)) < 4:
                errs.append(f"resources.sources.{name}: sha256 invalid sau inventat ({str(sha)[:16]}...)")
    return errs


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    errs = check(Path(argv[1]))
    for e in errs:
        print(f"manifest_check: {e}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
