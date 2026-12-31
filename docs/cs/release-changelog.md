# Přehled změn

[English](../en/release-changelog.md) · **Česky** · [Slovenčina](../sk/release-changelog.md) · [Polski](../pl/release-changelog.md) · [Deutsch](../de/release-changelog.md) · [Українська](../uk/release-changelog.md)

[Úvod](README.md) · [Připojení a příklady](connection.md) · [Průvodce pro agenty AI](agent-guide.md) · [Nástroje](tools.md) · [Změny živého serveru](server-changelog.md) · **Historie vydání** · [Bezpečnost](security.md)



Od verze 2.13.2 používají vydání na GitHubu, dokumentace i ukázkový server verzi publikovanou v registru [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest). Starší vydání používala samostatné číslování. Změny hostovaných nástrojů najdete v [přehledu změn živého serveru](server-changelog.md).

## 2.47.0 (2026-12-31)

- Popis nástrojů vysvětluje jazyk odkazu na formulář a co může obsahovat `czkMax`. Ukázkový server se chová stejně.

## 2.45.7 (2026-12-31)

- Ukázkový server používá verzi 1.32.3 knihovny MCP SDK a chová se stejně.
- Popis nástrojů už netvrdí, že kastrace je mimo vstupní schéma; pole `neutered` existuje od verze 2.43.0. Záznam 2.42.0 v seznamu změn serveru uvádí, že z nástrojů `check_availability` a `get_price_quote` přijímá odpovědi o hárání jen druhý.

## 2.45.0 (2026-12-29)

- Přehled nástrojů uvádí dvě nová pole příplatků v `get_hotel_info`. Ukázkový server se chová stejně.

## 2.43.0 (2026-12-29)

- Ukázkový server přijímá u každého psa nepovinnou odpověď `neutered`, stejně jako živý server.

## 2.42.0 (2026-12-28)

- Ukázkový server je beze změny; changelog serveru popisuje přehled s cenou, na kterém se otevře odkaz na formulář s `via=ai`.

## 2.37.3 (2026-12-27)

- Ukázkový server je beze změny; changelog serveru popisuje, že živý server přijme `newsletterOptOut` poslané jako text `"true"` nebo `"false"` a seznam psů poslaný jako text JSON.

## 2.36.0 (2026-12-27)

- Ukázkový server je beze změny; úvodní stránka dokumentace uvádí jako autora Psí hotel Chýně.

## 2.35.0 (2026-12-27)

- Ukázkový server je beze změny; changelog serveru popisuje, že živý server přijme celé číslo poslané jako text.

## 2.34.1 (2026-12-27)

- Ukázkový server je beze změny; dokumentace popisuje zálohu, o které rozhoduje domluvená hodina příjezdu.

## 2.29.0 (2026-12-26)

- Ukázkový server je beze změny; dokumentace popisuje věrnostní slevu, kterou uvádí `get_hotel_info`.

## 2.28.0 (2026-12-26)

- Ukázkový server je beze změny; dokumentace říká, že objednávky během pobytu lze poslat i v poptávkovém formuláři bez účtu.

## 2.27.0 (2026-12-26)

- Ukázkový server je beze změny; dokumentace popisuje nové věty nástroje `get_hotel_info` o službách navíc a objednávkách během pobytu.

## 2.25.0 (2026-12-25)

- Ukázkový server se nemění; dokumentace uvádí, že permanentku na denní hlídání lze objednat i na webu hotelu.

## 2.24.0 (2026-12-25)

- Ukázkový server se nemění; dokumentace popisuje permanentky na denní hlídání v `get_hotel_info`.

## 2.22.0 (2026-12-25)

- Ukázkový server přijímá pokoje `deluxe` a `suite_premium` a u každého psa nepovinnou odpověď `bath`, stejně jako živý server.

## 2.14.0 (2026-12-22)

- Ukázkový server odmítne `dogCount` jiné než 0 až 4 nebo `more` dříve, než cokoli odešle, stejně jako živý server.

## 2.13.2 (2026-12-20)

- GitHub nyní používá verzi z registru MCP Registry. Skok z 1.3.1 na 2.13.2 mění pouze číslování vydání. Všech pět schémat nástrojů i simulace poptávky zůstávají beze změny.
- Ukázkový server a jeho klient načítají svou verzi z manifestu balíčku. Kontrola vydání před publikováním porovnává značku (tag) a verzi balíčku se záznamem v registru.
- Odznak registru v obou souborech README odkazuje na veřejný záznam. Hostovaný server ani záznam v registru se tímto vydáním nemění.

V této verzi nebyla opravena žádná známá zranitelnost.

## 1.3.1 (2026-12-19)

- Dokument [docs/agent-guide.md](agent-guide.md) a jeho česká verze uvádějí, že horní hranice cenové nabídky může zahrnovat příplatek za štěně do 12 měsíců i za nekastrovaného psa.

V této verzi nebyla opravena žádná známá zranitelnost.

## 1.3.0 (2026-12-19)

