Arhetip: **binar nativ** (Go/Rust/C) cu artefact de release pentru Linux.
- Sursa: arhiva de release per arhitectură (amd64, plus arm64 dacă există) cu `sha256` real pentru fiecare.
  Pentru un binar singur (fără arhivă) folosește `format = "whatever"` și `extract = false` în `[resources.sources.main]`.
- Serviciu systemd, port rezervat prin resursa `ports`, nginx ca reverse proxy.
- Date în `data_dir`, configurare generată din `conf/`, utilizator de sistem dedicat.
- Dacă aplicația are nevoie de bază de date: SQLite ca fișier în `data_dir` este de preferat; altfel resursa `database`
  (doar `mysql` sau `postgresql`).
