# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · **Italiano** · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Fabbrica automatica che impacchetta per YunoHost le applicazioni della lista dei desideri (wishlist) di YunoHost.

ynh-fabrica legge la wishlist di YunoHost, tiene solo le applicazioni con licenze libere, genera pacchetti YunoHost con Claude, li verifica con package_check e pubblica ciascuno nel proprio repository.

**Stato: sperimentale, in sviluppo. Non è ancora stata fatta alcuna esecuzione reale.**

> ⚠️ I pacchetti generati sono non ufficiali e non sono rivisti da persone. Fai un backup del server prima di installarne uno.

## Come funziona

1. Ogni settimana si legge la wishlist e si controlla la licenza di ogni applicazione.
2. Claude genera un pacchetto seguendo una guida adatta al tipo di applicazione.
3. Test: controllo del manifesto, package_linter e package_check (installazione, aggiornamento, backup e ripristino).
4. Solo i pacchetti che superano i test vengono pubblicati e tenuti aggiornati.

## Installare un pacchetto

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Catalogo dei pacchetti](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Documentazione tecnica (in rumeno)](../TEHNIC.md)

Licenza: Apache-2.0. Le applicazioni impacchettate mantengono le proprie licenze originali.

[Sostieni il progetto](https://buymeacoffee.com/echo.of.the.strings)

_Questa traduzione è assistita da macchina e non è stata rivista da madrelingua._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
