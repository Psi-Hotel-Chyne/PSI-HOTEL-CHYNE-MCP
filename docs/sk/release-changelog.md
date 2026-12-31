# Zoznam zmien

[English](../en/release-changelog.md) · [Česky](../cs/release-changelog.md) · **Slovenčina** · [Polski](../pl/release-changelog.md) · [Deutsch](../de/release-changelog.md) · [Українська](../uk/release-changelog.md)

[Úvod](README.md) · [Pripojenie a príklady](connection.md) · [Príručka pre agentov AI](agent-guide.md) · [Nástroje](tools.md) · [Zmeny živého servera](server-changelog.md) · **História vydaní** · [Bezpečnosť](security.md)



Od verzie 2.13.2 vydania na GitHube, dokumentácia a ukážkový server používajú verziu zverejnenú v [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest). Skoršie vydania používali nezávislé číslovanie. Zmeny hostovaných nástrojov nájdete v [zozname zmien ostrého servera](server-changelog.md).

## 2.47.0 (2026-12-31)

- Popis nástrojov vysvetľuje jazyk odkazu na formulár a čo môže obsahovať `czkMax`. Ukážkový server sa správa rovnako.

## 2.45.7 (2026-12-31)

- Ukážkový server používa verziu 1.32.3 knižnice MCP SDK a správa sa rovnako.
- Popis nástrojov už netvrdí, že kastrácia je mimo vstupnej schémy; pole `neutered` existuje od verzie 2.43.0. Záznam 2.42.0 v zozname zmien servera uvádza, že z nástrojov `check_availability` a `get_price_quote` prijíma odpovede o háraní len druhý.

## 2.45.0 (2026-12-29)

- Prehľad nástrojov uvádza dve nové polia príplatkov v `get_hotel_info`. Ukážkový server sa správa rovnako.

## 2.43.0 (2026-12-29)

- Ukážkový server prijíma pri každom psovi nepovinnú odpoveď `neutered`, rovnako ako ostrý server.

## 2.42.0 (2026-12-28)

- Ukážkový server je bez zmeny; changelog servera opisuje prehľad s cenou, na ktorom sa otvorí odkaz na formulár s `via=ai`.

## 2.37.3 (2026-12-27)

- Ukážkový server je bez zmeny; changelog servera opisuje, že ostrý server prijme `newsletterOptOut` poslané ako text `"true"` alebo `"false"` a zoznam psov poslaný ako text JSON.

## 2.36.0 (2026-12-27)

- Ukážkový server je bez zmeny; úvodná stránka dokumentácie uvádza ako autora Psí hotel Chýně.

## 2.35.0 (2026-12-27)

- Ukážkový server je bez zmeny; changelog servera opisuje, že ostrý server prijme celé číslo poslané ako text.

## 2.34.1 (2026-12-27)

- Ukážkový server je bez zmeny; dokumentácia opisuje zálohu, o ktorej rozhoduje dohodnutá hodina príchodu.

## 2.29.0 (2026-12-26)

- Ukážkový server je bez zmeny; dokumentácia opisuje vernostnú zľavu, ktorú uvádza `get_hotel_info`.

## 2.28.0 (2026-12-26)

- Ukážkový server je bez zmeny; dokumentácia hovorí, že objednávky počas pobytu možno poslať aj v dopytovom formulári bez účtu.

## 2.27.0 (2026-12-26)

- Ukážkový server je bez zmeny; dokumentácia opisuje nové vety nástroja `get_hotel_info` o službách navyše a objednávkach počas pobytu.

## 2.25.0 (2026-12-25)

- Ukážkový server sa nemení; dokumentácia uvádza, že permanentku na denné stráženie možno objednať aj na webe hotela.

## 2.24.0 (2026-12-25)

- Ukážkový server sa nemení; dokumentácia opisuje permanentky na denné stráženie v `get_hotel_info`.

## 2.22.0 (2026-12-25)

- Ukážkový server prijíma izby `deluxe` a `suite_premium` a pri každom psovi nepovinnú odpoveď `bath`, rovnako ako ostrý server.

## 2.14.0 (2026-12-22)

- Ukážkový server odmietne `dogCount` iné ako 0 až 4 alebo `more` skôr, než čokoľvek odošle, rovnako ako ostrý server.

## 2.13.2 (2026-12-20)

- GitHub teraz používa verziu z MCP Registry. Skok z 1.3.1 na 2.13.2 mení iba číslovanie vydaní. Všetkých päť schém nástrojov a simulácia dopytu zostávajú nezmenené.
- Ukážkový server a jeho klient čítajú svoju verziu z manifestu balíka. Kontrola vydania pred zverejnením porovná značku a verziu balíka so záznamom v registry.
- Odznak registry v oboch README odkazuje na verejný záznam. Hostovaný server a záznam v registry sa týmto vydaním nemenia.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.

## 1.3.1 (2026-12-19)

- [docs/agent-guide.md](agent-guide.md) a jeho česká kópia uvádzajú, že horná hranica ponuky môže zahŕňať príplatok za šteňa do 12 mesiacov rovnako ako za nekastrovaného psa.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.

