# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · **Shqip** · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Fabrikë automatike që paketon për YunoHost aplikacionet e listës së dëshirave (wishlist) të YunoHost.

ynh-fabrica lexon wishlist-in e YunoHost, mban vetëm aplikacionet me licenca të lira, gjeneron paketa YunoHost me Claude, i provon me package_check dhe e publikon secilën në depon e vet.

**Gjendja: eksperimentale, në zhvillim. Ende nuk është bërë asnjë ekzekutim i vërtetë.**

> ⚠️ Paketat e gjeneruara janë jozyrtare dhe nuk shqyrtohen nga njerëz. Bëni kopje rezervë të serverit përpara se të instaloni një.

## Si funksionon

1. Çdo javë lexohet wishlist-i dhe kontrollohet licenca e çdo aplikacioni.
2. Claude gjeneron një paketë, duke ndjekur një udhëzues që i përshtatet llojit të aplikacionit.
3. Prova: kontrolli i manifestit, package_linter dhe package_check (instalim, përditësim, kopje rezervë dhe rikthim).
4. Publikohen dhe mbahen të përditësuara vetëm paketat që kalojnë provat.

## Instalimi i një pakete

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Katalogu i paketave](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Dokumentacioni teknik (në rumanisht)](../TEHNIC.md)

Licenca: Apache-2.0. Aplikacionet e paketuara ruajnë licencat e tyre origjinale.

[Mbështetni projektin](https://buymeacoffee.com/echo.of.the.strings)

_Ky përkthim është i ndihmuar nga makina dhe nuk është shqyrtuar nga folës amtarë._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
