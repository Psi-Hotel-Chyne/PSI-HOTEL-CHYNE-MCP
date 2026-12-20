[English](README.md) · [Česky](README.cs.md) · **Slovenčina** · [Polski](README.pl.md) · [Deutsch](README.de.md) · [Українська](README.uk.md) · [AGPL-3.0](LICENSE)

[![MCP Observatory risk grade](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/risk-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![Better Stack Badge](https://incidents.betterstack.com/status-badges/v1/monitor/37bc9.svg)](https://incidents.betterstack.com/?utm_source=status_badge)
[![MCP Observatory: known vulnerabilities](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/vulns-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)

[![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fcz.psihotelchyne%252Fdog-hotel%2Fversions%2Flatest&query=%24.server.version&label=MCP+Registry&color=2ea44f&prefix=v)](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest)
[![Toolpulse](https://toolpulse.avanciq.com/badge/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/s/cz-psihotelchyne-dog-hotel-7b9efa/)
[![Toolpulse seal](https://toolpulse.avanciq.com/seal/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/api/seal/cz-psihotelchyne-dog-hotel-7b9efa)


[![Izby Classic, Premium, Suite a VIP, ceny za 24 hodín, príplatky podľa hmotnosti a účtovanie (grafika v angličtine)](assets/rooms.en.webp)](https://psihotelchyne.cz/sk/cenik)

# MCP server pre Psí hotel Chýně

Psí hotel Chýně je psí hotel v Chýni pri Prahe v Českej republike. Jeho verejný server Model Context Protocol (MCP) poskytuje informácie o hoteli, kontroluje dostupnosť, odhaduje ceny a odosiela nezáväzné dopyty. Dokáže tiež pripraviť odkaz na formulár nezáväznej požiadavky.

## Koncový bod a prenos

- Webová stránka: [psihotelchyne.cz](https://psihotelchyne.cz)
- Koncový bod MCP: `https://psihotelchyne.cz/mcp`
- Prenos: MCP Streamable HTTP s použitím JSON-RPC 2.0 cez HTTP POST
- Prístup: Nevyžaduje sa žiadna autentifikácia ani API kľúč.
- Hlavičky požiadavky: `Content-Type: application/json` a `Accept: application/json, text/event-stream`
- Typ obsahu odpovede: `application/json`

## Nástroje

| Nástroj | Názov | Iba na čítanie | Opis |
| --- | --- | --- | --- |
| `get_hotel_info` | Informácie o hoteli | Áno | Vracia služby hotela, jeho izby s cenami za 24 hodín v CZK, veľkostné triedy psov, pravidlo sezóny a príplatky, kontaktné údaje a odkazy na formulár dopytu, cenník a podmienky. |
| `check_availability` | Skontrolovať dostupnosť | Áno | Hovorí, ktoré dni v rozsahu dátumov sú pre službu plné alebo zatvorené. |
| `get_price_quote` | Získať orientačnú cenovú ponuku | Áno | Poskytuje orientačnú cenu (rozsah od czk po czkMax) za ponúkanú izbu alebo za službu bez izieb pre dátumy, počet psov a, ak sú známe, veľkosť, odpoveď o háraní a odpoveď o agresivite voči psom pri každom psovi, spolu s dostupnosťou rovnakých dátumov. |
| `prepare_inquiry_form` | Pripraviť formulár dopytu | Áno | Vytvorí odkaz na formulár hotela iba z údajov o pobyte. |
| `send_inquiry` | Odoslať nezáväzný dopyt | Nie | Odošle nezáväzný dopyt hotelu za osobu, ktorú zastupujete. |

Aktuálne ceny získate nástrojom `get_hotel_info`.

**Nevolajte `send_inquiry` na test. Odosiela skutočný dopyt hotelu.**

Dopyt obsahuje osobné údaje a o tom, ako s nimi hotel zaobchádza, informujú [zásady ochrany súkromia](https://psihotelchyne.cz/sk/soukromi).

Súkromie: nástroje `check_availability`, `get_price_quote` a `prepare_inquiry_form` prijímajú iba parametre pobytu (služba, izba, dátumy, počet psov a odpovede o každom psovi; `prepare_inquiry_form` aj meno a plemeno psa, časy odovzdania a propagačný kód); server odmietne akýkoľvek iný parameter. Odkaz na formulár dopytu, ktorý tieto nástroje vracajú, obsahuje iba tieto informácie a kontaktné polia formulára necháva prázdne. Iba nástroj `send_inquiry` prijíma meno, telefónne číslo a e-mailovú adresu. Pokyny servera vyžadujú, aby asistent pred ich požiadaním získal súhlas používateľa. Ak používateľ nesúhlasí, asistent nežiada kontaktné údaje a namiesto toho poskytne odkaz na formulár, kde ich používateľ zadá sám.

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

## Vyskúšajte to bezpečne s ukážkovým serverom

Priečinok [example-server](example-server) obsahuje malý MCP server, ktorý beží na vašom počítači. Pýta sa ostrého servera na izby, ceny a dostupnosť, takže vidíte skutočné údaje. `send_inquiry` je tam iba simulovaný: hotelu sa nič neodošle a nič sa neuloží.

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

## Pridanie servera do MCP klienta

V MCP klientovi pridajte vzdialený server, vyberte Streamable HTTP a nastavte jeho URL podľa tejto ukážkovej položky servera.

```json
{
  "url": "https://psihotelchyne.cz/mcp"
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

## Pravidlá pre AI agentov

- Server používajte iba vtedy, keď vás osoba požiada, aby ste sa pozreli na služby hotela pre jej psa alebo aby ste hotel požiadali o jednu z týchto služieb.
- Ukážte osobe súhrn dopytu a pred volaním `send_inquiry` získajte jasné „áno“. `confirmedByUser` nastavte na `true` iba po tomto schválení.
- Pýtajte sa po jednej otázke, ponúknite možnosti a preskočte už zodpovedané otázky. Na časy, ďalšie pobyty a zľavový kód sa pýtajte len na požiadanie. Pred vyžiadaním mena, telefónu alebo e-mailu získajte súhlas s ich použitím pre túto požiadavku. Bez jasného súhlasu použite `prepare_inquiry_form` iba s údajmi o pobyte, súkromný odkaz `inquiry` odovzdajte bez zmeny a vysvetlite `omitted`. Osoba doplní kontakt a odošle formulár sama. So súhlasom získajte kontaktné údaje a samostatné schválenie úplného súhrnu. Až potom raz zavolajte `send_inquiry` s `confirmedByUser: true`. Žiadny zo štyroch nástrojov na čítanie ani URL nesmie obsahovať osobné kontaktné údaje.
- Používajte iba skutočnosti, ktoré vám osoba povie o psovi, vrátane povahy, uhryznutia, hárania a očkovania. `send_inquiry` nemá pole na očkovanie; vložte ho do `message`. Pole vyplňte iba tým, čo vám osoba povedala.
- Spýtajte sa, či osoba chce e-mailové novinky hotela. Ak odmietne, nastavte `newsletterOptOut` na `true`.
- Dopyt odošlite raz. Po odmietnutí typu validation ukážte opravený súhrn a získajte nové schválenie. Pri limite požiadaviek skončite. Ak je výsledok nejasný, dajte osobe kontakt na hotel a neodosielajte znova automaticky.
- Cenové rozsahy uvádzajte ako odhady. Konečnú cenu potvrdzuje hotel.
- Kontroly dostupnosti, cenové ponuky, pripravené odkazy na formulár ani dopyty nič nerezervujú. Dopyt je nezáväzný a hotel odpovie telefonicky alebo e-mailom.

Postup rozhovoru krok za krokom nájdete v [sprievodcovi pre AI agentov](docs/agent-guide.sk.md).

## Referencie

- [Bezpečnosť](SECURITY.md#slovenčina)

- [Sprievodca pre AI agentov](docs/agent-guide.sk.md)
- [Parametre a odpovede nástrojov](docs/tools.sk.md)
- [Vydanie na GitHube a ukážkový server](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Od verzie 2.13.2 vydania na GitHube používajú verziu z MCP Registry.
- [Zmeny ostrého servera podľa verzie](docs/server-changelog.sk.md)
- [Dokument OpenAPI tých istých služieb ako REST API](https://psihotelchyne.cz/api/ai/openapi.json)
- [Táto dokumentácia na wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/SK-%C3%9Avod)
- [Záznam v MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest) (`cz.psihotelchyne/dog-hotel`)

## Spätná väzba a príspevky

- [Nahláste chybu, navrhnite zmenu alebo položte otázku](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). Problémy sú verejné. Neuvádzajte podrobnosti dopytu.
- [Nahláste prekážku prístupnosti](ACCESSIBILITY.md) alebo [zverte zraniteľnosť dôverne](SECURITY.md#slovenčina).
- [Ako prispieť](CONTRIBUTING.md) vysvetľuje, ako poslať patch cez problém a kto môže otvoriť pull request.
- [Kódex správania](CODE_OF_CONDUCT.md) a [zoznam zmien](CHANGELOG.sk.md).

## Licencia

Copyright © 2026 Psí hotel Chýně. Licencované podľa GNU Affero General Public License, iba verzia 3, pozri [LICENSE](LICENSE): kto zdieľa kópiu, zmenenú alebo nezmenenú, dáva svojim príjemcom zdrojový kód pod tou istou licenciou. Kto umožní iným používať zmenenú verziu cez sieť, ponúkne zdrojový kód týmto používateľom. Názov, logo a fotografie hotela nie sú licencované. Doplňujúce podmienky, podmienky používania ostrého servera a obmedzenia zodpovednosti sú v [NOTICE.md](NOTICE.md).

Autor: Clamier.
Prostredníctvom nástrojov: Claude, Codex a Google a môj mozog.
