# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · **Русиньскый** · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Автоматічна фабрика, котра пакує про YunoHost проґрамы зо списку бажань (wishlist) YunoHost.

ynh-fabrica чітать wishlist YunoHost, лишать лем проґрамы зо вільныма ліцензіями, ґенерує пакеты YunoHost з помочов Claude, тестує їх через package_check і публікує кажду в властнім репозіторії.

**Став: експерименталный, в розвою. Властного запуску іщі не было.**

> ⚠️ Ґенерованы пакеты не суть официалны і людьми ся не перевіряють. Перед інсталаційов зробте резервну копію сервера.

## Як то функціонує

1. Кажде тыждень ся чітать wishlist і перевіряє ся ліцензія каждой проґрамы.
2. Claude ґенерує пакет подля порады, котра пасує ку тіпу проґрамы.
3. Тесты: перевірка маніфесту, package_linter і package_check (інсталація, оновлїня, резервна копія і одновліня).
4. Публікують ся і тримають актуалны лем пакеты, котры перейдуть тесты.

## Інсталація пакету

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Каталоґ пакетів](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Технічна документація (по румуньскы)](../TEHNIC.md)

Ліцензія: Apache-2.0. Запакованы проґрамы задержують свої властны ліцензії.

[Підтримте проєкт](https://buymeacoffee.com/echo.of.the.strings)

_Тот переклад є зробленый з помочов машины і не перевірйовали го роджены ґоворячі._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
