# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · **Македонски** · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Автоматска фабрика што пакува за YunoHost апликации од списокот на желби (wishlist) на YunoHost.

ynh-fabrica го чита wishlist на YunoHost, задржува само апликации со слободни лиценци, генерира YunoHost пакети со Claude, ги тестира со package_check и секој го објавува во посебно складиште.

**Состојба: експериментално, во развој. Сè уште нема направено вистинско извршување.**

> ⚠️ Генерираните пакети не се официјални и луѓе не ги прегледуваат. Направете резервна копија на серверот пред да инсталирате.

## Како работи

1. Секоја недела се чита wishlist и се проверува лиценцата на секоја апликација.
2. Claude генерира пакет според упатство што одговара на видот апликација.
3. Тестови: проверка на манифестот, package_linter и package_check (инсталација, надградба, резервна копија и враќање).
4. Се објавуваат и одржуваат ажурни само пакетите што ќе ги поминат тестовите.

## Инсталирање на пакет

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Каталог на пакети](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Техничка документација (на романски)](../TEHNIC.md)

Лиценца: Apache-2.0. Спакуваните апликации ги задржуваат своите изворни лиценци.

[Поддржете го проектот](https://buymeacoffee.com/echo.of.the.strings)

_Овој превод е машински потпомогнат и не е проверен од мајчин говорители._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
