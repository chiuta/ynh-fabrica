# ynh-fabrica

[Română](../../README.md) · [English](README.en.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Romani](README.rmy.md) · [Українська](README.uk.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

> Fábrica automática que empacota para o YunoHost as aplicações da lista de desejos (wishlist) do YunoHost.

O ynh-fabrica lê a wishlist do YunoHost, mantém apenas as aplicações com licenças livres, gera pacotes YunoHost com o Claude, testa-os com o package_check e publica cada um no seu próprio repositório.

**Estado: experimental, em desenvolvimento. Ainda não foi feita nenhuma execução real.**

> ⚠️ Os pacotes gerados são não oficiais e não são revistos por pessoas. Faça uma cópia de segurança do servidor antes de instalar um.

## Como funciona

1. Todas as semanas a wishlist é lida e a licença de cada aplicação é verificada.
2. O Claude gera um pacote, seguindo um guia adequado ao tipo de aplicação.
3. Testes: verificação do manifesto, package_linter e package_check (instalação, atualização, cópia de segurança e restauro).
4. Só os pacotes que passam nos testes são publicados e mantidos atualizados.

## Instalar um pacote

```
sudo yunohost app install https://github.com/ORG/ID_ynh
```

- [Catálogo de pacotes](https://chiuta.github.io/ynh-fabrica/catalog/)
- [Documentação técnica (em romeno)](../TEHNIC.md)

Licença: Apache-2.0. As aplicações empacotadas mantêm as suas licenças originais.

[Apoie o projeto](https://buymeacoffee.com/echo.of.the.strings)

_Esta tradução é assistida por máquina e não foi revista por falantes nativos._

Copyright (c) 2026 Alexandru-Ionuț Chiuță (Alexio)
