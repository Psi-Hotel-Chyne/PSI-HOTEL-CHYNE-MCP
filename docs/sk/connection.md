# Pripojenie a príklady

[English](../en/connection.md) · [Česky](../cs/connection.md) · **Slovenčina** · [Polski](../pl/connection.md) · [Deutsch](../de/connection.md) · [Українська](../uk/connection.md)

[Úvod](README.md) · **Pripojenie a príklady** · [Príručka pre agentov AI](agent-guide.md) · [Nástroje](tools.md) · [Zmeny živého servera](server-changelog.md) · [História vydaní](release-changelog.md) · [Bezpečnosť](security.md)


## Koncový bod a prenos

- Webová stránka: [psihotelchyne.cz](https://psihotelchyne.cz)
- Koncový bod MCP: `https://psihotelchyne.cz/mcp`
- Prenos: MCP Streamable HTTP s použitím JSON-RPC 2.0 cez HTTP POST
- Prístup: Nevyžaduje sa žiadna autentifikácia ani API kľúč.
- Hlavičky požiadavky: `Content-Type: application/json` a `Accept: application/json, text/event-stream`
- Typ obsahu odpovede: `application/json`

## Pridanie servera do MCP klienta

V MCP klientovi pridajte vzdialený server, vyberte Streamable HTTP a nastavte jeho URL podľa tejto ukážkovej položky servera.

```json
{
  "url": "https://psihotelchyne.cz/mcp"
}
```

## Vyskúšajte to bezpečne s ukážkovým serverom

Priečinok [example-server](../../example-server) obsahuje malý MCP server, ktorý beží na vašom počítači. Pýta sa ostrého servera na izby, ceny a dostupnosť, takže vidíte skutočné údaje. `send_inquiry` je tam iba simulovaný: hotelu sa nič neodošle a nič sa neuloží.

Potrebujete Node.js 20 alebo novší.

```sh
cd example-server
npm ci --ignore-scripts
```

Potom ho pridajte do svojho MCP klienta ako lokálny (stdio) server s úplnou cestou k súboru:

```json
{
  "command": "node",
  "args": ["/path/to/example-server/server.mjs"]
}
```

## Príklady HTTP

Knižnica MCP klienta robí tieto kroky sama.

### Inicializácia

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"example-client","version":"1.0.0"}}}'
```

### Potvrdenie inicializácie

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

Server odpovie 202 s prázdnym telom.

### Zoznam nástrojov

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

### Získanie orientačnej cenovej ponuky

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_price_quote","arguments":{"from":"2027-02-14","to":"2027-02-16","dogs":1}}}'
```


### Príprava formulára bez odoslania požiadavky

Príklad používa vymyslené údaje o pobyte. Odkaz `inquiry` odovzdajte bez zmeny a vysvetlite `omitted`. Odkaz nič nerezervuje.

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
      "language": "sk"
    }
  }
}
```

## Ako vyzerajú odpovede

Toto sú ukážkové odpovede zo 16. decembra 2026. Server vždy vracia aktuálne hodnoty.

**`get_hotel_info`**, izby:

| Izba | Cena za 24 hodín | Počet psov | Prechádzky za deň | Denná fotka |
| --- | --- | --- | --- | --- |
| Classic | 550 CZK | 1 | 0 | Nie |
| Premium | 650 CZK | 1 | 1 | Áno |
| Suite | 1,100 CZK | 2 | 0 | Nie |
| VIP (celý dom, all-inclusive) | 2,200 CZK | 2 | 2 | Áno |

Prechádzka navyše nad počet zahrnutý v izbe stojí 200 CZK za psa v každej izbe vrátane VIP.

**`check_availability`**, 14. až 16. februára 2027 (server odpovedá po anglicky):

> No full or closed day in this range. Occupancy: low. [...] Nothing is reserved.

**`get_price_quote`**, jeden pes, 14. až 16. februára 2027 (server odpovedá po anglicky):

> Indicative price for 1 dog(s), 2027-02-14 to 2027-02-16: Classic 1 100 to 2 510 Kč; Premium 1 300 to 2 710 Kč; VIP 4 400 Kč. [...] The price is indicative and nothing is reserved.

Cena je rozsah, pretože nebola uvedená veľkosť psa ani jeho odpoveď o háraní.
