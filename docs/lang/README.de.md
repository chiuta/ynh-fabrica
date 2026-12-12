# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · **Deutsch** · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Automatische Fabrik, die die Apps der YunoHost-Wunschliste (Wishlist) für YunoHost paketiert.

ynh-fabrica liest die YunoHost-Wishlist, behält nur Apps mit freien Lizenzen, erzeugt mit Claude YunoHost-Pakete, testet sie mit package_check und veröffentlicht jedes Paket in einem eigenen Repository.

**Status: experimentell, in Entwicklung. Es gab noch keinen echten Lauf.**

> ⚠️ Die erzeugten Pakete sind inoffiziell und werden nicht von Menschen geprüft. Sichere deinen Server, bevor du eines installierst.

## So funktioniert es

1. Jede Woche wird die Wishlist gelesen und die Lizenz jeder App geprüft.
2. Claude erzeugt ein Paket nach einer Anleitung, die zum App-Typ passt.
3. Tests: Manifest-Prüfung, package_linter und package_check (Installation, Upgrade, Backup und Wiederherstellung).
4. Nur Pakete, die die Tests bestehen, werden veröffentlicht und aktuell gehalten.

## Ein Paket installieren

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Paketkatalog](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Technische Dokumentation (auf Rumänisch)](../TEHNIC.md)

Lizenz: Apache-2.0. Die paketierten Apps behalten ihre eigenen Original-Lizenzen.

[Das Projekt unterstützen](https://buymeacoffee.com/echo.of.the.strings)

_Diese Übersetzung ist maschinell unterstützt und wurde nicht von Muttersprachlern geprüft._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
