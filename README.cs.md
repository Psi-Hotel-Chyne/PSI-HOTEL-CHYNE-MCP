[English](README.md) · **Česky** · [Slovenčina](README.sk.md) · [Polski](README.pl.md) · [Deutsch](README.de.md) · [Українська](README.uk.md) · [AGPL-3.0](LICENSE)

[![MCP Observatory risk grade](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/risk-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![Better Stack Badge](https://incidents.betterstack.com/status-badges/v1/monitor/37bc9.svg)](https://incidents.betterstack.com/?utm_source=status_badge)
[![MCP Observatory: known vulnerabilities](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/vulns-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)

[![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fcz.psihotelchyne%252Fdog-hotel%2Fversions%2Flatest&query=%24.server.version&label=MCP+Registry&color=2ea44f&prefix=v)](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest)
[![Toolpulse](https://toolpulse.avanciq.com/badge/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/s/cz-psihotelchyne-dog-hotel-7b9efa/)
[![Toolpulse seal](https://toolpulse.avanciq.com/seal/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/api/seal/cz-psihotelchyne-dog-hotel-7b9efa)

[![Pokoje Classic, Premium, Suite a VIP, ceny za 24 hodin, příplatky podle hmotnosti psa a pravidla účtování](assets/rooms.webp)](https://psihotelchyne.cz/cenik)

# MCP server Psího hotelu Chýně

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

## Jak vypadají odpovědi

Ukázky odpovědí z 16. prosince 2026. Server vrací vždy aktuální údaje.

**`get_hotel_info`**, pokoje:

| Pokoj | Cena za 24 hodin | Počet psů v ceně | Procházky denně | Denní fotka |
| --- | --- | --- | --- | --- |
| Classic | 550 Kč | 1 | 0 | Ne |
| Premium | 650 Kč | 1 | 1 | Ano |
| Suite | 1 100 Kč | 2 | 0 | Ne |
| VIP (celý dům, vše v ceně) | 2 200 Kč | 2 | 2 | Ano |

Procházka navíc nad počet v tabulce stojí 200 Kč za psa, a to u všech pokojů včetně VIP.

**`check_availability`**, 14. až 16. února 2027 (server odpovídá anglicky):

> No full or closed day in this range. Occupancy: low. [...] Nothing is reserved.

**`get_price_quote`**, jeden pes, 14. až 16. února 2027:

> Indicative price for 1 dog(s), 2027-02-14 to 2027-02-16: Classic 1 100 to 2 510 Kč; Premium 1 300 to 2 710 Kč; VIP 4 400 Kč. [...] The price is indicative and nothing is reserved.

Cena je rozpětí, protože dotaz neuvedl velikost psa ani údaj o hárání.

## Bezpečné vyzkoušení: ukázkový server

Ve složce [example-server](example-server) je malý MCP server, který běží na vašem počítači. Na pokoje, ceny a obsazenost se ptá živého serveru, takže uvidíte skutečné údaje. `send_inquiry` v něm odeslání jen předstírá: hotelu se nic neodešle a nic se neuloží.

Potřebujete Node.js 20 nebo novější.

```sh
cd example-server
npm ci --ignore-scripts
```

Potom ho přidejte do svého klienta MCP jako místní server (stdio) s úplnou cestou k souboru:

```json
{
  "command": "node",
  "args": ["/cesta/k/example-server/server.mjs"]
}
```

## Přidání serveru do klienta MCP

V klientovi MCP přidejte vzdálený server, vyberte Streamable HTTP a zadejte adresu podle této ukázkové konfigurace serveru.

```json
{
  "url": "https://psihotelchyne.cz/mcp"
}
```

## Příklady požadavků HTTP

Knihovna pro klienty MCP tyto kroky udělá sama.

### Inicializace

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"example-client","version":"1.0.0"}}}'
```

### Potvrzení inicializace

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

Server odpoví kódem 202 bez těla.

### Výpis nástrojů

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

### Orientační výpočet ceny

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_price_quote","arguments":{"from":"2027-02-14","to":"2027-02-16","dogs":1}}}'
```


### Příprava formuláře bez odeslání poptávky

Příklad používá smyšlené údaje o pobytu. Předejte odkaz `inquiry` beze změny a vysvětlete `omitted`. Odkaz nic nerezervuje.

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "prepare_inquiry_form",
    "arguments": {
      "service": "stay",
      "from": "2027-02-14",
      "to": "2027-02-16",
      "variant": "classic",
      "dogCount": 1,
      "dogs": [
        {
          "name": "Rex",
          "breed": "mix",
          "size": "medium",
          "sex": "male",
          "bite": "no"
        }
      ],
      "language": "cs"
    }
  }
}
```

## Pravidla pro agenty AI

- Server používejte jen na žádost osoby, která chce zjistit informace o službách hotelu pro svého psa nebo některou z nich poptat.
- Než zavoláte `send_inquiry`, ukažte dané osobě souhrn poptávky a požádejte o výslovný souhlas. Až po jeho udělení nastavte `confirmedByUser` na `true`.
- Ptejte se po jedné otázce, nabídněte možnosti a přeskočte již zodpovězené otázky. Na časy, další pobyty a slevový kód se ptejte jen na vyžádání. Před vyžádáním jména, telefonu nebo e-mailu získejte souhlas s jejich použitím pro tuto poptávku. Bez jasného souhlasu použijte `prepare_inquiry_form` jen s údaji o pobytu, předejte soukromý odkaz `inquiry` beze změny a vysvětlete `omitted`. Člověk doplní kontakt a odešle formulář sám. Se souhlasem zjistěte kontakt a požádejte o samostatné schválení celého souhrnu. Teprve poté jednou zavolejte `send_inquiry` s `confirmedByUser: true`. Žádný ze čtyř nástrojů pro čtení ani URL nesmí obsahovat osobní kontaktní údaje.
- Údaje o psovi, včetně povahy, kousání, hárání a očkování, přebírejte přímo od dané osoby. `send_inquiry` nemá pole pro očkování, uveďte ho v `message`. Pole vyplňujte jen podle údajů, které vám sdělila.
- Zeptejte se, zda chce daná osoba dostávat novinky hotelu e-mailem. Pokud je odmítne, nastavte `newsletterOptOut` na `true`.
- Poptávku odešlete jednou. Pokud server odmítne údaje, ukažte opravený souhrn a znovu požádejte o souhlas. Při dosažení limitu skončete. Pokud výsledek není jasný, předejte člověku kontakt na hotel a poptávku automaticky neopakujte.
- Cenová rozpětí uvádějte jako orientační. Konečnou cenu potvrdí hotel.
- Ověřením dostupnosti, výpočtem ceny, vytvořením odkazu na formulář ani odesláním poptávky nevzniká rezervace. Poptávka je nezávazná a hotel na ni odpoví telefonicky nebo e-mailem.

Postup rozhovoru najdete v [průvodci pro agenty AI](docs/agent-guide.cs.md).

## Podrobnosti

- [Bezpečnost](SECURITY.md#česky)

- [Průvodce pro agenty AI](docs/agent-guide.cs.md)
- [Parametry nástrojů a jejich odpovědi](docs/tools.cs.md)
- [Vydání na GitHubu a ukázkový server](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Od verze 2.13.2 používají vydání na GitHubu číslo z MCP Registry.
- [Změny živého serveru podle verzí](docs/server-changelog.cs.md)
- [OpenAPI dokument stejných služeb jako REST API](https://psihotelchyne.cz/api/ai/openapi.json)
- [Tato dokumentace ve wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/%C3%9Avod)
- [Záznam v MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest) (`cz.psihotelchyne/dog-hotel`)

## Zpětná vazba a příspěvky

- [Nahlásit chybu, navrhnout změnu nebo položit dotaz](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). Hlášení jsou veřejná. Údaje z poptávek vynechte.
- [Nahlásit překážku v přístupnosti](ACCESSIBILITY.md#česky) nebo [soukromě oznámit zranitelnost](SECURITY.md#česky).
- [Jak přispět](CONTRIBUTING.md#česky) popisuje, jak poslat opravu přes issue a kdo může otevřít pull request.
- [Kodex chování](CODE_OF_CONDUCT.md#česky) a [přehled změn](CHANGELOG.cs.md).

## Licence

[České vysvětlení licence a podmínek používání](NOTICE.md#česky). Úplné znění licence je v angličtině v [LICENSE](LICENSE).

Copyright © 2026 Psí hotel Chýně. Pod licencí GNU Affero General Public License, pouze verze 3, viz [LICENSE](LICENSE): kdo sdílí kopii, i upravenou, dá jejím příjemcům zdrojový kód pod stejnou licencí. Kdo dá upravenou verzi druhým k používání přes síť, nabídne zdrojový kód těmto uživatelům. Na název, logo a fotky hotelu se licence nevztahuje. Dodatečné podmínky, podmínky používání živého serveru a omezení odpovědnosti jsou v [NOTICE.md](NOTICE.md).

Vyrobeno: Clamier.
Pomocí nástrojů: Claude, Codex a Google a mého mozku.
