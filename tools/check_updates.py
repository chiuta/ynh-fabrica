#!/usr/bin/env python3
"""Marchează `outdated` pachetele publicate al căror upstream are un release mai nou.

Compară ultimul tag GitHub cu versiunea din manifest (partea dinaintea lui `~ynh`).
Doar detectează; actualizarea efectivă rămâne manuală sau pentru o treaptă ulterioară.
"""
import os
import sys

import forge
from common import load_queue, save_queue


def norm(v):
    return v.strip().lstrip("vV").split("~")[0]


def main():
    q = load_queue()
    cap = int(os.environ.get("MAX_UPDATE_CHECKS", "100"))
    n = 0
    for e in q.values():
        if n >= cap:
            break
        if e["status"] != "passed":
            continue
        try:
            tag = forge.latest_tag(e.get("upstream", ""))
        except Exception:
            continue
        n += 1
        if tag:
            e["latest_release"] = tag
            e["outdated"] = bool(e.get("pkg_version")) and norm(tag) != norm(e["pkg_version"])
    save_queue(q)
    print(f"{n} pachete verificate")


if __name__ == "__main__":
    sys.exit(main())
