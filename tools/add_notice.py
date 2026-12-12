#!/usr/bin/env python3
"""Adaugă (idempotent) nota standard în README.md al pachetului, controlată de pipeline, nu de model.

Utilizare: add_notice.py PKG_DIR APP_NAME LEVEL UPSTREAM_LICENSE UPSTREAM_URL
"""
import pathlib
import re
import sys

START, END = "<!-- ynh-fabrica-notice:start -->", "<!-- ynh-fabrica-notice:end -->"


def block(name, level, lic, url):
    return f"""{START}
## Unofficial package

This is an **unofficial, automatically generated** YunoHost package for {name}. It is not endorsed by the
YunoHost project or by the {name} authors. It passed YunoHost's `package_check` (quality level {level or "n/a"};
unofficial apps cannot go above level 4 because they are not in the official catalog) and `package_linter`
(ignoring the checks that only apply to catalog apps). Generated packages can still contain mistakes: review
the scripts before installing, and keep backups.

- Upstream: {url}
- Upstream license: {lic or "see upstream"} (the application is distributed under its own license)
- License of this packaging: Apache-2.0 (see `LICENSE`)

Install: `yunohost app install <URL of this repository>`
{END}
"""


def main():
    pkg, name, level, lic, url = sys.argv[1:6]
    f = pathlib.Path(pkg) / "README.md"
    text = f.read_text(encoding="utf-8") if f.exists() else f"# {name} for YunoHost\n"
    text = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", text, flags=re.S).rstrip() + "\n\n"
    f.write_text(text + block(name, level, lic, url), encoding="utf-8")


if __name__ == "__main__":
    main()
