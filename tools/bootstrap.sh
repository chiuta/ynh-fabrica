#!/usr/bin/env bash
# Punere în funcțiune a fabricii pe GitHub, o singură dată.
# Utilizare: tools/bootstrap.sh ORGANIZAȚIE [NUME_DEPOZIT]
#   Organizația trebuie să existe deja (GitHub nu permite crearea ei prin API).
#   DRY=1 afișează comenzile fără să le execute.
# Necesită: gh autentificat (gh auth login), git.
set -euo pipefail

ORG="${1:?Utilizare: bootstrap.sh ORGANIZAȚIE [NUME_DEPOZIT]}"
REPO="${2:-ynh-fabrica}"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
DRY="${DRY:-0}"

run() {
  if [ "$DRY" = "1" ]; then printf '[dry-run]'; printf ' %q' "$@"; printf '\n'; else "$@"; fi
}

cd "$HERE"

if [ "$DRY" != "1" ]; then
  gh auth status >/dev/null 2>&1 || { echo "Rulează întâi: gh auth login" >&2; exit 1; }
  gh api "orgs/$ORG" >/dev/null 2>&1 || { echo "Organizația $ORG nu există sau nu ai acces." >&2; exit 1; }
fi

# 1. Depozit local + commit cu identitatea ta
if [ ! -d .git ]; then
  run git init -q -b main
fi
run git config user.name "Alexio"
run git config user.email "alexio@trom.tf"
run git add -A
run git commit -q -m "ynh-fabrica: scheletul inițial" || true

# 2. Depozit public în organizație (sare peste dacă există deja)
if [ "$DRY" != "1" ] && gh repo view "$ORG/$REPO" >/dev/null 2>&1; then
  echo "Depozitul $ORG/$REPO există deja; îl folosesc."
  run git remote add origin "https://github.com/$ORG/$REPO.git" 2>/dev/null || true
  run git push -u origin main
else
  run gh repo create "$ORG/$REPO" --public --source=. --remote=origin --push \
    --description "Fabrică automată de pachete YunoHost pentru aplicațiile din wishlist"
fi

# 3. Variabile și secrete
run gh variable set FABRICA_ORG --body "$ORG" -R "$ORG/$REPO"
run gh variable set MIN_LEVEL --body "4" -R "$ORG/$REPO"
if [ "$DRY" = "1" ]; then
  echo "[dry-run] gh secret set ANTHROPIC_API_KEY (valoare cerută interactiv)"
  echo "[dry-run] gh secret set FABRICA_TOKEN (valoare cerută interactiv)"
else
  echo "Cheie API Anthropic DEDICATĂ (cu limită de cheltuieli), fără ecou:"
  read -r -s -p "ANTHROPIC_API_KEY: " KEY; echo
  printf '%s' "$KEY" | gh secret set ANTHROPIC_API_KEY -R "$ORG/$REPO"
  echo "Token GitHub cu drept de creare depozite în $ORG și scriere workflow-uri (repo + workflow):"
  read -r -s -p "FABRICA_TOKEN: " TOK; echo
  printf '%s' "$TOK" | gh secret set FABRICA_TOKEN -R "$ORG/$REPO"
  unset KEY TOK
fi

# 4. GitHub Pages pentru catalog (/docs pe main)
run gh api -X POST "repos/$ORG/$REPO/pages" -f "source[branch]=main" -f "source[path]=/docs" || \
  echo "Pages nu s-a activat (poate există deja); verifică în Settings → Pages."

# 5. Prima sincronizare a cozii
run gh workflow run refresh-queue.yml -R "$ORG/$REPO"

cat <<EOF

Gata. Pașii următori:
  1. Urmărește rularea: gh run watch -R $ORG/$REPO
  2. Probă fără publicare: Actions → "Împachetează următoarele aplicații" → Run workflow,
     count=1, dry_run=1 (alege o aplicație statică din STATUS.md cu only=<id>).
  3. Dacă rezultatul e bun, rulează fără dry_run. Catalogul apare la https://$ORG.github.io/$REPO/
EOF
