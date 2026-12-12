# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · **Magyar** · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Automatikus gyár, amely a YunoHost kívánságlistáján (wishlist) szereplő alkalmazásokat csomagolja be YunoHosthoz.

Az ynh-fabrica beolvassa a YunoHost wishlistjét, csak a szabad licencű alkalmazásokat tartja meg, Claude-dal YunoHost-csomagokat generál, package_checkkel teszteli őket, és mindegyiket külön tárolóban teszi közzé.

**Állapot: kísérleti, fejlesztés alatt. Valódi futtatás még nem történt.**

> ⚠️ A generált csomagok nem hivatalosak, és emberek nem ellenőrizték őket. Telepítés előtt készíts biztonsági mentést a szerverről.

## Hogyan működik

1. Minden héten beolvassuk a wishlistet, és ellenőrizzük az egyes alkalmazások licencét.
2. Claude csomagot generál az alkalmazás típusához illő útmutató alapján.
3. Tesztek: manifest-ellenőrzés, package_linter és package_check (telepítés, frissítés, mentés és visszaállítás).
4. Csak a teszteken átjutó csomagokat tesszük közzé és tartjuk naprakészen.

## Csomag telepítése

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Csomagkatalógus](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Műszaki dokumentáció (románul)](../TEHNIC.md)

Licenc: Apache-2.0. A becsomagolt alkalmazások megtartják eredeti licencüket.

[Támogasd a projektet](https://buymeacoffee.com/echo.of.the.strings)

_Ez a fordítás gépi segítséggel készült, anyanyelvi beszélők nem ellenőrizték._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
