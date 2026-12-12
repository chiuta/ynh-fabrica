# Prima rulare reală, pas cu pas

Tot ce se putea verifica fără GitHub și fără LXD a fost verificat (teste, linter real, schema manifestului).
Ce urmează se poate confirma doar aici. Mergi în ordinea de mai jos și oprește-te la primul pas care eșuează.

## 1. Pregătire (o singură dată)

1. Creează un depozit public pentru fabrică (minute Actions gratuite) și o organizație separată pentru pachete.
2. `tools/bootstrap.sh ORG` (cu `DRY=1` vezi întâi planul).
3. `python3 tools/doctor.py OWNER/REPO`: toate liniile obligatorii trebuie să fie `[ok]`.
4. Pune în Anthropic Console o cheie API dedicată, cu limită de cheltuieli.

## 2. Coada de lucru

Rulează `refresh-queue.yml`. Așteptat: `queue/queue.json` și `STATUS.md` apar într-un commit.
Dacă ai erori 403/429 de la GitHub API, repornește mai târziu; scriptul are reîncercări, dar cota e limitată.

## 3. Test fără publicare

`package.yml`, cu `dry_run=1` și `only=<id al unei aplicații statice>`.

| Unde eșuează | Cauza probabilă |
|---|---|
| pasul `LXD pentru package_check` | `tools/setup_lxd.sh` (snap, btrfs, depozitul `yunohost`); vezi logul pasului |
| `claude: command not found` | instalarea `@anthropic-ai/claude-code` din workflow |
| `package_check nu a produs un nivel` | infrastructură LXD, nu pachetul; nu consumă reparări |
| `manifest_check` | Claude a inventat o resursă/cheie; se repară automat de maxim 2 ori |
| nivel < 4 după reparări | pachet slab; citește `work/check-ID.log` din artefact |

În dry-run nimic nu se publică și aplicația nu devine `passed`; se înregistrează doar costul.

## 4. Prima publicare reală

Rulează același job fără `dry_run`. Așteptat: depozitul `ORG/ID_ynh` apare, cu README-ul și `lint.yml`.
Instalează-l pe un server de test: vezi `docs/INSTALARE.md`.

## 5. Abia apoi automatizarea

Lasă cron-urile (`package.yml` miercuri, `update.yml` vineri). Urmărește `STATUS.md`: costul mediu per pachet
și rata de eșec îți arată dacă plafoanele (`MAX_PER_MONTH`, `MAX_MONTHLY_USD`) sunt potrivite.
