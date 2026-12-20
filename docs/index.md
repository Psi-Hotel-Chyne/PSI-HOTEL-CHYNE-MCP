---
title: "Psí hotel Chýně MCP server"
description: "Public MCP server of a dog hotel near Prague: hotel information, availability, indicative prices and non-binding inquiries."
---

Psí hotel Chýně is a dog hotel in Chýně near Prague, Czech Republic. Its public Model Context Protocol (MCP) server provides hotel information, checks availability, estimates prices and sends non-binding inquiries.

## Connection

- MCP endpoint: `https://psihotelchyne.cz/mcp`
- Transport: MCP Streamable HTTP
- Access: No authentication or API key is required.

## Tools

| Tool | What it does |
| --- | --- |
| `get_hotel_info` | Returns the services, rooms, current prices, dog sizes, season rule and contact details. |
| `check_availability` | Tells which days of a date range are full or closed for a service and what the hotel does not offer for those dates. |
| `get_price_quote` | Gives an indicative price or price range for dates and dogs, per offered room or for a service without rooms, with the availability of the same dates. |
| `send_inquiry` | Sends a non-binding inquiry to the hotel for the person you act for. |

**Do not call `send_inquiry` to test. It sends a real inquiry to the hotel.** To try it, use the [example server](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/tree/main/example-server), which only simulates the sending.

Before a real inquiry, show the person a summary and get a clear yes. The [guide for AI agents](./agent-guide.md) describes the whole conversation.

An inquiry contains personal data, and how the hotel handles it is described in the [privacy policy](https://psihotelchyne.cz/en/soukromi).

## Pages

- [Guide for AI agents](./agent-guide.md)
- [Tool parameters and responses](./tools.md)
- [GitHub release and example server](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Starting with 2.13.2, GitHub releases use the MCP Registry version.
- [Changes of the live server by version](./server-changelog.md)
- [README, example server and licence on GitHub](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP)
- [Česky](./cs.md)
