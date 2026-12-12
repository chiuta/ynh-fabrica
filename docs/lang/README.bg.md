# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · **Български** · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Автоматична фабрика, която пакетира за YunoHost приложенията от списъка с желания (wishlist) на YunoHost.

ynh-fabrica чете wishlist на YunoHost, оставя само приложения със свободни лицензи, генерира YunoHost пакети с Claude, тества ги с package_check и публикува всеки в отделно хранилище.

**Състояние: експериментално, в разработка. Все още не е правено истинско изпълнение.**

> ⚠️ Генерираните пакети са неофициални и не се преглеждат от хора. Направете резервно копие на сървъра преди инсталиране.

## Как работи

1. Всяка седмица се чете wishlist и се проверява лицензът на всяко приложение.
2. Claude генерира пакет по ръководство, подходящо за типа приложение.
3. Тестове: проверка на манифеста, package_linter и package_check (инсталиране, надграждане, резервно копие и възстановяване).
4. Публикуват се и се поддържат актуални само пакетите, които минат тестовете.

## Инсталиране на пакет

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Каталог на пакетите](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Техническа документация (на румънски)](../TEHNIC.md)

Лиценз: Apache-2.0. Пакетираните приложения запазват собствените си лицензи.

[Подкрепете проекта](https://buymeacoffee.com/echo.of.the.strings)

_Този превод е машинно подпомогнат и не е проверен от носители на езика._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
