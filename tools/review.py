#!/usr/bin/env python3
"""Decizii manuale asupra cozii.

  review.py list [text]                       aplicațiile în needs-review (filtru opțional pe motiv/id)
  review.py approve ID [--license SPDX] [--archetype A]
                                              needs-review -> pending (aprobare manuală, nu mai e atinsă de sincronizare)
  review.py reject ID [--note TEXT]           exclude definitiv aplicația
  review.py retry ID                          failed/generation-failed/rejected -> pending, încercări resetate

Aprobarea unei licențe nelibere este posibilă, dar generarea declară atunci antifeature-ul
`not-totally-free-upstream` (vezi templates/COMMON.md). Pe gazde fără API este obligatoriu --archetype.
"""
import argparse
import re
import sys

import forge
from classify import COMPLEXITY
from common import load_queue, save_queue

LICENSE_RE = re.compile(r"^[A-Za-z0-9.+-]{1,40}$")


def die(msg):
    print("Eroare:", msg, file=sys.stderr)
    sys.exit(1)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("list"); p.add_argument("text", nargs="?", default="")
    for name in ("approve", "reject", "retry"):
        p = sub.add_parser(name); p.add_argument("id")
        if name == "approve":
            p.add_argument("--license", default=""); p.add_argument("--archetype", default="")
        if name == "reject":
            p.add_argument("--note", default="")
    a = ap.parse_args(argv)
    q = load_queue()

    if a.cmd == "list":
        for k, v in sorted(q.items()):
            if v["status"] == "needs-review" and a.text.lower() in (k + " " + v.get("reason", "")).lower():
                print(f"{k}\t{v.get('upstream', '')}\t{v.get('reason', '')}")
        return 0

    if a.id not in q:
        die(f"id necunoscut: {a.id}")
    e = q[a.id]

    if a.cmd == "approve":
        if e["status"] not in ("needs-review", "rejected", "gone"):
            die(f"{a.id} este în starea {e['status']}, nu se poate aproba")
        if a.license and not LICENSE_RE.match(a.license):
            die("licență invalidă (folosește un identificator SPDX)")
        if a.archetype and a.archetype not in COMPLEXITY:
            die("arhetip invalid: " + ", ".join(sorted(COMPLEXITY)))
        if a.license:
            e["license"] = a.license
        if not e.get("license"):
            die("aplicația nu are licență; dă --license")
        if a.archetype:
            e["archetype"], e["complexity"] = a.archetype, COMPLEXITY[a.archetype]
        elif not e.get("archetype") and not forge.parse(e.get("upstream", "")):
            die("upstream fără API suportat: dă --archetype")
        e.update(status="pending", manual=True, gone=False)
        e.pop("reason", None)
    elif a.cmd == "reject":
        e.update(status="rejected", manual=True, reason=("respinsă manual: " + a.note).strip(" :"))
    elif a.cmd == "retry":
        if e["status"] not in ("failed", "generation-failed", "rejected"):
            die(f"{a.id} este în starea {e['status']}")
        e.update(status="pending", attempts=0, manual=True)
        e.pop("reason", None)
    save_queue(q)
    print(f"{a.id}: {e['status']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
