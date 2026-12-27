#!/usr/bin/env bash
# Generează -> verifică (cu reparări) -> publică UN singur pachet YunoHost.
# Mediu necesar: APP_ID APP_NAME APP_UPSTREAM APP_LICENSE APP_DESCRIPTION [ARCHETYPE]
#                ANTHROPIC_API_KEY  (generare/reparare)
#                FABRICA_ORG (doar pentru MODE=update). Publicarea: tools/publish.sh; NU da GH_TOKEN acestui script.
# Opționale: MODEL, MIN_LEVEL (implicit 4), MAX_REPAIRS (implicit 2), DIST (bookworm|trixie)
set -uo pipefail
unset GH_TOKEN GITHUB_TOKEN

HERE="$(cd "$(dirname "$0")/.." && pwd)"
WORK="$HERE/work"
PKG="$WORK/${APP_ID}_ynh"
OUT="$HERE/results"
MODEL="${MODEL:-claude-sonnet-5-5}"
MIN_LEVEL="${MIN_LEVEL:-4}"     # 4 = instalabil, upgrade, backup/restore. Nivelul 5 cere zero erori de linter, dar
                                # package_linter dă mereu AppCatalog.state_is_working pentru aplicații din afara catalogului oficial
MAX_REPAIRS="${MAX_REPAIRS:-2}"
MAX_BUDGET_USD="${MAX_BUDGET_USD:-2.00}"   # plafon per apel Claude (generare sau reparare)
ARCHETYPE="${ARCHETYPE:-other}"
MODE="${MODE:-new}"            # new = pachet nou; update = actualizare a unui pachet publicat
NEW_TAG="${NEW_TAG:-}"          # (update) tag-ul upstream țintă
REPO_URL="${PKG_REPO_URL:-https://github.com/${FABRICA_ORG:-ORG}/${APP_ID}_ynh}"
mkdir -p "$OUT"
COSTFILE="$WORK/cost-$APP_ID.txt"; export COSTFILE
mkdir -p "$WORK"; : > "$COSTFILE"
[ "$MODE" = update ] && rm -rf "$PKG"
mkdir -p "$PKG"

strip_ansi() { sed 's/\x1b\[[0-9;]*[A-Za-z]//g'; }

result() { # status detail [repo_url] [level]
  local st="$1"; shift
  if [ "$MODE" = update ]; then case "$st" in failed|generation-failed) st=update-failed;; esac; fi
  set -- "$st" "$@"
  python3 -I - "$APP_ID" "$1" "$2" "${3:-}" "${4:-}" "$PKG/manifest.toml" <<'PY' > "$OUT/result-$APP_ID.json"
import json, os, sys, tomllib
version = ""
cost = 0.0
try:
    cost = sum(float(x) for x in open(os.environ["COSTFILE"]).read().split())
except Exception:
    pass
try:
    version = tomllib.load(open(sys.argv[6], "rb")).get("version", "")
except Exception:
    pass
print(json.dumps({"id": sys.argv[1], "status": sys.argv[2], "detail": sys.argv[3],
                  "repo_url": sys.argv[4], "level": sys.argv[5], "pkg_version": version,
                  "mode": os.environ.get("MODE", "new"), "cost_usd": round(cost, 4),
                  "dry_run": os.environ.get("DRY_RUN", "0") == "1"}))
PY
  echo "[$APP_ID] $1: $2 ${4:+(nivel $4)}"
}

claude_run() { # prompt_file log_file
  local out="$WORK/claude-out-$APP_ID.json"
  ( cd "$PKG" && env -u GH_TOKEN -u GITHUB_TOKEN -u FABRICA_ORG claude -p "$(cat "$1")" \
      --model "$MODEL" --max-turns 40 --max-budget-usd "$MAX_BUDGET_USD" --output-format json \
      --allowedTools "Read(./**),Write(./**),Edit(./**),WebFetch,Bash(curl:*),Bash(sha256sum:*),Bash(ls:*),Bash(mkdir:*),Bash(tar:*),Bash(unzip:*)" \
      > "$out" 2> "$out.err" )
  local rc=$?
  cat "$out.err" "$out" >> "$2" 2>/dev/null || true
  local cost
  cost="$(python3 -I - "$out" "$rc" <<'PY'
import json, sys
try:
    r = json.load(open(sys.argv[1]))
    cost = float(r.get("total_cost_usd") or 0)
    bad = sys.argv[2] != "0" or bool(r.get("is_error"))
except Exception:
    cost, bad = 0.0, True
print(cost)
sys.exit(3 if bad and not cost else 0)
PY
)"
  local st=$?
  echo "$cost" >> "$COSTFILE"
  # eșec fără cost = cheie, CLI sau rețea: nu e vina aplicației
  [ "$st" -eq 0 ] || infra "claude (cod $rc): $(cat "$out.err" "$out" 2>/dev/null | head -n 1 | head -c 200)"
}
infra() { result infra "$1"; exit 1; }

