#!/usr/bin/env python3
"""Generează STATUS.md din queue/queue.json."""
import collections
import datetime
import html
import os

from common import ROOT, load_queue, load_spend

ORG = os.environ.get("FABRICA_ORG", "ORG")


def esc(x):
    return html.escape(str(x), quote=False)


def main():
    q = load_queue()
    c = collections.Counter(v["status"] for v in q.values())
    lines = [
        "# Stare împachetare YunoHost",
        "",
        f"Actualizat: {datetime.date.today().isoformat()}",
        "",
        "| Stare | Număr |",
        "|---|---|",
    ]
    for s in ("passed", "pending", "failed", "generation-failed", "needs-review", "rejected", "gone", "new"):
        lines.append(f"| {s} | {c.get(s, 0)} |")
    month = datetime.date.today().strftime("%Y-%m")
    spend = load_spend()
    paid = [v["cost_usd"] for v in q.values() if v.get("cost_usd") and v["status"] == "passed"]
    lines += ["", f"Cheltuieli API luna aceasta ({month}): **${spend.get(month, 0.0):.2f}**"
              + (f" · cost mediu per pachet publicat: ${sum(paid) / len(paid):.2f} ({len(paid)} pachete)" if paid else "")]
    causes = collections.Counter(
        (v["status"], (v.get("detail") or "fără detaliu").split(":")[0][:50])
        for v in q.values() if v["status"] in ("failed", "generation-failed"))
    if causes:
        lines += ["", "## Cauze frecvente de eșec (pentru reglarea șabloanelor)", ""]
        for (st, why), n in causes.most_common(8):
            lines.append(f"- {n}× {st}: {esc(why)}")
    lines += ["", "## Publicate (au trecut linter + package_check)", ""]
    for k, v in sorted(q.items()):
        if v["status"] == "passed":
            lines.append(
                f"- [{esc(v['name'])}]({v.get('repo_url', f'https://github.com/{ORG}/{k}_ynh')}) — "
                f"{v.get('license') or '?'}, nivel {v.get('level', '?')}"
                + (" — **upstream mai nou**" if v.get("outdated") else "")
            )
    arch = collections.Counter(v.get("archetype", "neclasificat") for v in q.values() if v["status"] == "pending")
    lines += ["", "## Coadă pe complexitate (în așteptare)", ""]
    for a, n in sorted(arch.items(), key=lambda kv: kv[0]):
        lines.append(f"- {a}: {n}")
    lines += ["", "<details><summary>Necesită verificare manuală (licență / upstream / draft)</summary>", ""]
    for k, v in sorted(q.items()):
        if v["status"] == "needs-review":
            lines.append(f"- `{k}` — {esc(v.get('reason', ''))}")
    lines += ["", "</details>", "", "<details><summary>Eșuate</summary>", ""]
    for k, v in sorted(q.items()):
        if v["status"] in ("failed", "generation-failed"):
            lines.append(f"- `{k}` ({v['status']}, încercări: {v.get('attempts', 0)}) — {esc(v.get('detail', ''))}")
    lines += ["", "</details>", ""]
    (ROOT / "STATUS.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
