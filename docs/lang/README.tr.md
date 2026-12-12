# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · **Türkçe** · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> YunoHost istek listesindeki (wishlist) uygulamaları YunoHost için paketleyen otomatik fabrika.

ynh-fabrica YunoHost wishlist'ini okur, yalnızca özgür lisanslı uygulamaları tutar, Claude ile YunoHost paketleri üretir, bunları package_check ile sınar ve her birini kendi deposunda yayımlar.

**Durum: deneysel, geliştirme aşamasında. Henüz gerçek bir çalıştırma yapılmadı.**

> ⚠️ Üretilen paketler resmî değildir ve insanlar tarafından gözden geçirilmez. Kurmadan önce sunucunuzu yedekleyin.

## Nasıl çalışır

1. Her hafta wishlist okunur ve her uygulamanın lisansı denetlenir.
2. Claude, uygulamanın türüne uygun bir kılavuzu izleyerek paket üretir.
3. Sınamalar: manifest denetimi, package_linter ve package_check (kurulum, yükseltme, yedekleme ve geri yükleme).
4. Yalnızca sınamaları geçen paketler yayımlanır ve güncel tutulur.

## Paket kurma

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Paket kataloğu](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Teknik belgeler (Romence)](../TEHNIC.md)

Lisans: Apache-2.0. Paketlenen uygulamalar kendi özgün lisanslarını korur.

[Projeyi destekleyin](https://buymeacoffee.com/echo.of.the.strings)

_Bu çeviri makine destekli olup ana dili konuşanlarca gözden geçirilmemiştir._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
