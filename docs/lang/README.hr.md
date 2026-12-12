# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · **Hrvatski** · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Automatska tvornica koja pakira za YunoHost aplikacije s popisa želja (wishlist) YunoHosta.

ynh-fabrica čita wishlist YunoHosta, zadržava samo aplikacije sa slobodnim licencijama, generira YunoHost pakete pomoću Claudea, testira ih alatom package_check i svaki objavljuje u zasebnom repozitoriju.

**Stanje: eksperimentalno, u razvoju. Još nije obavljeno nijedno stvarno pokretanje.**

> ⚠️ Generirani paketi nisu službeni i ljudi ih ne pregledavaju. Prije instalacije napravite sigurnosnu kopiju poslužitelja.

## Kako radi

1. Svaki se tjedan čita wishlist i provjerava licencija svake aplikacije.
2. Claude generira paket prema uputama koje odgovaraju vrsti aplikacije.
3. Testovi: provjera manifesta, package_linter i package_check (instalacija, nadogradnja, sigurnosna kopija i vraćanje).
4. Objavljuju se i održavaju ažurnima samo paketi koji prođu testove.

## Instalacija paketa

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Katalog paketa](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Tehnička dokumentacija (na rumunjskom)](../TEHNIC.md)

Licencija: Apache-2.0. Zapakirane aplikacije zadržavaju svoje izvorne licencije.

[Podržite projekt](https://buymeacoffee.com/echo.of.the.strings)

_Ovaj je prijevod strojno potpomognut i nisu ga provjerili izvorni govornici._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
