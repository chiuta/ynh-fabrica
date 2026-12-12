#!/usr/bin/env python3
"""Sincronizează coada locală cu wishlist.toml din YunoHost/apps.

- adaugă aplicațiile noi;
- detectează licența upstream (doar GitHub, prin API; cache în queue.json);
- marchează "needs-review" ce nu are licență liberă clară, upstream non-GitHub
  sau un draft existent (nu dublăm munca altora);
- marchează "gone" aplicațiile dispărute din wishlist (de regulă au intrat în
  catalogul oficial) - nu le mai împachetăm.
"""
import datetime
import os
import sys
import tomllib

import forge
from common import FREE_SPDX, ROOT, load_queue, save_queue

WISHLIST_URL = "https://raw.githubusercontent.com/YunoHost/apps/main/wishlist.toml"


def main():
    raw = tomllib.loads(forge.http_get(WISHLIST_URL).decode("utf-8"))
    q = load_queue()
    today = datetime.date.today().isoformat()
    checked = 0
    # limită de apeluri API per rulare (politicos față de GitHub)
    max_api = int(os.environ.get("MAX_API_CALLS", "300"))

    for app_id, info in raw.items():
        e = q.setdefault(app_id, {"status": "new", "attempts": 0, "license": None})
        e["name"] = info.get("name", app_id)
        e["description"] = info.get("description", "")
        e["upstream"] = info.get("upstream", "")
        e["website"] = info.get("website", "")
        e["added_date"] = info.get("added_date", 0)
        e["gone"] = False
        draft = info.get("draft")
        if draft:
            e["draft"] = draft

        if e["status"] in ("passed", "failed", "generation-failed", "rejected") or e.get("manual"):
            continue  # nu atingem ce a fost încercat sau decis manual

        reason = None
        if draft:
            reason = f"există deja un draft: {draft}"
        else:
            if not forge.parse(e["upstream"]):
                reason = "upstream pe gazdă fără API suportat: verifică licența manual"
            else:
                if e["license"] is None and checked < max_api:
                    lic, note = forge.license_of(e["upstream"])
                    checked += 1
                    e["license"] = lic
                    if note:
                        e["license_note"] = note
                if e["license"] is None:
                    reason = e.get("license_note", "licență necunoscută")
                elif e["license"] not in FREE_SPDX:
                    reason = f"licență neliberă/nerecunoscută: {e['license']}"
        if reason:
            e["status"], e["reason"] = "needs-review", reason
        else:
            e["status"] = "pending"
            e.pop("reason", None)

    for app_id, e in q.items():
        if app_id not in raw and not e.get("gone"):
            e["gone"] = True
            e["gone_since"] = today
            if e["status"] in ("new", "pending", "needs-review") and not e.get("manual"):
                e["status"] = "gone"

    save_queue(q)
    (ROOT / "queue" / "last_run.txt").write_text(today + "\n")  # heartbeat anti-dezactivare
    print(f"{len(raw)} aplicații în wishlist, {checked} apeluri API licență.")


if __name__ == "__main__":
    sys.exit(main())
