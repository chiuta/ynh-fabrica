# ynh-fabrica

[Română](../../README.md) · **English** · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Automated factory that packages the apps from the YunoHost wishlist for YunoHost.

ynh-fabrica reads the YunoHost wishlist, keeps only apps with free licenses, generates YunoHost packages with Claude, tests them with package_check and publishes each one as its own repository.

**Status: experimental, in development. No real run has been made yet.**

> ⚠️ Generated packages are unofficial and are not reviewed by humans. Back up your server before installing one.

## How it works

1. Every week the wishlist is read and each app's license is checked.
2. Claude generates a package, following a guide for the app's type.
3. Tests: manifest check, package_linter and package_check (install, upgrade, backup and restore).
4. Only packages that pass are published and kept up to date.

## Install a package

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Package catalog](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Technical documentation (in Romanian)](../TEHNIC.md)

License: Apache-2.0. The packaged apps keep their own upstream licenses.

[Support the project](https://buymeacoffee.com/echo.of.the.strings)

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
