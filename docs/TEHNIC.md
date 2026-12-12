# ynh-fabrica

Fabrică automată pe GitHub care împachetează pentru YunoHost aplicațiile din
[wishlist](https://apps.yunohost.org/wishlist) și publică fiecare pachet ca depozit `APP_ynh`.
Se instalează apoi cu:

```
yunohost app install https://github.com/ORGANIZAȚIA-TA/APP_ynh
```

## Fluxul
1. `refresh-queue` (săptămânal): citește `wishlist.toml` din YunoHost/apps, detectează licența
   upstream și completează `queue/queue.json` + `STATUS.md`.
2. `package` (săptămânal sau manual): alege un lot mic → generează pachetul cu Claude Code →
   `package_linter` → `package_check` (LXD) → publică depozitul doar dacă ambele trec.
3. `record`: scrie rezultatele în coadă și actualizează `STATUS.md`.

## De la simplu la complex
- `classify.py` împarte aplicațiile pe arhetip și complexitate: site static (1) → binar nativ (2) →
  PHP (3) → Python (4) → Node (5) → compilare din sursă (6) → altele (7). Cele doar-Docker (9) merg în `needs-review`.
- `pick_next.py` alege mereu cele mai simple primele; plafon lunar (`MAX_PER_MONTH`, implicit 20).
- Fiecare arhetip are un ghid în `templates/archetypes/`.
- Poarta de calitate: publicăm doar dacă `package_check` dă nivel ≥ `MIN_LEVEL` (implicit 4: instalabil în
  toate scenariile, upgrade, backup/restore). Nivelul 5 nu se poate atinge: `package_linter` dă mereu eroarea
  `AppCatalog.state_is_working` aplicațiilor din afara catalogului oficial, deci linterul se verifică separat
  (`tools/lint_gate.py`: orice eroare în afara `AppCatalog.*` blochează publicarea).
  Înaintea lor rulează `tools/manifest_check.py` (secunde, fără LXD): respinge resurse inexistente în schema
  oficială, tipuri de bază de date neacceptate și sha256 inventate, ca să nu pierdem minute de LXD pe greșeli banale.
  `python3 tools/doctor.py OWNER/REPO` verifică local că secretele, variabilele și vizibilitatea depozitului sunt la locul lor.
  La eșec, Claude primește logul și repară de maxim 2 ori (`MAX_REPAIRS`).
- Mod `update`: `update.yml` (vineri) ia pachetele marcate `outdated`, clonează depozitul pachetului, Claude ridică
  versiunea și sumele SHA-256 după changelog, apoi trece prin aceeași poartă de calitate și face push direct în `main`.
  Dacă nu se poate face onest, scrie `FAILED.md`: pachetul publicat rămâne neatins și nu se reîncearcă 30 de zile.
  Actualizările nu consumă plafonul lunar de pachete noi.
- Forje suportate pentru upstream: GitHub, GitLab (gitlab.com, framagit.org, salsa.debian.org etc.; gazdele necunoscute
  se detectează automat) și Gitea/Forgejo (Codeberg). Licența pentru Gitea/Forgejo este detectată euristic din fișierul
  LICENSE (marcat în `license_note`), iar generarea verifică din nou licența reală. Tokenul GitHub se trimite doar către
  api.github.com. Gazdele fără API suportat (sr.ht, Fossil etc.) ajung în `needs-review`.
- `templates/COMMON.md` impune convențiile YunoHost (SSO/LDAP, backup/restore, upgrade, porturi, antifeatures).
- Decizii manuale din telefon: workflow-ul `review.yml` (list / approve / reject / retry) mută aplicațiile din
  `needs-review`; ce ai decis manual nu mai e atins de sincronizare. Aprobarea unei licențe nelibere pune
  automat antifeature-ul `not-totally-free-upstream`.
- Fiecare pachet primește de la pipeline o notă standard în README (neoficial, generat automat, nivel, licențe)
  și un workflow `lint.yml` (package_linter la push/PR). Modelul nu poate omite nota.
- Costuri: fiecare apel Claude are plafon propriu (`MAX_BUDGET_USD`, implicit 2 USD, aplicat de CLI prin
  `--max-budget-usd`), iar costurile reale se adună în `queue/spend.json`. La atingerea `MAX_MONTHLY_USD` (implicit 30)
  nu se mai pornește nimic în luna respectivă. STATUS.md arată cheltuiala lunii, costul mediu per pachet și cauzele
  frecvente de eșec. Toate se pot seta ca variabile de depozit.
- Punere în funcțiune: `tools/bootstrap.sh ORGANIZAȚIE` (`DRY=1` doar afișează comenzile).
- Teste: `python -m unittest discover -s tests -t .`; `ci.yml` rulează și shellcheck.
- `check_updates.py` marchează pachetele cu release upstream mai nou; `render_catalog.py` generează
  catalogul public `docs/catalog/index.html` (pagina de prezentare este `docs/index.html`, generată de `tools/build_site.py`; activează GitHub Pages pe `main`, folderul `/docs`).

## Configurare (o singură dată)
1. Creează o organizație GitHub pentru pachete și un depozit public `ynh-fabrica` cu acest conținut.
2. Variabilă de depozit `FABRICA_ORG` = numele organizației.
3. Secrete: `ANTHROPIC_API_KEY`, `FABRICA_TOKEN` (drept de creare depozite în organizație și de scriere a workflow-urilor:
   `repo` + `workflow` pentru token clasic, „Workflows: write” pentru cel fine-grained; fără el, push-ul pachetelor eșuează).
4. Rulează manual `refresh-queue`, apoi `package` cu `dry_run=1` și `only=<id>` pe o aplicație simplă.

## De verificat la prima rulare reală
Nu am putut testa aici (necesită runner GitHub cu LXD). Verificat în sursă: eticheta `ubuntu-26.04` există (iar `ubuntu-latest` indică spre ea), imaginea are Node 24, Python, jq și `gh`; nu are LXD. Neverificat:
pașii din `tools/setup_lxd.sh` (LXD prin snap, btrfs în fișier-buclă, oprirea Docker, depozitul `yunohost`),
și că `package_check` scrie rezumatul `results_0.json` cu cheia `level` (verificat în sursa lui; nu pe un rulaj real). Ajustează `tools/build_one.sh` după primul log.
Modul `update` a fost testat doar cu depozit local și unelte simulate (nu pe GitHub real).

Runner propriu opțional: `docs/RUNNER.md`, `docs/INSTALARE.md` (ghid pentru utilizatorii pachetelor) (variabila `RUNNER`).

README-urile în 27 de limbi și pagina de prezentare se generează din `tools/site_strings.py`: `python3 tools/build_site.py`.

Vezi `docs/RISCURI.md` pentru regulile GitHub și licențiere. Licență: Apache-2.0.

Primul test real: `docs/PRIMA-RULARE.md`.