## 1.3.0 (2026-12-19)

- Pridaný nástroj iba na čítanie `prepare_inquiry_form` do [docs/tools.md](tools.md), do tabuliek nástrojov v oboch README a do ukážkového servera, ktorý ho preposiela hotelu. Vracia odkaz na formulár dopytu, ktorý neobsahuje kontaktné údaje osoby.
- Ukážkový server odmietne neznámy parameter podľa jeho názvu, aj vnútri `dogs`, a pred preposlaním čohokoľvek odmietne e-mailovú adresu alebo telefónne číslo vo voľnom texte odkazu na formulár. Jeho pokyny žiadajú súhlas pred požiadaním o kontaktné údaje.
- [AGENTS.md](../../AGENTS.md) hovorí, ako agent používa nástroje hotela.
- Obe README uvádzajú, ktoré údaje nástroje na čítanie prijímajú a že iba `send_inquiry` prijíma kontaktné údaje.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.

## 1.2.2 (2026-12-18)

- Repozitár sa teraz volá `PSI-HOTEL-CHYNE-MCP`; každý odkaz smeruje na nový názov. GitHub presmeruje starú adresu.

## 1.2.1 (2026-12-16)

- Ukážkový server teraz pred preposlaním požiadaviek na čítanie odmietne nesprávne dátumy, typy a nerozpoznané hodnoty. Zabráni tak tomu, aby sa náhodné kontaktné údaje v týchto poliach dostali von.
- Opravené opisy zálohy a prechádzky navyše a vysvetlené, ako majú agenti zaobchádzať so zlyhanými dopytmi.

## 1.2.0 (2026-12-16)

- Pridaná úvodná stránka v angličtine a češtine do priečinka `docs`.
- Dokumentácia bola zverejnená aj v [GitHub wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki), vygenerovaná zo súborov tohto repozitára, a obe README na ňu odkazujú.
- Opravená ukážková ponuka v oboch sprievodcoch pre AI agentov: GitHub skrýval zástupné symboly napísané v lomených zátvorkách.
- Opravený opis `get_price_quote` v oboch README: poskytuje aj cenu za službu bez izieb.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.

## 1.1.1 (2026-12-16)

- README: ukážková cenová odpoveď ukazuje cenník platný od 16. decembra 2026.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.

## 1.1.0 (2026-12-16)

- Pridaný sprievodca pre AI agentov v angličtine a češtine, ktorý pokrýva výber izby, ceny, dostupnosť a dopyty.
- Obe README odkazujú na sprievodcov a český sprievodca bol vylúčený z indexu Context7.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.

## 1.0.5 (2026-12-16)

- Zmeny sa navrhujú cez problémy, pretože pull requesty sú v tomto repozitári vypnuté. Pozri [CONTRIBUTING.md](../CONTRIBUTING.md).
- Konfigurácia Dependabotu bola odstránená.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.

## 1.0.4 (2026-12-16)

- Ukážkový server: volanie nástroja iba na čítanie s parametrom, ktorý nástroj nepozná, je odmietnuté predtým, než sa čokoľvek odošle hotelu. Doteraz sa parameter navyše preposielal, takže osobné údaje, ktoré asistent omylom pridal, sa mohli dostať z počítača.
- README: príklady HTTP potvrdzujú inicializáciu a posielajú hlavičku `MCP-Protocol-Version`. Pridané odkazy na zásady ochrany súkromia, dokument OpenAPI a MCP Registry, cena prechádzky navyše a miesto, kam napísať očkovanie.
- Zhrnutie licencie v README a NOTICE: zdrojový kód ide príjemcom a používateľom cez sieť, ako hovorí licencia. Samotná licencia je rovnaká.
- NOTICE: doplňujúce povolenie pre dokumentáciu uvádza embeddingy a RAG.
- Testy bežia v GitHub Actions, Dependabot sleduje závislosti a každá verzia od tejto dostane vydanie na GitHube.

## 1.0.3 (2026-12-16)

- [Parametre a odpovede nástrojov](../en/tools.md): pridané vnorené výstupné polia nástrojov `get_hotel_info`, `check_availability` a `get_price_quote`.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.

## 1.0.2 (2026-12-15)

- Pridaný [zoznam zmien ostrého servera](server-changelog.md) od jeho prvej verejnej verzie 2.6.10.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.

## 1.0.1 (2026-12-15)

- Licencia zmenená z PolyForm Strict 1.0.0 na AGPL-3.0-only, aby ju dokumentačné služby rozpoznali. Ukážkový server funguje ako predtým.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.

## 1.0.0 (2026-12-15)

- Nový ukážkový server: číta aktuálne izby, ceny a dostupnosť, iba simuluje dopyt.
- README: ukážkové odpovede a pokyny pre ukážkový server.
- Licencia zmenená z Apache-2.0 na PolyForm Strict License 1.0.0 s upozornením na názov hotela a na používanie ostrého servera.
- Pridaný návod na prispievanie a bezpečnostná politika.

V tejto verzii nebola opravená žiadna známa zraniteľnosť.