# ---------- 1. Generare ----------
export APP_ID APP_NAME APP_UPSTREAM APP_LICENSE APP_DESCRIPTION NEW_TAG

# ---------- 0. Unelte de verificare (înainte de orice apel plătit) ----------
if [ ! -f "$WORK/package_linter/package_linter.py" ]; then
  rm -rf "$WORK/package_linter" "$WORK/venv"
  git clone --depth 1 https://github.com/YunoHost/package_linter "$WORK/package_linter" >/dev/null 2>&1
  { python3 -m venv "$WORK/venv" && "$WORK/venv/bin/pip" install -q -r "$WORK/package_linter/requirements.txt" 2>&1 | tail -n 2; } \
    || { rm -rf "$WORK/package_linter"; infra "nu pot instala dependențele package_linter"; }
fi
[ -f "$WORK/package_check/package_check.sh" ] || git clone --depth 1 https://github.com/YunoHost/package_check "$WORK/package_check" >/dev/null 2>&1
[ -f "$WORK/package_linter/package_linter.py" ] && [ -x "$WORK/venv/bin/python" ] && [ -f "$WORK/package_check/package_check.sh" ] \
  || infra "lipsesc package_linter, venv sau package_check"
if [ "$MODE" = update ]; then
  # actualizare: pornim de la depozitul publicat, Claude doar ridică versiunea
  if ! git clone -q "$REPO_URL" "$PKG" 2>"$WORK/clone-$APP_ID.log"; then
    result failed "nu pot clona depozitul pachetului"; exit 0
  fi
  python3 -I "$HERE/tools/render_template.py" "$HERE/templates/UPDATE.md" \
    APP_ID APP_NAME APP_UPSTREAM NEW_TAG > "$WORK/prompt-$APP_ID.md"
  claude_run "$WORK/prompt-$APP_ID.md" "$WORK/gen-$APP_ID.log"
else
GUIDE_FILE="$HERE/templates/archetypes/$ARCHETYPE.md"
[ -f "$GUIDE_FILE" ] || GUIDE_FILE="$HERE/templates/archetypes/other.md"
ARCHETYPE_GUIDE="$(cat "$GUIDE_FILE")"; export ARCHETYPE_GUIDE
COMMON_RULES="$(python3 -I "$HERE/tools/render_template.py" "$HERE/templates/COMMON.md" APP_LICENSE)"; export COMMON_RULES
python3 -I "$HERE/tools/render_template.py" "$HERE/templates/GENERATE.md" \
  APP_ID APP_NAME APP_UPSTREAM APP_LICENSE APP_DESCRIPTION ARCHETYPE_GUIDE COMMON_RULES > "$WORK/prompt-$APP_ID.md"
claude_run "$WORK/prompt-$APP_ID.md" "$WORK/gen-$APP_ID.log"
fi

check_generated() {
  if [ -f "$PKG/FAILED.md" ]; then
    result generation-failed "$(head -c 250 "$PKG/FAILED.md" | tr '\n' ' ')"; return 1
  fi
  if [ ! -f "$PKG/manifest.toml" ]; then
    result generation-failed "manifest.toml lipsește după generare"; return 1
  fi
}
check_generated || exit 0

# ---------- 2. Verificare ----------

