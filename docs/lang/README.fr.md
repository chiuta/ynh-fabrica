# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · **Français** · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Usine automatisée qui empaquette pour YunoHost les applications de la liste de souhaits (wishlist) YunoHost.

ynh-fabrica lit la wishlist de YunoHost, ne garde que les applications sous licence libre, génère des paquets YunoHost avec Claude, les teste avec package_check et publie chacun dans son propre dépôt.

**État : expérimental, en développement. Aucune exécution réelle n'a encore eu lieu.**

> ⚠️ Les paquets générés sont non officiels et n'ont pas été relus par des humains. Sauvegardez votre serveur avant d'en installer un.

## Fonctionnement

1. Chaque semaine, la wishlist est lue et la licence de chaque application est vérifiée.
2. Claude génère un paquet en suivant un guide adapté au type d'application.
3. Tests : vérification du manifeste, package_linter et package_check (installation, mise à jour, sauvegarde et restauration).
4. Seuls les paquets qui réussissent les tests sont publiés et tenus à jour.

## Installer un paquet

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Catalogue des paquets](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Documentation technique (en roumain)](../TEHNIC.md)

Licence : Apache-2.0. Les applications empaquetées conservent leurs licences d'origine.

[Soutenir le projet](https://buymeacoffee.com/echo.of.the.strings)

_Cette traduction est assistée par machine et n'a pas été relue par des locuteurs natifs._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
