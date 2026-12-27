#!/usr/bin/env python3
"""Aplică rezultatele (results/*.json) în coadă. Utilizare: record_results.py DIR"""
import datetime
import json
import pathlib
import sys

from common import add_spend, load_queue, save_queue


def main():
    d = pathlib.Path(sys.argv[1])
    q = load_queue()
    for f in sorted(d.rglob("result-*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        e = q.get(r["id"])
        if not e:
            continue
        cost = float(r.get("cost_usd") or 0)
        if cost:
            add_spend(datetime.date.today().strftime("%Y-%m"), cost)   # și rulările de probă costă
            e["cost_usd"] = round(e.get("cost_usd", 0.0) + cost, 4)
        if r.get("dry_run") or str(r.get("detail", "")).startswith("DRY_RUN") or r["status"] in ("infra", "ready"):
            continue                      # probele și erorile de infrastructură nu modifică starea aplicației
        today = datetime.date.today().isoformat()
        e["detail"] = r.get("detail", "")[:300]
        if r["status"] == "update-failed":
            # pachetul publicat rămâne valid; nu reîncercăm actualizarea 30 de zile
            e["update_failed"] = today
            continue
        if r.get("mode") == "update":
            e["last_update"] = today          # nu consumă plafonul lunar de pachete noi
        else:
            e["status"] = r["status"]
            e["attempts"] = e.get("attempts", 0) + 1
            e["last_run"] = today
        if r.get("repo_url"):
            e["repo_url"] = r["repo_url"]
        if r.get("level"):
            e["level"] = int(r["level"])
        if r.get("pkg_version"):
            e["pkg_version"] = r["pkg_version"]
        if r["status"] == "passed":
            e["outdated"] = False
            e.pop("update_failed", None)
    save_queue(q)


if __name__ == "__main__":
    main()
