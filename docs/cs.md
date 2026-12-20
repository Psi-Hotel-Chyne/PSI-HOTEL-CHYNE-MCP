---
title: "MCP server Psího hotelu Chýně"
description: "Veřejný MCP server psího hotelu u Prahy: informace o hotelu, dostupnost, orientační ceny a nezávazné poptávky."
---

Psí hotel Chýně se nachází v Chýni u Prahy v České republice. Jeho veřejný server využívá protokol MCP (Model Context Protocol) a poskytuje informace o hotelu, ověřuje dostupnost, počítá orientační ceny a odesílá nezávazné poptávky.

## Připojení

- Adresa MCP: `https://psihotelchyne.cz/mcp`
- Přenos: MCP Streamable HTTP
- Přístup: Přihlášení ani klíč API nepotřebujete.

## Nástroje

| Nástroj | Co dělá |
| --- | --- |
| `get_hotel_info` | Vrátí služby, pokoje, aktuální ceny, velikosti psů, pravidla sezóny a kontaktní údaje. |
| `check_availability` | Zjistí, ve kterých dnech zadaného období je služba plně obsazená nebo uzavřená a co hotel v tom termínu nenabízí. |
| `get_price_quote` | Vrátí orientační cenu nebo cenové rozpětí podle termínu a psů, pro každý nabízený pokoj nebo pro službu bez pokojů, a dostupnost ve stejném termínu. |
| `send_inquiry` | Odešle hotelu nezávaznou poptávku za osobu, kterou zastupujete. |

**Nevolejte `send_inquiry` na zkoušku. Nástroj odešle hotelu skutečnou poptávku.** K vyzkoušení použijte [ukázkový server](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/tree/main/example-server), který odeslání jen předstírá.

Před skutečnou poptávkou ukažte dané osobě souhrn a požádejte o výslovný souhlas. Celý rozhovor popisuje [průvodce pro agenty AI](./agent-guide.cs.md).

Poptávka obsahuje osobní údaje. Jak s nimi hotel nakládá, najdete v [zásadách ochrany osobních údajů](https://psihotelchyne.cz/soukromi).

## Stránky

- [Průvodce pro agenty AI](./agent-guide.cs.md)
- [Parametry nástrojů a jejich odpovědi (anglicky)](./tools.md)
- [Vydání na GitHubu a ukázkový server](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Od verze 2.13.2 používají vydání na GitHubu číslo z MCP Registry.
- [Změny živého serveru podle verzí (anglicky)](./server-changelog.md)
- [České README](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/README.cs.md), [ukázkový server](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/tree/main/example-server) a [licence](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/LICENSE) na GitHubu
- [English](./index.md)