LEVEL=""; STAGE=""; LOG=""
verify() { # setează LEVEL, STAGE, LOG; întoarce 0 dacă trece poarta
  cp "$HERE/templates/LICENSE-package" "$PKG/LICENSE"   # licența pachetului o punem noi
  LOG="$WORK/manifest-$APP_ID.log"; STAGE="manifest_check"
  if ! python3 -I "$HERE/tools/manifest_check.py" "$PKG" > "$LOG" 2>&1; then
    return 1
  fi
  LOG="$WORK/lint-$APP_ID.log"; STAGE="package_linter"
  "$WORK/venv/bin/python" -I "$HERE/tools/lint_gate.py" "$WORK/package_linter/package_linter.py" "$PKG" > "$LOG" 2>&1
  local rc=$?
  [ "$rc" -ne 2 ] || infra "package_linter nu a produs un rezultat valid"
  [ "$rc" -eq 0 ] || return 1
  LOG="$WORK/check-$APP_ID.log"; STAGE="package_check"
  rm -f "$WORK/package_check/results_0.json"
  (cd "$WORK/package_check" && ./package_check.sh "$PKG") > "$LOG" 2>&1 || true
  # nivelul vine din rezumatul JSON scris de package_check; text-ul din log este doar plan B
  LEVEL="$(python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["level"])' "$WORK/package_check/results_0.json" 2>/dev/null || true)"
  [ -n "$LEVEL" ] || LEVEL="$(strip_ansi < "$LOG" | grep -oE 'Global level for this application: [0-9]+' | grep -oE '[0-9]+$' | tail -n1)"
  [ -n "$LEVEL" ] && [ "$LEVEL" -ge "$MIN_LEVEL" ]
}

# ---------- 3. Verificare + reparări ----------
attempt=0
while ! verify; do
  if [ "$STAGE" = "package_check" ] && [ -z "$LEVEL" ]; then
    # fără nivel = problemă de infrastructură (LXD etc.), nu a pachetului: nu consumăm reparări
    infra "package_check nu a produs un nivel: $(strip_ansi < "$LOG" | tail -n 2 | tr '\n' ' ' | head -c 160)"
  fi
  if [ "$attempt" -ge "$MAX_REPAIRS" ]; then
    result failed "$STAGE: nivel ${LEVEL:-n/a} < $MIN_LEVEL după $attempt reparări" "" "$LEVEL"; exit 0
  fi
  attempt=$((attempt + 1))
  export STAGE LOG_TAIL
  LOG_TAIL="$(strip_ansi < "$LOG" | tail -n 120)"
  python3 -I "$HERE/tools/render_template.py" "$HERE/templates/REPAIR.md" \
    APP_ID APP_NAME STAGE LOG_TAIL > "$WORK/repair-$APP_ID-$attempt.md"
  echo "[$APP_ID] reparare $attempt/$MAX_REPAIRS după eșec la $STAGE"
  claude_run "$WORK/repair-$APP_ID-$attempt.md" "$WORK/gen-$APP_ID.log"
  check_generated || exit 0
done

# ---------- 3b. Nota standard și CI de lint (controlate de pipeline, nu de model) ----------
python3 -I "$HERE/tools/add_notice.py" "$PKG" "$APP_NAME" "$LEVEL" "$APP_LICENSE" "$APP_UPSTREAM"
mkdir -p "$PKG/.github/workflows"
cp "$HERE/templates/app-lint.yml" "$PKG/.github/workflows/lint.yml"
cp "$HERE/tools/lint_gate.py" "$PKG/.github/lint_gate.py"

# ---------- 4. Predare către publicare (tools/publish.sh, job separat, fără Claude) ----------
# Aici NU se publică: procesul care a rulat modelul nu primește niciodată tokenul de publicare.
if [ "${DRY_RUN:-0}" = "1" ]; then result passed "DRY_RUN: nepublicat" "" "$LEVEL"; exit 0; fi
DEST="$OUT/pkg-$APP_ID"; rm -rf "$DEST"; mkdir -p "$DEST"
# numai fișiere obișnuite (fără legături simbolice, .git sau .github)
(cd "$PKG" && find . -type f -not -path './.git/*' -not -path './.github/*' -exec cp --parents -t "$DEST" {} +)
result ready "verificat; așteaptă publicarea" "" "$LEVEL"
mv "$OUT/result-$APP_ID.json" "$OUT/ready-$APP_ID.json"
