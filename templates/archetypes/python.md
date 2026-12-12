Arhetip: **aplicație Python**.
- Nu există resursă `python`: dependențele de sistem (python3, python3-venv, biblioteci de build) vin din resursa `apt`.
- Mediu virtual în `install_dir`, dependențe instalate din `requirements`/`pyproject` fixate la versiunea de release.
- Serviciu systemd (gunicorn/uvicorn sau comanda oficială), nginx ca reverse proxy, port prin resursa `ports`.
- Bază de date prin resursa `database` dacă e nevoie; datele în `data_dir`.
- La upgrade recreează mediul virtual doar dacă dependențele s-au schimbat.
