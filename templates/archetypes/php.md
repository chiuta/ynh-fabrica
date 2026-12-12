Arhetip: **aplicație PHP**.
- Nu există o resursă `php` în manifest: versiunea PHP și extensiile vin din resursa `apt` (pachete `php<versiune>-*`),
  iar pool-ul PHP-FPM dedicat se configurează cu helperii YunoHost din scripturi (verifică în documentație).
- Bază de date prin resursa `database` (tipurile acceptate sunt doar `mysql` și `postgresql`) dacă aplicația o cere.
- Dacă folosește Composer, declară resursa `composer` (cu `version`) și rulează `composer install --no-dev` la
  instalare/upgrade; nu pune `vendor/` în pachet.
- Păstrează configurarea și datele în `data_dir`, nu în `install_dir`, ca upgrade-ul să nu le piardă.
