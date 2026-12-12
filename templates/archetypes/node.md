Arhetip: **aplicație Node.js/JS**.
- Folosește resursa `nodejs` (cu `version`) pentru versiunea cerută de upstream; nu instala Node global manual.
- Preferă artefactul de release deja construit; dacă trebuie build la instalare, fă-l cu `npm ci` și curăță cache-ul.
- Serviciu systemd, nginx reverse proxy, port prin resursa `ports`; datele în `data_dir`.
- Dacă build-ul consumă multă memorie, documentează cerința în `doc/PRE_INSTALL.md`.
