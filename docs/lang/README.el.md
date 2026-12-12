# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · **Ελληνικά** · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Αυτόματο εργοστάσιο που πακετάρει για το YunoHost τις εφαρμογές της λίστας επιθυμιών (wishlist) του YunoHost.

Το ynh-fabrica διαβάζει το wishlist του YunoHost, κρατά μόνο εφαρμογές με ελεύθερες άδειες, παράγει πακέτα YunoHost με το Claude, τα δοκιμάζει με το package_check και δημοσιεύει το καθένα στο δικό του αποθετήριο.

**Κατάσταση: πειραματικό, υπό ανάπτυξη. Δεν έχει γίνει ακόμη καμία πραγματική εκτέλεση.**

> ⚠️ Τα πακέτα που παράγονται είναι ανεπίσημα και δεν ελέγχονται από ανθρώπους. Κάντε αντίγραφο ασφαλείας του διακομιστή πριν εγκαταστήσετε ένα.

## Πώς λειτουργεί

1. Κάθε εβδομάδα διαβάζεται το wishlist και ελέγχεται η άδεια κάθε εφαρμογής.
2. Το Claude παράγει ένα πακέτο ακολουθώντας οδηγό που ταιριάζει στον τύπο της εφαρμογής.
3. Δοκιμές: έλεγχος του μανιφέστου, package_linter και package_check (εγκατάσταση, αναβάθμιση, αντίγραφο ασφαλείας και επαναφορά).
4. Δημοσιεύονται και ενημερώνονται μόνο τα πακέτα που περνούν τις δοκιμές.

## Εγκατάσταση πακέτου

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Κατάλογος πακέτων](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Τεχνική τεκμηρίωση (στα ρουμανικά)](../TEHNIC.md)

Άδεια: Apache-2.0. Οι εφαρμογές που πακετάρονται διατηρούν τις δικές τους αρχικές άδειες.

[Στηρίξτε το έργο](https://buymeacoffee.com/echo.of.the.strings)

_Η μετάφραση αυτή είναι μηχανικά υποβοηθούμενη και δεν έχει ελεγχθεί από φυσικούς ομιλητές._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
