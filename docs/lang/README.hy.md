# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · **Հայերեն** · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Ավտոմատ գործարան, որը YunoHost-ի համար փաթեթավորում է YunoHost-ի ցանկությունների ցուցակի (wishlist) հավելվածները։

ynh-fabrica-ն կարդում է YunoHost-ի wishlist-ը, թողնում է միայն ազատ արտոնագրերով հավելվածները, Claude-ի միջոցով ստեղծում է YunoHost փաթեթներ, փորձարկում է դրանք package_check-ով և յուրաքանչյուրը հրապարակում է առանձին պահոցում։

**Վիճակ՝ փորձարարական, մշակման փուլում։ Իրական գործարկում դեռ չի կատարվել։**

> ⚠️ Ստեղծված փաթեթները ոչ պաշտոնական են և մարդիկ դրանք չեն վերանայում։ Տեղադրելուց առաջ պահուստավորեք սերվերը։

## Ինչպես է աշխատում

1. Ամեն շաբաթ կարդացվում է wishlist-ը և ստուգվում է յուրաքանչյուր հավելվածի արտոնագիրը։
2. Claude-ը ստեղծում է փաթեթ՝ հավելվածի տեսակին համապատասխան ուղեցույցով։
3. Փորձարկումներ՝ մանիֆեստի ստուգում, package_linter և package_check (տեղադրում, թարմացում, պահուստավորում և վերականգնում)։
4. Հրապարակվում և թարմ են պահվում միայն փորձարկումները հաղթահարած փաթեթները։

## Փաթեթի տեղադրում

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Փաթեթների կատալոգ](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Տեխնիկական փաստաթղթեր (ռումիներեն)](../TEHNIC.md)

Արտոնագիր՝ Apache-2.0։ Փաթեթավորված հավելվածները պահպանում են իրենց սկզբնական արտոնագրերը։

[Աջակցեք նախագծին](https://buymeacoffee.com/echo.of.the.strings)

_Այս թարգմանությունը մեքենայական օգնությամբ է արված և չի ստուգվել մայրենի լեզվով խոսողների կողմից։_

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
