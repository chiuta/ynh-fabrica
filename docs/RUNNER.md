# Runner propriu (opțional)

Joburile grele (`build` din `package.yml` și `update` din `update.yml`) rulează implicit pe `ubuntu-26.04`
(runner GitHub). Dacă vrei să le muți pe un server al tău, setează variabila de depozit `RUNNER` la eticheta
runnerului (de ex. `ynh-runner`). Runnerii self-hosted sunt gratuiți.

Cerințe: Linux amd64, LXD/Incus funcțional (cerut de `package_check`), `git`, `python3`, Node.js (cel mai recent),
`jq`, `gh`. Instalarea runnerului: Settings → Actions → Runners → New self-hosted runner (GitHub oferă comenzile).

Securitate (important):
- Un runner self-hosted pe un depozit **public** execută cod din workflow-uri. Nu accepta PR-uri din fork-uri
  în acest depozit (Settings → Actions → „Require approval for all outside collaborators”).
- Rulează runnerul sub un utilizator fără drepturi pe restul serverului, preferabil într-o mașină virtuală dedicată.
- Pachetele generate rulează în containere LXD de test, dar sunt cod generat de model: nu le testa pe serverul de producție.

Pentru un runner propriu urmează pașii din README-ul `package_check` (LXD sau Incus, grup, btrfs, imaginile YunoHost).
`tools/setup_lxd.sh` este doar pentru runnere efemere: oprește Docker și modifică iptables, de aceea refuză să ruleze fără `CI=true` sau `--yes`.
