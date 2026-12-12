#!/usr/bin/env python3
"""Poarta de linter pentru pachete NEOFICIALE.

package_linter marchează orice aplicație absentă din catalogul oficial YunoHost cu o eroare critică
(AppCatalog.is_in_catalog) și cu o eroare (AppCatalog.state_is_working). Pentru pachetele noastre acestea
sunt inevitabile, deci le ignorăm; orice altă eroare sau eroare critică blochează publicarea.

Utilizare: lint_gate.py CALE/package_linter.py CALE_PACHET
Cod de ieșire: 0 = trece, 1 = erori relevante, 2 = linterul nu a produs un rezultat valid.
"""
import json
import subprocess
import sys

IGNORED_PREFIXES = ("AppCatalog.",)


def relevant(report):
    return {sev: [i for i in report.get(sev, []) if not i.startswith(IGNORED_PREFIXES)]
            for sev in ("critical", "error")}


def main(argv):
    linter, app = argv[1], argv[2]
    j = subprocess.run([sys.executable, linter, app, "--json"], capture_output=True, text=True)
    try:
        report = json.loads(j.stdout)
    except ValueError:
        print("LINT_GATE: ieșire JSON invalidă de la package_linter")
        print(j.stdout[-500:], j.stderr[-500:])
        return 2
    # raportul citibil (cu mesaje) pentru logul de reparare
    print(subprocess.run([sys.executable, linter, app], capture_output=True, text=True).stdout)
    bad = relevant(report)
    if any(bad.values()):
        print("LINT_GATE: erori relevante (ignorăm AppCatalog.*, normale pentru pachete neoficiale):", json.dumps(bad))
        return 1
    print("LINT_GATE: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
