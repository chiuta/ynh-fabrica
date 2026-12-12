Convenții YunoHost de respectat în orice pachet (verifică numele exacte în documentația curentă
și în example_ynh, nu te baza pe memorie):
- Utilizator de sistem dedicat, fără drepturi de root la rulare; scrie doar în `install_dir` și `data_dir`
  (configurarea și datele utilizatorului în `data_dir`, ca upgrade-ul să nu le piardă).
- Porturi prin resursa `ports`, niciodată fixe în cod. Logurile prin journald sau sub `/var/log/$app`.
- Autentificare: integrează SSO/LDAP YunoHost dacă aplicația o suportă; altfel setează `permissions.main`
  corect (vizitatori vs utilizatori) și documentează limitările în `doc/POST_INSTALL.md`.
- `scripts/backup` și `scripts/restore` complete (instalare, date, baza de date, configurare); `package_check`
  le testează. `scripts/upgrade` trebuie să păstreze datele și să ruleze migrările upstream.
- `scripts/change_url` doar dacă aplicația își poate schimba domeniul/calea; nu exclude teste din `tests.toml`
  ca să treacă.
- `[integration]` din manifest cu valori realiste (`yunohost`, `helpers_version`, `architectures`, `ram`, `disk`,
  `ldap`, `sso`), `multi_instance` doar dacă aplicația chiar o suportă. Resurse disponibile în manifest: `apt`,
  `data_dir`, `database`, `install_dir`, `permissions`, `ports`, `sources`, `system_user`, `nodejs`, `ruby`, `go`,
  `composer`; nu inventa altele. Cheile `upstream` acceptate: `license`, `license_url`, `website`, `demo`,
  `admindoc`, `userdoc`, `code`, `fund`, `cpe`.
- Declară în `[antifeatures]` ce se aplică (de ex. `not-totally-free-upstream`, `tracking`, `ads`), conform listei din
  documentație; sintaxa este o cheie per antifeature cu un text tradus, de ex. `not-totally-free-upstream.en = "..."`.
- Note importante pentru utilizator în `doc/PRE_INSTALL.md` / `doc/POST_INSTALL.md`.
- Dacă licența upstream (${APP_LICENSE}) nu este liberă și a fost aprobată manual, declară neapărat antifeature-ul
  `not-totally-free-upstream` în `[antifeatures]`.
