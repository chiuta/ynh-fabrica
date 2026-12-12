# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · **Esperanto** · [Latina](README.la.md)

> Aŭtomata fabriko, kiu pakas por YunoHost la aplikaĵojn de la dezirlisto (wishlist) de YunoHost.

ynh-fabrica legas la wishlist de YunoHost, retenas nur aplikaĵojn kun liberaj licencoj, generas YunoHost-pakaĵojn per Claude, testas ilin per package_check kaj publikigas ĉiun en propra deponejo.

**Stato: eksperimenta, en evoluigo. Ankoraŭ ne okazis vera lanĉo.**

> ⚠️ La generitaj pakaĵoj estas neoficialaj kaj ne estas kontrolataj de homoj. Faru savkopion de via servilo antaŭ ol instali unu.

## Kiel ĝi funkcias

1. Ĉiusemajne oni legas la wishlist kaj kontrolas la licencon de ĉiu aplikaĵo.
2. Claude generas pakaĵon laŭ gvidilo taŭga por la tipo de la aplikaĵo.
3. Testoj: kontrolo de la manifesto, package_linter kaj package_check (instalado, ĝisdatigo, savkopio kaj restaŭro).
4. Nur pakaĵoj, kiuj trapasas la testojn, estas publikigataj kaj tenataj ĝisdataj.

## Instali pakaĵon

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Katalogo de pakaĵoj](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Teknika dokumentaro (en la rumana)](../TEHNIC.md)

Licenco: Apache-2.0. La pakitaj aplikaĵoj konservas siajn originajn licencojn.

[Subtenu la projekton](https://buymeacoffee.com/echo.of.the.strings)

_Ĉi tiu traduko estas maŝine helpata kaj ne estis kontrolita de denaskaj parolantoj._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
