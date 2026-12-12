# Instalarea unui pachet din fabrică

Pachetele sunt generate automat și testate cu `package_check`, dar **nu sunt revizuite de oameni** și nu fac parte
din catalogul oficial YunoHost. Tratează-le ca pe aplicații experimentale.

## Înainte

1. Fă o copie de siguranță a serverului sau măcar o instantanee a mașinii virtuale.
2. Citește `README.md` din depozitul pachetului: notița din el spune nivelul obținut la `package_check`
   (nivel 4 = instalare, upgrade, backup/restore trec; nivelul 5 nu e posibil în afara catalogului oficial).
3. Verifică licența upstream, pachetul în sine este sub Apache-2.0.

## Instalare

Din linia de comandă (URL-ul este în catalogul fabricii, `docs/catalog/index.html`, sau este `https://github.com/ORG/ID_ynh`):

    sudo yunohost app install https://github.com/ORG/ID_ynh

Din interfața web: Aplicații, Instalează, „Instalează o aplicație personalizată” (câmpul pentru URL).
YunoHost avertizează că aplicația nu este în catalogul oficial; mesajul este normal.

## Dacă ceva nu merge

Deschide o problemă în depozitul pachetului. Pachetul este un depozit obișnuit: îl poți corecta manual.
Dacă îl modifici, ține cont că `update.yml` poate propune ulterior o actualizare automată peste el.
