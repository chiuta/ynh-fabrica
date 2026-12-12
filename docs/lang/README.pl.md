# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · **Polski** · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Automatyczna fabryka, która pakuje dla YunoHost aplikacje z listy życzeń (wishlist) YunoHost.

ynh-fabrica czyta wishlist YunoHost, zachowuje tylko aplikacje o wolnych licencjach, generuje pakiety YunoHost za pomocą Claude, testuje je narzędziem package_check i publikuje każdy w osobnym repozytorium.

**Stan: eksperymentalny, w rozwoju. Nie wykonano jeszcze żadnego prawdziwego uruchomienia.**

> ⚠️ Wygenerowane pakiety są nieoficjalne i nie są sprawdzane przez ludzi. Przed instalacją zrób kopię zapasową serwera.

## Jak to działa

1. Co tydzień czytany jest wishlist i sprawdzana licencja każdej aplikacji.
2. Claude generuje pakiet według przewodnika odpowiedniego dla typu aplikacji.
3. Testy: kontrola manifestu, package_linter i package_check (instalacja, aktualizacja, kopia zapasowa i przywracanie).
4. Publikowane i aktualizowane są tylko pakiety, które przejdą testy.

## Instalacja pakietu

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Katalog pakietów](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Dokumentacja techniczna (po rumuńsku)](../TEHNIC.md)

Licencja: Apache-2.0. Spakowane aplikacje zachowują własne, oryginalne licencje.

[Wesprzyj projekt](https://buymeacoffee.com/echo.of.the.strings)

_To tłumaczenie jest wspomagane maszynowo i nie zostało sprawdzone przez rodzimych użytkowników języka._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
