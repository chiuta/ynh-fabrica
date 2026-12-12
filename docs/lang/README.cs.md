# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · **Čeština** · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Automatická továrna, která balí pro YunoHost aplikace ze seznamu přání (wishlist) YunoHostu.

ynh-fabrica čte wishlist YunoHostu, ponechává jen aplikace se svobodnými licencemi, generuje balíčky YunoHost pomocí Claude, testuje je nástrojem package_check a každý zveřejní ve vlastním repozitáři.

**Stav: experimentální, ve vývoji. Zatím nebylo provedeno žádné skutečné spuštění.**

> ⚠️ Vygenerované balíčky jsou neoficiální a lidé je nekontrolují. Před instalací zálohujte server.

## Jak to funguje

1. Každý týden se načte wishlist a zkontroluje se licence každé aplikace.
2. Claude vygeneruje balíček podle návodu odpovídajícího typu aplikace.
3. Testy: kontrola manifestu, package_linter a package_check (instalace, aktualizace, záloha a obnova).
4. Zveřejňují se a aktualizují jen balíčky, které testy projdou.

## Instalace balíčku

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Katalog balíčků](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Technická dokumentace (v rumunštině)](../TEHNIC.md)

Licence: Apache-2.0. Zabalené aplikace si ponechávají vlastní původní licence.

[Podpořte projekt](https://buymeacoffee.com/echo.of.the.strings)

_Tento překlad je strojově podpořený a nekontrolovali ho rodilí mluvčí._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
