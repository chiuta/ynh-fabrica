#!/usr/bin/env python3
"""Alege următoarele N aplicații de împachetat (JSON pentru matrix), de la simplu la complex.

Utilizare: pick_next.py [N] [--only ID] [--updates]
  --updates: alege pachetele publicate cu release upstream mai nou (nu consumă plafonul lunar de pachete noi)
- N este plafonat la HARD_CAP;
- ordinea: complexitate crescătoare (static -> binar -> PHP -> Python -> Node -> ...), apoi
  neîncercate înaintea celor eșuate, apoi cele mai vechi din wishlist;
- plafon lunar de pachete noi (MAX_PER_MONTH, implicit 20) și buget lunar în dolari (MAX_MONTHLY_USD, implicit 30),
  calculat din costurile reale raportate de Claude Code (queue/spend.json).
"""
import datetime
import json
import os
import sys

from common import load_queue, load_spend

HARD_CAP = 5
MAX_ATTEMPTS = 2


def main():
    args = sys.argv[1:]
    updates = "--updates" in args
    if updates:
        args.remove("--updates")
    only = None
    if "--only" in args:
        i = args.index("--only")
        only = args[i + 1]
        del args[i:i + 2]
    n = min(int(args[0]) if args else 3, HARD_CAP)

    q = load_queue()
    month = datetime.date.today().strftime("%Y-%m")
    budget = float(os.environ.get("MAX_MONTHLY_USD", "30"))
    if load_spend().get(month, 0.0) >= budget:
        print("[]")                                  # buget lunar epuizat: nu mai pornim nimic
        gh_out = os.environ.get("GITHUB_OUTPUT")
        if gh_out:
            with open(gh_out, "a", encoding="utf-8") as f:
                f.write("apps=[]\ncount=0\n")
        return 0
    used = sum(1 for v in q.values() if str(v.get("last_run", "")).startswith(month))
    left = int(os.environ.get("MAX_PER_MONTH", "20")) - used
    if not only and not updates:
        n = max(0, min(n, left))

    if updates:
        today = datetime.date.today()
        def recently_failed(v):
            d = v.get("update_failed")
            return bool(d) and (today - datetime.date.fromisoformat(d)).days < 30
        cands = [(k, v) for k, v in q.items()
                 if v["status"] == "passed" and v.get("outdated") and v.get("latest_release")
                 and not recently_failed(v)]
        cands.sort(key=lambda kv: kv[1].get("complexity", 9))   # întâi cele simple
    elif only:
        cands = [(only, q[only])] if only in q else []
    else:
        cands = [
            (k, v) for k, v in q.items()
            if not v.get("gone") and v.get("archetype") and (
                v["status"] == "pending"
                or (v["status"] in ("failed", "generation-failed") and v.get("attempts", 0) < MAX_ATTEMPTS)
            )
        ]
        cands.sort(key=lambda kv: (kv[1].get("complexity", 9), kv[1].get("attempts", 0),
                                   kv[1].get("added_date", 0)))
    picked = [
        {
            "id": k,
            "name": v["name"],
            "upstream": v["upstream"],
            "license": v.get("license") or "",
            "description": v.get("description", ""),
            "archetype": v.get("archetype", "other"),
            "new_tag": v.get("latest_release", ""),
        }
        for k, v in cands[:n]
    ]
    out = json.dumps(picked, ensure_ascii=False)
    print(out)
    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a", encoding="utf-8") as f:
            f.write(f"apps={out}\ncount={len(picked)}\n")


if __name__ == "__main__":
    sys.exit(main())
