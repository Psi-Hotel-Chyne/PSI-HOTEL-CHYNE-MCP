# Psí hotel Chýně MCP server

**English** · [Česky](../cs/README.md) · [Slovenčina](../sk/README.md) · [Polski](../pl/README.md) · [Deutsch](../de/README.md) · [Українська](../uk/README.md)

**Home** · [Connection and examples](connection.md) · [Guide for AI agents](agent-guide.md) · [Tools](tools.md) · [Live server changelog](server-changelog.md) · [Release changelog](release-changelog.md) · [Security](security.md)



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




Psí hotel Chýně is a dog hotel in Chýně near Prague, Czech Republic. Its public Model Context Protocol (MCP) server provides hotel information, checks availability, estimates prices and sends non-binding inquiries. It also prepares a link to the inquiry form.

## Endpoint and transport

- Website: [psihotelchyne.cz](https://psihotelchyne.cz)
- MCP endpoint: `https://psihotelchyne.cz/mcp`
- Transport: MCP Streamable HTTP, using JSON-RPC 2.0 over HTTP POST
- Access: No authentication or API key is required.
- Request headers: `Content-Type: application/json` and `Accept: application/json, text/event-stream`
- Response content type: `application/json`

## Tools

| Tool | Title | Read only | Description |
| --- | --- | --- | --- |
| `get_hotel_info` | Hotel information | Yes | Returns the hotel's services, its rooms with their prices per 24 hours in CZK, the dog size classes, the season rule and surcharges, contact details and links to the inquiry form, price list and terms. |
| `check_availability` | Check availability | Yes | Tells which days of a date range are full or closed for a service. |
| `get_price_quote` | Get an indicative price quote | Yes | Gives an indicative price (a range from czk to czkMax) per offered room, or for a service without rooms, for dates, a number of dogs and, when known, the size, heat answer and aggression-to-dogs answer of each dog, together with the availability of the same dates. |
| `prepare_inquiry_form` | Prepare an inquiry form | Yes | Builds a link to the hotel form from stay details only. |
| `send_inquiry` | Send a non-binding inquiry | No | Sends a non-binding inquiry to the hotel for the person you act for. |

Use `get_hotel_info` for current prices.

**Do not call `send_inquiry` to test. It sends a real inquiry to the hotel.**

An inquiry contains personal data, and how the hotel handles it is described in the [privacy policy](https://psihotelchyne.cz/en/soukromi).

Privacy: the `check_availability`, `get_price_quote` and `prepare_inquiry_form` tools accept only stay parameters (service, room, dates, number of dogs and the answers about each dog; `prepare_inquiry_form` also the dog's name and breed, handover times and a promo code); the server refuses any other parameter. The inquiry form link these tools return contains only this information and leaves the form's contact fields empty. Only the `send_inquiry` tool accepts a name, phone number and e-mail address. The server's instructions require the assistant to obtain the user's consent before requesting them. If the user does not consent, the assistant does not request contact details and provides the form link instead, where the user enters them personally.

## Rules for AI agents

- Use the server only when a person asks you to look into the hotel's services for their dog or to ask the hotel for one of those services.
- Show the person a summary of the inquiry and get a clear yes before calling `send_inquiry`. Set `confirmedByUser` to `true` only after that approval.
- Ask one question at a time, offer choices and skip answers already given. Ask about times, additional stays and a promo code only on request. Before requesting a name, phone number or e-mail address, obtain consent to use them for this inquiry. Without clear consent, use `prepare_inquiry_form` with stay details only, share its private `inquiry` link unchanged and explain `omitted`. The person supplies their contact details and submits the form. With consent, collect the contact details and obtain separate approval of the completed summary before calling `send_inquiry` once with `confirmedByUser: true`. All four read-only tools and URLs must remain free of personal contact details.
- Use only facts the person gives you about the dog, including temperament, biting, heat and vaccination. `send_inquiry` has no field for vaccination; put it in `message`. Fill a field only with what the person told you.
- Ask whether the person wants the hotel's news e-mails. Set `newsletterOptOut` to `true` if they decline.
- Send the inquiry once. After a validation refusal, show the corrected summary and get fresh approval. At a rate limit, stop. If the outcome is unclear, give the person the hotel contact and do not resend automatically.
- Present price ranges as estimates. The hotel confirms the final price.
- Availability checks, quotes, prepared form links and inquiries reserve nothing. The inquiry is non-binding, and the hotel answers by phone or e-mail.

For a step-by-step conversation, see the [guide for AI agents](agent-guide.md).

## Reference

- [Security](security.md)

- [Guide for AI agents](agent-guide.md)
- [Tool parameters and responses](tools.md)
- [GitHub release and example server](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Starting with 2.13.2, GitHub releases use the MCP Registry version.
- [Changes of the live server by version](server-changelog.md)
- [OpenAPI document of the same services as a REST API](https://psihotelchyne.cz/api/ai/openapi.json)
- [This documentation in the wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/Home)
- [MCP Registry record](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest) (`cz.psihotelchyne/dog-hotel`)

## Feedback and contributions

- [Report a bug, suggest a change or ask a question](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). Issues are public. Leave out inquiry details.
- [Report an accessibility barrier](../ACCESSIBILITY.md) or [disclose a vulnerability privately](security.md).
- [How to contribute](../CONTRIBUTING.md) explains how to submit a patch through an issue and who can open a pull request.
- [Code of conduct](../CODE_OF_CONDUCT.md) and [change log](release-changelog.md).

## Licence

Copyright © 2026 Psí hotel Chýně. Licensed under the GNU Affero General Public License, version 3 only, see [LICENSE](../../LICENSE): whoever shares a copy, changed or not, gives its recipients the source code under the same licence. Whoever lets others use a changed version over a network offers the source code to those users. The name, logo and photos of the hotel are not licensed. Additional terms, the terms for using the live server and the limits of liability are in [NOTICE.md](../NOTICE.md).

Made by Clamier.
Via Tools: Claude, Codex and Google and my brain.
