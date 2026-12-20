# Připojení a příklady

[English](../en/connection.md) · **Česky** · [Slovenčina](../sk/connection.md) · [Polski](../pl/connection.md) · [Deutsch](../de/connection.md) · [Українська](../uk/connection.md)

[Úvod](README.md) · **Připojení a příklady** · [Průvodce pro agenty AI](agent-guide.md) · [Nástroje](tools.md) · [Změny živého serveru](server-changelog.md) · [Historie vydání](release-changelog.md) · [Bezpečnost](security.md)


## Adresa a způsob připojení

- Web hotelu: [psihotelchyne.cz](https://psihotelchyne.cz)
- Adresa MCP: `https://psihotelchyne.cz/mcp`
- Přenos: MCP Streamable HTTP s protokolem JSON-RPC 2.0 přes HTTP POST
- Přístup: Přihlášení ani klíč API nepotřebujete.
- Hlavičky požadavku: `Content-Type: application/json` a `Accept: application/json, text/event-stream`
- Typ obsahu odpovědi: `application/json`

## Přidání serveru do klienta MCP

V klientovi MCP přidejte vzdálený server, vyberte Streamable HTTP a zadejte adresu podle této ukázkové konfigurace serveru.

```json
{
  "url": "https://psihotelchyne.cz/mcp"
}
```

## Bezpečné vyzkoušení: ukázkový server

Ve složce [example-server](../../example-server) je malý MCP server, který běží na vašem počítači. Na pokoje, ceny a obsazenost se ptá živého serveru, takže uvidíte skutečné údaje. `send_inquiry` v něm odeslání jen předstírá: hotelu se nic neodešle a nic se neuloží.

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
