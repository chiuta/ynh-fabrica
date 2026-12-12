# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · **Español** · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Fábrica automática que empaqueta para YunoHost las aplicaciones de la lista de deseos (wishlist) de YunoHost.

ynh-fabrica lee la wishlist de YunoHost, conserva solo las aplicaciones con licencias libres, genera paquetes de YunoHost con Claude, los prueba con package_check y publica cada uno en su propio repositorio.

**Estado: experimental, en desarrollo. Todavía no se ha hecho ninguna ejecución real.**

> ⚠️ Los paquetes generados no son oficiales y no los revisan personas. Haz una copia de seguridad del servidor antes de instalar uno.

## Cómo funciona

1. Cada semana se lee la wishlist y se comprueba la licencia de cada aplicación.
2. Claude genera un paquete siguiendo una guía adecuada al tipo de aplicación.
3. Pruebas: comprobación del manifiesto, package_linter y package_check (instalación, actualización, copia de seguridad y restauración).
4. Solo se publican y se mantienen al día los paquetes que superan las pruebas.

## Instalar un paquete

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Catálogo de paquetes](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Documentación técnica (en rumano)](../TEHNIC.md)

Licencia: Apache-2.0. Las aplicaciones empaquetadas conservan sus licencias originales.

[Apoya el proyecto](https://buymeacoffee.com/echo.of.the.strings)

_Esta traducción es asistida por máquina y no ha sido revisada por hablantes nativos._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
