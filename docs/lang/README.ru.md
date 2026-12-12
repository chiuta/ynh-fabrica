# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · **Русский** · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Автоматическая фабрика, которая упаковывает для YunoHost приложения из списка пожеланий (wishlist) YunoHost.

ynh-fabrica читает wishlist YunoHost, оставляет только приложения со свободными лицензиями, генерирует пакеты YunoHost с помощью Claude, проверяет их через package_check и публикует каждый в отдельном репозитории.

**Статус: экспериментальный, в разработке. Реального запуска ещё не было.**

> ⚠️ Сгенерированные пакеты неофициальные и не проверяются людьми. Сделайте резервную копию сервера перед установкой.

## Как это работает

1. Каждую неделю считывается wishlist и проверяется лицензия каждого приложения.
2. Claude генерирует пакет по руководству, подходящему типу приложения.
3. Проверки: манифест, package_linter и package_check (установка, обновление, резервное копирование и восстановление).
4. Публикуются и поддерживаются в актуальном состоянии только пакеты, прошедшие проверки.

## Установка пакета

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Каталог пакетов](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Техническая документация (на румынском)](../TEHNIC.md)

Лицензия: Apache-2.0. Упакованные приложения сохраняют свои собственные лицензии.

[Поддержать проект](https://buymeacoffee.com/echo.of.the.strings)

_Этот перевод выполнен с помощью машины и не проверялся носителями языка._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
