Arhetip: **site static** (HTML/JS fără backend). Cel mai simplu caz.
- Sursa: arhiva de release cu fișierele deja construite (dist/web). Nu rula build la instalare.
- Servește fișierele direct din `install_dir` prin nginx; fără bază de date, fără serviciu systemd.
- Permisiune principală publică sau cu SSO, conform aplicației; `install_dir` doar cu drept de citire pentru nginx.
- Verifică în docs numele helperilor și al resurselor înainte să le folosești.
