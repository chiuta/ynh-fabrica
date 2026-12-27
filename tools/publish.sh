#!/usr/bin/env bash
# Publică pachetul pregătit de build_one.sh. Rulează în job separat, fără Claude.
# Utilizare: publish.sh DIR_ARTEFACT   (conține ready-<id>.json și pkg-<id>/)
# Mediu: APP_ID APP_NAME FABRICA_ORG GH_TOKEN; (update) MODE=update NEW_TAG
set -uo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
IN="$(cd "$1" 2>/dev/null && pwd)" || exit 0
MODE="${MODE:-new}"
READY="$IN/ready-$APP_ID.json"; SRC="$IN/pkg-$APP_ID"
[ -f "$READY" ] && [ -d "$SRC" ] || { echo "[$APP_ID] nimic de publicat"; exit 0; }
OUT="$HERE/results"; mkdir -p "$OUT"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
PKG="$TMP/pkg"
URL="https://github.com/$FABRICA_ORG/${APP_ID}_ynh"
PUSH_URL="${PUSH_URL:-https://x-access-token:${GH_TOKEN:-}@github.com/$FABRICA_ORG/${APP_ID}_ynh.git}"
LEVEL="$(python3 -I -c 'import json,sys; v=str(json.load(open(sys.argv[1])).get("level","")); print(v if v.isdigit() else "")' "$READY")"

result() { # status detail [repo_url]
  python3 -I - "$READY" "$APP_ID" "$MODE" "$1" "$2" "${3:-}" <<'PY' > "$OUT/result-$APP_ID.json"
import json, sys
ready, app, mode, status, detail, url = sys.argv[1:7]
r = json.load(open(ready))
r.update(id=app, mode=mode, status=status, detail=detail, repo_url=url, dry_run=False)
print(json.dumps(r))
PY
  echo "[$APP_ID] $1: $2"
}
g() { git -c core.hooksPath=/dev/null -c user.name=Alexio -c user.email=alexio@trom.tf "$@"; }

if [ "$MODE" = update ]; then
  g clone -q "${PKG_REPO_URL:-$URL}" "$PKG" || { result infra "nu pot clona depozitul pachetului"; exit 1; }
  find "$PKG" -mindepth 1 -maxdepth 1 ! -name .git ! -name .github -exec rm -rf {} +
else
  mkdir -p "$PKG"
fi
# numai fișiere obișnuite; .git și .github din artefact sunt ignorate
(cd "$SRC" && find . -type f -not -path '*/.git/*' -not -path './.github/*' -exec cp --parents -t "$PKG" {} +)
mkdir -p "$PKG/.github/workflows"
cp "$HERE/templates/app-lint.yml" "$PKG/.github/workflows/lint.yml"
cp "$HERE/tools/lint_gate.py" "$PKG/.github/lint_gate.py"
cd "$PKG" || exit 1

if [ "$MODE" = update ]; then
  g add -A
  g diff --cached --quiet && { result update-failed "nicio modificare după actualizare"; exit 0; }
  g commit -q -m "Actualizare ${APP_NAME} la ${NEW_TAG} (generată automat, nivel package_check ${LEVEL})"
  if g push -q "$PUSH_URL" HEAD:main 2>/dev/null; then
    result passed "actualizat la ${NEW_TAG}" "$URL"
  else
    result update-failed "push eșuat (token/permisiuni?)"
  fi
  exit 0
fi
g init -q -b main
g add -A && g commit -q -m "Împachetare inițială ${APP_NAME} pentru YunoHost (generată automat, nivel package_check ${LEVEL})"
if gh repo create "$FABRICA_ORG/${APP_ID}_ynh" --public --source=. \
     --description "YunoHost package for ${APP_NAME} (unofficial, auto-generated; see README)" >/dev/null 2>&1 \
   && g push -q "$PUSH_URL" HEAD:main 2>/dev/null; then
  result passed "publicat" "$URL"
else
  result failed "publicarea a eșuat (token/permisiuni/rate limit?)"
fi
sleep "${PUBLISH_PAUSE:-30}"   # evită limitele secundare GitHub
