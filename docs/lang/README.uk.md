# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · **Українська** · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Автоматична фабрика, що пакує для YunoHost застосунки зі списку бажань (wishlist) YunoHost.

ynh-fabrica читає wishlist YunoHost, залишає лише застосунки з вільними ліцензіями, генерує пакети YunoHost за допомогою Claude, перевіряє їх через package_check і публікує кожен у власному репозиторії.

**Стан: експериментальний, у розробці. Справжнього запуску ще не було.**

> ⚠️ Згенеровані пакети неофіційні й не перевіряються людьми. Зробіть резервну копію сервера перед установленням.

## Як це працює

1. Щотижня зчитується wishlist і перевіряється ліцензія кожного застосунку.
2. Claude генерує пакет за настановою, що відповідає типу застосунку.
3. Тести: перевірка маніфесту, package_linter і package_check (установлення, оновлення, резервне копіювання та відновлення).
4. Публікуються й підтримуються в актуальному стані лише пакети, що пройшли тести.

## Установлення пакета

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Каталог пакетів](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Технічна документація (румунською)](../TEHNIC.md)

Ліцензія: Apache-2.0. Запаковані застосунки зберігають власні ліцензії.

[Підтримати проєкт](https://buymeacoffee.com/echo.of.the.strings)

_Цей переклад зроблено за допомогою машини, носії мови його не перевіряли._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
