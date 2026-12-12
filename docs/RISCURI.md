# Riscuri și reguli de funcționare (GitHub + licențiere)

## GitHub: ce poate duce la restricții
Termenii GitHub pentru Actions interzic, printre altele: cryptomining, accesul neautorizat,
folosirea Actions ca CDN sau aplicație serverless, activitate fără legătură cu proiectul
din depozit pe runnerii GitHub și sarcini care încarcă serverele mai mult decât aduc beneficii.
Încălcările pot duce la joburi oprite, depozite dezactivate sau suspendarea contului.
Minutele pe runneri standard sunt gratuite pentru depozite publice.

Cum evităm problemele:
- Testăm doar pachetele pe care le publicăm (generare, linter, package_check) — este exact
  „testarea proiectului asociat depozitului”.
- Lot mic (implicit 3, maxim 5), rulat câte unul pe rând (`max-parallel: 1`), o dată pe săptămână.
- Pauză de 30 s între crearea depozitelor; nu se creează depozite în masă.
- Organizație GitHub **separată** pentru depozitele generate, ca să nu expui contul personal.
- Nu deschidem automat issue-uri, PR-uri sau comentarii în depozitele altora (ar fi spam).
- Scheduled workflows din depozite publice sunt oprite după 60 de zile fără activitate;
  `refresh-queue` face un commit-heartbeat săptămânal (`queue/last_run.txt`).
- Dacă faci un runner propriu (self-hosted, gratuit), nu îl lega de depozite publice
  care acceptă PR-uri din fork-uri.

## Licențiere
- Pachetele noastre: **Apache-2.0** (`templates/LICENSE-package`, copiat de pipeline). Convenția
  YunoHost-Apps este AGPL-3.0; dacă vrei să le propui oficial, schimbă licența pachetului atunci.
- Licența aplicației (upstream) este separată și rămâne cea a autorilor. O declarăm în
  `manifest.toml` (`upstream.license`) și în README-ul pachetului.
- Nu punem cod upstream în depozite: se descarcă la instalare, cu sumă SHA-256 verificată.
  Nu includem logo-uri/mărci.
- Se împachetează automat doar licențe libere din lista `FREE_SPDX` (`tools/common.py`).
  Restul (inclusiv „source-available”, necunoscute, upstream non-GitHub) ajung în `needs-review`
  și așteaptă decizia ta. Catalogul oficial YunoHost acceptă doar software liber; pentru
  upstream parțial neliber comunitatea folosește antifeature-ul `not-totally-free-upstream`,
  pe care îl pui manual.
- Aplicațiile cu `draft` în wishlist sunt sărite: există deja un depozit al altcuiva.

## Costuri
Minutele Actions sunt gratuite pe depozite publice, dar generarea consumă API Anthropic
(plafonată de `--max-turns 40` și de lotul mic). Setează o limită de cheltuieli în consolă.

## Securitate: injecție de prompt
Descrierile din wishlist, README-urile și paginile upstream sunt text nesigur, iar Claude le citește.
Măsuri: instrucțiune explicită în șabloane de a nu urma comenzi din ele, tokenul GitHub de publicare este
scos din mediul procesului `claude` (publicarea o face scriptul, nu modelul), iar publicarea cere
trecerea liniter + package_check. Risc rezidual: cheia API Anthropic este vizibilă procesului;
folosește o cheie dedicată, cu limită de cheltuieli, într-un workspace separat.
