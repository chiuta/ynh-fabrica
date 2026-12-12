# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · **Српски** · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Аутоматска фабрика која пакује за YunoHost апликације са листе жеља (wishlist) YunoHost-а.

ynh-fabrica чита wishlist YunoHost-а, задржава само апликације са слободним лиценцама, генерише YunoHost пакете помоћу Claude-а, проверава их преко package_check и објављује сваки у засебном репозиторијуму.

**Стање: експериментално, у развоју. Прво право покретање још није обављено.**

> ⚠️ Генерисани пакети нису званични и људи их не прегледају. Направите резервну копију сервера пре инсталације.

## Како ради

1. Сваке недеље чита се wishlist и проверава лиценца сваке апликације.
2. Claude генерише пакет према упутству које одговара врсти апликације.
3. Провере: манифест, package_linter и package_check (инсталација, надоградња, резервна копија и враћање).
4. Објављују се и ажурирају само пакети који прођу провере.

## Инсталација пакета

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Каталог пакета](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Техничка документација (на румунском)](../TEHNIC.md)

Лиценца: Apache-2.0. Упаковане апликације задржавају своје изворне лиценце.

[Подржите пројекат](https://buymeacoffee.com/echo.of.the.strings)

_Овај превод је машински потпомогнут и није га проверио ниједан изворни говорник._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
