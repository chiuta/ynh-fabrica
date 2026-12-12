# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · **Slovenčina** · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Automatická továreň, ktorá balí pre YunoHost aplikácie zo zoznamu želaní (wishlist) YunoHost.

ynh-fabrica číta wishlist YunoHost, ponecháva len aplikácie so slobodnými licenciami, generuje balíky YunoHost pomocou Claude, testuje ich cez package_check a každý zverejní vo vlastnom repozitári.

**Stav: experimentálny, vo vývoji. Zatiaľ nebolo uskutočnené žiadne skutočné spustenie.**

> ⚠️ Vygenerované balíky sú neoficiálne a ľudia ich nekontrolujú. Pred inštaláciou zálohujte server.

## Ako to funguje

1. Každý týždeň sa načíta wishlist a skontroluje sa licencia každej aplikácie.
2. Claude vygeneruje balík podľa návodu zodpovedajúceho typu aplikácie.
3. Testy: kontrola manifestu, package_linter a package_check (inštalácia, aktualizácia, záloha a obnova).
4. Zverejňujú sa a aktualizujú len balíky, ktoré prejdú testami.

## Inštalácia balíka

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Katalóg balíkov](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Technická dokumentácia (v rumunčine)](../TEHNIC.md)

Licencia: Apache-2.0. Zabalené aplikácie si ponechávajú vlastné pôvodné licencie.

[Podporte projekt](https://buymeacoffee.com/echo.of.the.strings)

_Tento preklad je strojovo podporený a nekontrolovali ho rodení hovoriaci._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
