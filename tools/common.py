"""Utilitare comune: încărcare/salvare coadă."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
QUEUE = ROOT / "queue" / "queue.json"

# Licențe upstream considerate libere (SPDX). Orice altceva => "needs-review".
FREE_SPDX = {
    "AGPL-3.0", "AGPL-3.0-only", "AGPL-3.0-or-later",
    "GPL-2.0", "GPL-2.0-only", "GPL-2.0-or-later",
    "GPL-3.0", "GPL-3.0-only", "GPL-3.0-or-later",
    "LGPL-2.1", "LGPL-2.1-only", "LGPL-2.1-or-later",
    "LGPL-3.0", "LGPL-3.0-only", "LGPL-3.0-or-later",
    "MIT", "MIT-0", "ISC", "BSD-2-Clause", "BSD-3-Clause", "0BSD",
    "Apache-2.0", "MPL-2.0", "EPL-2.0", "EUPL-1.2", "Zlib",
    "Unlicense", "CC0-1.0", "Artistic-2.0", "BlueOak-1.0.0",
}


def load_queue():
    if QUEUE.exists():
        return json.loads(QUEUE.read_text(encoding="utf-8"))
    return {}


def save_queue(q):
    QUEUE.parent.mkdir(parents=True, exist_ok=True)
    QUEUE.write_text(
        json.dumps(q, indent=1, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def spend_path():
    return QUEUE.parent / "spend.json"


def load_spend():
    p = spend_path()
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def add_spend(month, amount):
    d = load_spend()
    d[month] = round(d.get(month, 0.0) + float(amount), 4)
    spend_path().parent.mkdir(parents=True, exist_ok=True)
    spend_path().write_text(json.dumps(d, indent=1, sort_keys=True) + "\n", encoding="utf-8")