- Do dokumentu [docs/tools.md](tools.md), do tabulek nástrojů v obou souborech README a do ukázkového serveru, který jej přeposílá hotelu, byl přidán nástroj pouze pro čtení `prepare_inquiry_form`. Vrací odkaz na poptávkový formulář, který nepřenáší žádné kontaktní údaje zájemce.
- Ukázkový server odmítá neznámý parametr podle jeho názvu, a to i uvnitř pole `dogs`, a před jakýmkoli přeposláním zamítne e-mailovou adresu nebo telefonní číslo ve volném textu odkazu na formulář. Jeho instrukce požadují souhlas před vyžádáním kontaktních údajů.
- Soubor [AGENTS.md](../../AGENTS.md) popisuje, jak agent používá nástroje hotelu.
- Oba soubory README uvádějí, jaké údaje přijímají nástroje pro čtení a že kontaktní údaje přijímá pouze nástroj `send_inquiry`.

V této verzi nebyla opravena žádná známá zranitelnost.

## 1.2.2 (2026-12-18)

- Repozitář se nyní jmenuje `PSI-HOTEL-CHYNE-MCP`; každý odkaz směřuje na nový název. Starou adresu GitHub přesměrovává.

## 1.2.1 (2026-12-16)

- Ukázkový server nyní před přeposláním požadavků na čtení odmítá chybně formátovaná data, typy a nerozpoznané hodnoty. Případné omylem zadané kontaktní údaje v těchto polích tak zůstávají lokální.
- Opraveny popisy zálohy a procházky navíc a upřesněno, jak mají agenti postupovat při neúspěšných poptávkách.

## 1.2.0 (2026-12-16)

- Do složky `docs` byla přidána úvodní stránka v angličtině a češtině.
- Dokumentace byla zveřejněna také na [GitHub wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki), vygenerovaná ze souborů tohoto repozitáře a propojená odkazy z obou souborů README.
- Opravena ukázková nabídka v obou příručkách pro AI agenty: GitHub skrýval zástupné symboly zapsané v lomených závorkách.
- Opraven popis nástroje `get_price_quote` v obou souborech README: uvádí cenu také pro službu bez pokojů.

V této verzi nebyla opravena žádná známá zranitelnost.

## 1.1.1 (2026-12-16)

- README: ukázková cenová odpověď zobrazuje ceník platný od 16. prosince 2026.

V této verzi nebyla opravena žádná známá zranitelnost.

## 1.1.0 (2026-12-16)

- Přidána příručka pro AI agenty v angličtině a češtině, která pokrývá výběr pokoje, ceny, dostupnost a poptávky.
- Příručky byly propojeny odkazy z obou souborů README a česká příručka byla vyloučena z indexu Context7.

V této verzi nebyla opravena žádná známá zranitelnost.

## 1.0.5 (2026-12-16)

- Změny se navrhují prostřednictvím issues, protože pull requesty jsou v tomto repozitáři vypnuté. Viz [CONTRIBUTING.md](../CONTRIBUTING.md).
- Konfigurace nástroje Dependabot byla odstraněna.

V této verzi nebyla opravena žádná známá zranitelnost.

## 1.0.4 (2026-12-16)

- Ukázkový server: volání nástroje pouze pro čtení s parametrem, který nástroj nezná, je odmítnuto dříve, než se cokoli odešle hotelu. Dosud byl parametr navíc předáván dál, takže osobní údaje, které asistent přidal omylem, mohly opustit počítač.
- README: příklady HTTP potvrzují inicializaci a odesílají hlavičku `MCP-Protocol-Version`. Přidány odkazy na zásady ochrany osobních údajů, dokument OpenAPI a registr MCP Registry, cenu procházky navíc a informaci, kam zapsat očkování.
- Shrnutí licence v README a NOTICE: zdrojový kód náleží příjemcům a síťovým uživatelům, jak uvádí licence. Samotná licence zůstává stejná.
- NOTICE: dodatečné oprávnění pro dokumentaci výslovně uvádí embeddingy a RAG.
- Testy běží v GitHub Actions, Dependabot hlídá závislosti a každá verze od této dále dostává vydání na GitHubu.

## 1.0.3 (2026-12-16)

- [Parametry nástrojů a odpovědi](../en/tools.md): přidána vnořená výstupní pole nástrojů `get_hotel_info`, `check_availability` a `get_price_quote`.

V této verzi nebyla opravena žádná známá zranitelnost.

## 1.0.2 (2026-12-15)

- Přidán [přehled změn živého serveru](server-changelog.md) od jeho první veřejné verze 2.6.10 dále.

V této verzi nebyla opravena žádná známá zranitelnost.

## 1.0.1 (2026-12-15)

- Licence změněna z PolyForm Strict 1.0.0 na AGPL-3.0-only, aby ji dokumentační služby rozpoznaly. Ukázkový server funguje jako dříve.

V této verzi nebyla opravena žádná známá zranitelnost.

## 1.0.0 (2026-12-15)

- Nový ukázkový server: načítá živé pokoje, ceny a dostupnost, poptávku pouze simuluje.
- README: ukázkové odpovědi a pokyny pro ukázkový server.
- Licence změněna z Apache-2.0 na PolyForm Strict License 1.0.0 s upozorněním na název hotelu a na používání živého serveru.
- Přidán návod pro přispěvatele a zásady bezpečnosti.

V této verzi nebyla opravena žádná známá zranitelnost.
