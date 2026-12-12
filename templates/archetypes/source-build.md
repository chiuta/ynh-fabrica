Arhetip: **compilare din sursă** (Go/Rust/C fără binare de release pentru Linux).
- Dacă compilarea la instalare este prea grea sau fragilă pe un server mic, scrie `FAILED.md` în loc să forțezi.
- Altfel: dependențe de build prin `apt`; pentru Go există resursa `go` (cu `version`); pentru Rust nu există resursă dedicată.
  Compilează în `install_dir`, apoi curăță; documentează timpul și memoria necesare (`integration.ram.build`).
