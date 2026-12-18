# ynh-fabrica

**Română** · [English](docs/lang/README.en.md) · [Français](docs/lang/README.fr.md) · [Italiano](docs/lang/README.it.md) · [Español](docs/lang/README.es.md) · [Português](docs/lang/README.pt.md) · [Deutsch](docs/lang/README.de.md) · [Magyar](docs/lang/README.hu.md) · [Romani](docs/lang/README.rmy.md) · [Українська](docs/lang/README.uk.md) · [Türkçe](docs/lang/README.tr.md) · [Qırımtatarca](docs/lang/README.crh.md) · [Русский](docs/lang/README.ru.md) · [Српски](docs/lang/README.sr.md) · [Slovenčina](docs/lang/README.sk.md) · [Български](docs/lang/README.bg.md) · [Hrvatski](docs/lang/README.hr.md) · [Ελληνικά](docs/lang/README.el.md) · [ייִדיש](docs/lang/README.yi.md) · [Čeština](docs/lang/README.cs.md) · [Polski](docs/lang/README.pl.md) · [Հայերեն](docs/lang/README.hy.md) · [Русиньскый](docs/lang/README.rue.md) · [Shqip](docs/lang/README.sq.md) · [Македонски](docs/lang/README.mk.md) · [Esperanto](docs/lang/README.eo.md) · [Latina](docs/lang/README.la.md)

> Fabrică automată care împachetează pentru YunoHost aplicațiile din lista de dorințe (wishlist) YunoHost.

ynh-fabrica citește wishlist-ul YunoHost, păstrează doar aplicațiile cu licențe libere, generează pachete YunoHost cu Claude, le testează cu package_check și publică fiecare pachet în propriul depozit.

**Stare: experimentală, în dezvoltare. Nu s-a făcut încă nicio rulare reală.**

> ⚠️ Pachetele generate sunt neoficiale și nu sunt revizuite de oameni. Fă o copie de siguranță a serverului înainte de instalare.

## Cum funcționează

1. În fiecare săptămână se citește wishlist-ul și se verifică licența fiecărei aplicații.
2. Claude generează un pachet, după un ghid potrivit tipului aplicației.
3. Teste: verificarea manifestului, package_linter și package_check (instalare, upgrade, backup și restaurare).
4. Se publică și se țin la zi doar pachetele care trec testele.

## Instalarea unui pachet

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Catalogul pachetelor](https://chiuta.ro/ynh-fabrica/catalog/)
- [Documentația tehnică (în română)](docs/TEHNIC.md)

Licență: Apache-2.0. Aplicațiile împachetate își păstrează licențele originale.

[Sprijină proiectul](https://buymeacoffee.com/echo.of.the.strings)

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)

## Calitate și securitate

Raportarea vulnerabilităților: [SECURITY.md](SECURITY.md) (alexio@trom.tf). Actualizări automate pentru GitHub Actions: Dependabot. Verificările rulează în fluxurile de lucru din `.github/workflows/` (ci, package, review); nu au fost rulate local în această trecere.
