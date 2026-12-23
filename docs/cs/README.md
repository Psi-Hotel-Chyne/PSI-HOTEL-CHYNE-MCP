# MCP server Psího hotelu Chýně

[English](../en/README.md) · **Česky** · [Slovenčina](../sk/README.md) · [Polski](../pl/README.md) · [Deutsch](../de/README.md) · [Українська](../uk/README.md)

**Úvod** · [Připojení a příklady](connection.md) · [Průvodce pro agenty AI](agent-guide.md) · [Nástroje](tools.md) · [Změny živého serveru](server-changelog.md) · [Historie vydání](release-changelog.md) · [Bezpečnost](security.md)



[![MCP Observatory risk grade](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/risk-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![Better Stack Badge](https://incidents.betterstack.com/status-badges/v1/monitor/37bc9.svg)](https://incidents.betterstack.com/?utm_source=status_badge)
[![MCP Observatory: known vulnerabilities](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/vulns-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fcz.psihotelchyne%252Fdog-hotel%2Fversions%2Flatest&query=%24.server.version&label=MCP+Registry&color=2ea44f&prefix=v)](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest)
[![Toolpulse seal](https://toolpulse.avanciq.com/seal/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/api/seal/cz-psihotelchyne-dog-hotel-7b9efa)

[![MCP latest supported revision](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/mcp-latest.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![MCP revisions](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/mcp-revisions.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![MCP compatibility range](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/mcp-compatibility.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![Backward compatibility](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/backward-compatibility.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![MCP compatibility live smoke tests (6 revisions)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/mcp-compatibility.yml/badge.svg?branch=main)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/mcp-compatibility.yml)

[![MCP: Streamable HTTP](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/transport.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)
[![JSON-RPC: 2.0](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/json-rpc.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)
[![Authentication: not required](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/authentication.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)

[![Tools: 5](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/tools.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/tools.md)
[![API: public](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/api.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)
[![Licence: AGPL-3.0-only](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/licence.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/LICENSE)

[![Example Node.js: 20 / 22 / 24](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/node.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/test.yml)
[![Example MCP SDK: 1.32.2](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/sdk.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/example-server/package.json)
[![Hosting: self-hosted](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/hosting.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)

[![Languages: 6](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/languages.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/README.md)
[![Human consent: required](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/consent.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/agent-guide.md)
[![HTTPS: enabled](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/https.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)



Psí hotel Chýně se nachází v Chýni u Prahy v České republice. Jeho veřejný server využívá protokol MCP (Model Context Protocol) a poskytuje informace o hotelu, ověřuje dostupnost, počítá orientační ceny a odesílá nezávazné poptávky. Umí také připravit odkaz na poptávkový formulář.

## Adresa a způsob připojení

- Web hotelu: [psihotelchyne.cz](https://psihotelchyne.cz)
- Adresa MCP: `https://psihotelchyne.cz/mcp`
- Přenos: MCP Streamable HTTP s protokolem JSON-RPC 2.0 přes HTTP POST
- Přístup: Přihlášení ani klíč API nepotřebujete.
- Hlavičky požadavku: `Content-Type: application/json` a `Accept: application/json, text/event-stream`
- Typ obsahu odpovědi: `application/json`

## Nástroje

| Nástroj | Název | Jen pro čtení | Popis |
| --- | --- | --- | --- |
| `get_hotel_info` | Informace o hotelu | Ano | Vrátí služby hotelu, pokoje s cenami za 24 hodin v Kč, velikostní kategorie psů, pravidla sezóny a příplatky, kontaktní údaje a odkazy na poptávkový formulář, ceník a podmínky. |
| `check_availability` | Ověření dostupnosti | Ano | Zjistí, ve kterých dnech zadaného období je služba plně obsazená nebo uzavřená. |
| `get_price_quote` | Orientační výpočet ceny | Ano | Vrátí orientační cenu pro každý nabízený pokoj, nebo pro službu bez pokojů, jako rozpětí od `czk` do `czkMax` podle termínu, počtu psů a známých údajů o velikosti, hárání a agresivitě vůči jiným psům. Součástí je dostupnost ve stejném termínu. |
| `prepare_inquiry_form` | Příprava poptávkového formuláře | Ano | Sestaví odkaz na formulář hotelu pouze z údajů o pobytu. |
| `send_inquiry` | Odeslání nezávazné poptávky | Ne | Odešle hotelu nezávaznou poptávku za osobu, kterou zastupujete. |

Aktuální ceny zjistíte pomocí `get_hotel_info`.

**Nevolejte `send_inquiry` na zkoušku. Nástroj odešle hotelu skutečnou poptávku.**

Poptávka obsahuje osobní údaje. Jak s nimi hotel nakládá, najdete v [zásadách ochrany osobních údajů](https://psihotelchyne.cz/soukromi).

Ochrana osobních údajů: Nástroje `check_availability`, `get_price_quote` a `prepare_inquiry_form` přijímají výhradně parametry pobytu (služba, pokoj, termíny, počet psů a odpovědi o každém psovi; `prepare_inquiry_form` navíc jméno a plemeno psa, časy předání a slevový kód); jiné parametry server odmítne. Odkaz na poptávkový formulář, který tyto nástroje vracejí, obsahuje pouze tyto údaje a kontaktní pole formuláře ponechává prázdná. Jméno, telefon a e-mail přijímá výhradně nástroj `send_inquiry`. Pokyny serveru ukládají asistentovi, aby si před jejich vyžádáním vyžádal souhlas uživatele. Pokud uživatel nesouhlasí, asistent kontaktní údaje nevyžaduje a předá mu odkaz na formulář, do kterého je uživatel vyplní sám.

## Pravidla pro agenty AI

- Server používejte jen na žádost osoby, která chce zjistit informace o službách hotelu pro svého psa nebo některou z nich poptat.
- Než zavoláte `send_inquiry`, ukažte dané osobě souhrn poptávky a požádejte o výslovný souhlas. Až po jeho udělení nastavte `confirmedByUser` na `true`.
- Ptejte se po jedné otázce, nabídněte možnosti a přeskočte již zodpovězené otázky. Na časy, další pobyty a slevový kód se ptejte jen na vyžádání. Před vyžádáním jména, telefonu nebo e-mailu získejte souhlas s jejich použitím pro tuto poptávku. Bez jasného souhlasu použijte `prepare_inquiry_form` jen s údaji o pobytu, předejte soukromý odkaz `inquiry` beze změny a vysvětlete `omitted`. Člověk doplní kontakt a odešle formulář sám. Se souhlasem zjistěte kontakt a požádejte o samostatné schválení celého souhrnu. Teprve poté jednou zavolejte `send_inquiry` s `confirmedByUser: true`. Žádný ze čtyř nástrojů pro čtení ani URL nesmí obsahovat osobní kontaktní údaje.
- Údaje o psovi, včetně povahy, kousání, hárání a očkování, přebírejte přímo od dané osoby. `send_inquiry` nemá pole pro očkování, uveďte ho v `message`. Pole vyplňujte jen podle údajů, které vám sdělila.
- Zeptejte se, zda chce daná osoba dostávat novinky hotelu e-mailem. Pokud je odmítne, nastavte `newsletterOptOut` na `true`.
- Poptávku odešlete jednou. Pokud server odmítne údaje, ukažte opravený souhrn a znovu požádejte o souhlas. Při dosažení limitu skončete. Pokud výsledek není jasný, předejte člověku kontakt na hotel a poptávku automaticky neopakujte.
- Cenová rozpětí uvádějte jako orientační. Konečnou cenu potvrdí hotel.
- Ověřením dostupnosti, výpočtem ceny, vytvořením odkazu na formulář ani odesláním poptávky nevzniká rezervace. Poptávka je nezávazná a hotel na ni odpoví telefonicky nebo e-mailem.

Postup rozhovoru najdete v [průvodci pro agenty AI](agent-guide.md).

## Podrobnosti

- [Bezpečnost](security.md)

- [Průvodce pro agenty AI](agent-guide.md)
- [Parametry nástrojů a jejich odpovědi](tools.md)
- [Vydání na GitHubu a ukázkový server](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Od verze 2.13.2 používají vydání na GitHubu číslo z MCP Registry.
- [Změny živého serveru podle verzí](server-changelog.md)
- [OpenAPI dokument stejných služeb jako REST API](https://psihotelchyne.cz/api/ai/openapi.json)
- [Tato dokumentace ve wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/%C3%9Avod)
- [Záznam v MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest) (`cz.psihotelchyne/dog-hotel`)

## Zpětná vazba a příspěvky

- [Nahlásit chybu, navrhnout změnu nebo položit dotaz](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). Hlášení jsou veřejná. Údaje z poptávek vynechte.
- [Nahlásit překážku v přístupnosti](../ACCESSIBILITY.md#česky) nebo [soukromě oznámit zranitelnost](security.md).
- [Jak přispět](../CONTRIBUTING.md#česky) popisuje, jak poslat opravu přes issue a kdo může otevřít pull request.
- [Kodex chování](../CODE_OF_CONDUCT.md#česky) a [přehled změn](release-changelog.md).

## Licence

[České vysvětlení licence a podmínek používání](../NOTICE.md#česky). Úplné znění licence je v angličtině v [LICENSE](../../LICENSE).

Copyright © 2026 Psí hotel Chýně. Pod licencí GNU Affero General Public License, pouze verze 3, viz [LICENSE](../../LICENSE): kdo sdílí kopii, i upravenou, dá jejím příjemcům zdrojový kód pod stejnou licencí. Kdo dá upravenou verzi druhým k používání přes síť, nabídne zdrojový kód těmto uživatelům. Na název, logo a fotky hotelu se licence nevztahuje. Dodatečné podmínky, podmínky používání živého serveru a omezení odpovědnosti jsou v [NOTICE.md](../NOTICE.md).

Vyrobeno: Clamier.
Pomocí nástrojů: Claude, Codex a Google a mého mozku.
