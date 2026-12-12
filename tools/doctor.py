#!/usr/bin/env python3
"""Verificare de pregătire a depozitului fabricii (rulează local, cu `gh` autentificat).
Uz: doctor.py [OWNER/REPO]   -> afișează [ok]/[!!] pentru fiecare condiție; exit 1 dacă lipsește ceva obligatoriu."""
import json
import shutil
import subprocess
import sys

NEEDED_SECRETS = ("ANTHROPIC_API_KEY", "FABRICA_TOKEN")
NEEDED_VARS = ("FABRICA_ORG",)
OPTIONAL_VARS = ("MIN_LEVEL", "MAX_BUDGET_USD", "MAX_MONTHLY_USD", "MAX_PER_MONTH", "RUNNER")


def missing(present, needed):
    """Numele din `needed` care nu apar în `present`."""
    have = set(present)
    return [n for n in needed if n not in have]


def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    return r.returncode, r.stdout


def names(kind, repo):
    rc, out = gh(kind, "list", "--repo", repo, "--json", "name")
    return (json.loads(out) if rc == 0 and out.strip() else None)


def main(argv):
    problems = 0

    def report(ok, msg, required=True):
        nonlocal problems
        print(("[ok] " if ok else ("[!!] " if required else "[..] ")) + msg)
        if not ok and required:
            problems += 1

    if not shutil.which("gh"):
        print("[!!] `gh` lipsește")
        return 1
    rc, _ = gh("auth", "status")
    report(rc == 0, "gh este autentificat")
    if rc != 0:
        return 1
    repo = argv[1] if len(argv) > 1 else gh("repo", "view", "--json", "nameWithOwner", "-q", ".nameWithOwner")[1].strip()
    report(bool(repo), f"depozit: {repo or 'negăsit (dă OWNER/REPO)'}")
    if not repo:
        return 1
    sec = names("secret", repo)
    var = names("variable", repo)
    report(sec is not None, "pot lista secretele (drepturi de admin)")
    for n in missing([s["name"] for s in sec or []], NEEDED_SECRETS):
        report(False, f"secretul {n} lipsește")
    report(var is not None, "pot lista variabilele")
    present = [v["name"] for v in var or []]
    for n in missing(present, NEEDED_VARS):
        report(False, f"variabila {n} lipsește")
    for n in missing(present, OPTIONAL_VARS):
        report(False, f"{n} nesetată (se folosește valoarea implicită)", required=False)
    rc, out = gh("api", f"repos/{repo}", "-q", ".private")
    report(out.strip() == "false", "depozitul este public (minute Actions gratuite)")
    print("\nProbleme obligatorii:", problems)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
