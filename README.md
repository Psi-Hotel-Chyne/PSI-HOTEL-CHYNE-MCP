# Psí hotel Chýně MCP server

**English** · [Česky](docs/cs/README.md) · [Slovenčina](docs/sk/README.md) · [Polski](docs/pl/README.md) · [Deutsch](docs/de/README.md) · [Українська](docs/uk/README.md)

[![MCP Observatory risk grade](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/risk-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![Better Stack Badge](https://incidents.betterstack.com/status-badges/v1/monitor/37bc9.svg)](https://incidents.betterstack.com/?utm_source=status_badge)
[![MCP Observatory: known vulnerabilities](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/vulns-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fcz.psihotelchyne%252Fdog-hotel%2Fversions%2Flatest&query=%24.server.version&label=MCP+Registry&color=2ea44f&prefix=v)](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest)
[![Toolpulse seal](https://toolpulse.avanciq.com/seal/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/api/seal/cz-psihotelchyne-dog-hotel-7b9efa)

Public Model Context Protocol (MCP) server for a dog hotel in Chýně near Prague, Czech Republic. It provides hotel information, availability, indicative prices, form preparation and non-binding inquiries.

[Full documentation](docs/en/README.md) · [GitHub Wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki) · [Latest release](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest)

## Endpoint and transport

- Endpoint: `https://psihotelchyne.cz/mcp`
- MCP Streamable HTTP, JSON-RPC 2.0 over HTTP POST
- No API key or authentication required.

## Tools

| Tool | Title | Read only | Description |
| --- | --- | --- | --- |
| `get_hotel_info` | Hotel information | Yes | Returns the hotel's services, its rooms with their prices per 24 hours in CZK, the dog size classes, the season rule and surcharges, contact details and links to the inquiry form, price list and terms. |
| `check_availability` | Check availability | Yes | Tells which days of a date range are full or closed for a service. |
| `get_price_quote` | Get an indicative price quote | Yes | Gives an indicative price (a range from czk to czkMax) per offered room, or for a service without rooms, for dates, a number of dogs and, when known, the size, heat answer and aggression-to-dogs answer of each dog, together with the availability of the same dates. |
| `prepare_inquiry_form` | Prepare an inquiry form | Yes | Builds a link to the hotel form from stay details only. |
| `send_inquiry` | Send a non-binding inquiry | No | Sends a non-binding inquiry to the hotel for the person you act for. |

**Never test the live `send_inquiry`.** It sends a real non-binding inquiry. Read the [agent guide](docs/en/agent-guide.md) for consent rules and use the [example server](example-server) for simulations.

## Reference

| Language | Documentation | Wiki |
| --- | --- | --- |
| English | [Documentation](docs/en/README.md) | [Wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/Home) |
| Česky | [Documentation](docs/cs/README.md) | [Wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/%C3%9Avod) |
| Slovenčina | [Documentation](docs/sk/README.md) | [Wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/SK-%C3%9Avod) |
| Polski | [Documentation](docs/pl/README.md) | [Wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/PL-Strona-g%C5%82%C3%B3wna) |
| Deutsch | [Documentation](docs/de/README.md) | [Wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/DE-Startseite) |
| Українська | [Documentation](docs/uk/README.md) | [Wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/UK-%D0%93%D0%BE%D0%BB%D0%BE%D0%B2%D0%BD%D0%B0) |

## Add the server to an MCP client

[Connection and client configuration](docs/en/connection.md#add-the-server-to-an-mcp-client).

## HTTP examples

[HTTP examples](docs/en/connection.md#http-examples).

### Initialize

[Initialize](docs/en/connection.md#).

### Confirm the initialization

[Confirm the initialization](docs/en/connection.md#confirm-the-initialization).

### List tools

[List tools](docs/en/connection.md#list-tools).

### Get an indicative price quote

[Get an indicative price quote](docs/en/connection.md#get-an-indicative-price-quote).

### Prepare a form without sending an inquiry

[Prepare a form without sending an inquiry](docs/en/connection.md#prepare-a-form-without-sending-an-inquiry).

## What the answers look like

[Sample answers](docs/en/connection.md#what-the-answers-look-like).

## Try it safely with the example server

[Local example server and simulation instructions](docs/en/connection.md#try-it-safely-with-the-example-server).

## Rules for AI agents

[Agent guide](docs/en/agent-guide.md) · [Tool reference](docs/en/tools.md).

## Feedback and contributions

[Issues](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues) · [Private vulnerability reporting](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Live server changelog](docs/en/server-changelog.md) · [Release history](CHANGELOG.md).

## Licence

[AGPL-3.0-only](LICENSE) · [Notice and terms](NOTICE.md).
