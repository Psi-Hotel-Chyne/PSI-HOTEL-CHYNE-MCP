# Zoznam zmien ostrého servera

[English](../en/server-changelog.md) · [Česky](../cs/server-changelog.md) · **Slovenčina** · [Polski](../pl/server-changelog.md) · [Deutsch](../de/server-changelog.md) · [Українська](../uk/server-changelog.md)

[Úvod](README.md) · [Pripojenie a príklady](connection.md) · [Príručka pre agentov AI](agent-guide.md) · [Nástroje](tools.md) · **Zmeny živého servera** · [História vydaní](release-changelog.md) · [Bezpečnosť](security.md)



Zmeny ostrého MCP servera hotela na adrese `https://psihotelchyne.cz/mcp`, ktoré môže MCP klient alebo AI asistent spozorovať. Od verzie 2.13.2 ukážkový server a dokumentácia nasledujú verziu z MCP Registry. Poznámky k vydaniu nájdete v [CHANGELOG.sk.md](release-changelog.md).

Ostrý server zdieľa svoje číslo verzie s webovou stránkou hotela, takže čísla, ktoré tu chýbajú, sú vydania bez výraznej zmeny MCP servera. Bežiaca verzia je v `serverInfo.version` odpovede `initialize`. Ceny a dostupnosť sa menia bez novej verzie. Dátumy sú v českom čase.

## 2.47.0 (2026-12-31)

- `prepare_inquiry_form` teraz odkazuje na formulár v jazyku zadanom v `language`. Doteraz odkaz vždy otvoril český formulár a `language` bolo uvedené v poli `omitted`.
- `get_price_quote` pri stretnutí bez psa (`dogs` 0) teraz vracia cenu 0 CZK namiesto prázdneho poľa `quotes`.
- Popis poľa `czkMax` uvádza, že horná cena môže obsahovať príplatok za nekastrovaného psa alebo za šteňa. Je to jediná zmena v `tools/list`.

## 2.45.7 (2026-12-31)

- `tools/list` uvádza pri celých číslach `minimum` a `maximum` a opakované časti odpovede vypisuje celé namiesto `$ref`. Prijímajú sa rovnaké otázky a odpovede sa nemenia.

## 2.45.0 (2026-12-29)

- `get_hotel_info` má dve nové polia, `intactMaleSurchargeCzkPerDogPerDay` a `puppySurchargeCzkPerDogPerDay`. Tieto sumy predtým stáli len v texte odpovede.

## 2.43.0 (2026-12-29)

- `send_inquiry` a `prepare_inquiry_form` prijímajú pri každom psovi (samcovi) nepovinnú odpoveď `neutered` (`yes` alebo `no`), takže sa na kastráciu formulár človeka už nepýta. V `tools/list` je to nové pole, nič ďalšie sa v ňom nezmenilo.
- Odkaz na formulár s ďalším termínom (`term2_date_from` a podobne), ktorému dátum chýba alebo ho formulár neprijme, už o tento termín nepríde; formulár sa na dátum opýta.

## 2.42.0 (2026-12-28)

- Pri `check_availability` a `get_price_quote` nesie odkaz `inquiry` po novom aj odpoveď o agresivite, ktorú ste poslali, pri `get_price_quote` aj odpovede o háraní `now`, `soon` a `male`. Formulár sa na ne človeka už nepýta. `tools/list` sa nemení.
- Odkaz na formulár s `via=ai` sa po novom otvorí na prehľade dopytu s cenou. Človek ho tam skontroluje a potom doplní len to, čo chýba.

## 2.37.3 (2026-12-27)

- V `send_inquiry` sa po novom prijme `newsletterOptOut` poslané ako text `"true"` alebo `"false"` a `dogs` poslané ako zoznam zapísaný v texte JSON; predtým volanie skončilo chybou `bad_value`. Iný text sa naďalej odmietne a zoznam poslaný ako text má rovnaké limity ako zoznam poslaný priamo. To isté platí pre `dogs` v `prepare_inquiry_form`. `tools/list` je bez zmeny.

## 2.34.2 (2026-12-27)

- Celé číslo poslané ako text (`"1"`) sa po novom prijme ako číslo v `dogCount` pri `send_inquiry` a `prepare_inquiry_form` a v `dogs` pri `check_availability` a `get_price_quote`; predtým volanie skončilo chybou `bad_value`. Limity sa nezmenili. Chýbajúce `dogCount` alebo `confirmedByUser` sa po novom odmietne ako `required`, nie ako `bad_value`. `tools/list` je bez zmeny.

## 2.34.1 (2026-12-27)

- O zálohe po novom rozhoduje hodina: pobyt ju potrebuje, keď je dohodnutá hodina príchodu viac než 72 hodín po odoslaní dopytu; bez dohodnutej hodiny sa naďalej počítajú celé dni. Pri príchode presne 3 dni odo dneška vracia `get_price_quote` hodnotu `deposit: null` a podmienku uvádza text odpovede. Hovorí to aj opis poľa `deposit` v `tools/list`; názvy a typy polí sa nezmenili.

## 2.29.0 (2026-12-26)

- Text nástroja `get_hotel_info` po novom uvádza vernostnú zľavu: 10. pobyt klienta počas jeho roka je o 10 % lacnejší, 25. pobyt o 20 % a 50. pobyt o 30 %. Neplatí pre VIP a pre dni od 23. 12. do 1. 1. a zo zliav platí len tá najvyššia. `get_price_quote` ju nezapočítava, pretože nástroje klienta nepoznajú. Schémy nástrojov sú bez zmeny.

## 2.28.0 (2026-12-26)

- Text nástroja `get_hotel_info` po novom hovorí aj to, že zákazník bez účtu môže počas pobytu o to isté požiadať v dopytovom formulári na `https://psihotelchyne.cz/poptavka`. Nástroje takú žiadosť odoslať nevedia. Schémy nástrojov sú bez zmeny.

## 2.27.0 (2026-12-26)

- Text nástroja `get_hotel_info` po novom uvádza cenu prechádzky navyše mimo záhrady (200 Kč za prechádzku a psa) a videohovoru cez WhatsApp (50 Kč za hovor; pri Deluxe je jeden za pobyt v cene, pri VIP všetky).
- Ten istý text hovorí, že zákazník s účtom môže počas pobytu na `https://psihotelchyne.cz/ucet` požiadať o neskorší odchod (najviac o 7 dní), videohovor, prechádzku navyše alebo kúpeľ; hotel to potvrdí e-mailom. Nástroje takú žiadosť odoslať nevedia. Schémy nástrojov sú bez zmeny.

## 2.25.0 (2026-12-25)

- Permanentku na denné stráženie možno po novom objednať aj na webe hotela, na stránke `/permanentka`; uvádza to aj popis nástroja `get_hotel_info`. Nástroje samy permanentky naďalej nepredávajú.

## 2.24.0 (2026-12-25)

- `get_hotel_info` po novom vracia pri službe `daycare` pole `passes`: predplatené permanentky pre jedného určeného psa, každá s `entries` (počet vstupov), `priceCzk` a `validMonths`. Predávajú sa telefonicky alebo na mieste, nie cez tieto nástroje; `get_price_quote` ďalej vracia cenu jednotlivých dní.

## 2.22.0 (2026-12-25)

- Pre dopyty odoslané od tohto vydania platí cenník 6. Nové kľúče izieb `deluxe` a `suite_premium`; `suite` sa teraz volá Suite Classic. Prijíma ich každé pole `variant`.
- `get_hotel_info` po novom vracia `lengthDiscounts` (zľava za dlhší pobyt), `bathCzkPerStay` v `dogSizes` a `bathFromDays`, `lengthDiscount` a `takesPromo` v `rooms`.
- `get_price_quote` po novom vracia `lengthDiscountPercent`, `lengthDiscountCzk` a `bathIncluded`. Zľava je z `czk` aj `czkMax` už odpočítaná; platený kúpeľ vo výpočte nie je.
- `send_inquiry` a `prepare_inquiry_form` prijímajú pri každom psovi nepovinnú odpoveď `bath`.
- `surchargeCzkPerDogPerDay` je 50 pri psovi veľkosti `medium` (predtým 100), 100 pri psovi veľkosti `large` (predtým 150) a 150 pri psovi veľkosti `giant` (predtým 200).

## 2.21.0 (2026-12-25)

- `get_price_quote` vracia v `deposit.percent` hodnotu 10, predtým 30. Kedy sa záloha vyberá a kedy je splatná, sa nemení. Neskoré zrušenie alebo nenastúpenie teraz stojí bežný storno poplatok a zaplatená záloha sa naň započíta; celé pravidlo uvádza `deposit.rule`.
- `surchargeCzkPerDogPerDay` v `get_hotel_info` je 150 pri psovi veľkosti `large` (predtým 200) a 200 pri psovi veľkosti `giant` (predtým 400). Rozpätie cien v `get_price_quote` tomu zodpovedá.
- Oboje platí pre dopyty odoslané od 25. decembra 2026. Schémy nástrojov sa nezmenili.

## 2.14.0 (2026-12-22)

- `dogCount` v `send_inquiry` a `prepare_inquiry_form` prijíma iba 0 až 4 alebo `more` a `message` v `send_inquiry` najviac 2000 znakov. Vstupné schémy teraz uvádzajú limity, ktoré formulár hotela mal vždy, takže hodnota mimo nich je odmietnutá ako `bad_value`.
- `fullDays` je opísané tak, ako funguje od verzie 2.13.1: pri dennej starostlivosti a stretnutí sa overuje iba prvý deň otázky a deň stretnutia je uvedený aj vtedy, keď ho jeho pravidlá nedovoľujú. Pýtajte sa vždy na jeden deň. Keď otázka zahŕňa viac dní, text odpovede uvedie jediný deň, ktorý bol overený.
- Opisy polí `deposit`, `depositCzk`, `depositCzkMax`, `dueDays` a `allInclusive` zodpovedajú súčasnému pravidlu o zálohe a prechádzkam navyše. `notOffered` už nespomína otázku na viac termínov, ktorú tieto nástroje neprijímajú. `bite` uvádza, že sa pri viac ako 2 psoch ignoruje.

## 2.13.2 (2026-12-19)

- `prepare_inquiry_form` necháva propagačný kód, ktorý vyzerá ako telefónne číslo alebo e-mailová adresa (obsahuje `@` alebo aspoň šesť číslic), mimo odkazu `inquiry` a uvádza `promoCode` v `omitted`.
- Kontrola mena psa, plemena a propagačného kódu počíta aj znaky plnej šírky a číslice ľubovoľného písma, takže `+４２０ １２３ ４５６ ７８９` alebo `jana＠example.com` tiež zostane mimo odkazu. Schémy nástrojov sa nezmenili.

## 2.13.1 (2026-12-19)

- `prepare_inquiry_form` necháva meno psa alebo plemeno, ktoré vyzerá ako telefónne číslo alebo e-mailová adresa (obsahuje `@` alebo aspoň šesť číslic), mimo odkazu `inquiry` a jeho cestu uvádza v `omitted`, takže takáto hodnota nikdy necestuje v odkaze.
- Horná hranica rozsahu `get_price_quote` zohľadňuje aj príplatok za šteňa do 12 mesiacov, keď odpoveď o háraní nie je uvedená, je `no` alebo `male`; text odpovede uvádza nekastrovaného psa alebo šteňa.
- Pri službe stretnutia `fullDays` nástroja `check_availability`, časti `availability` nástroja `get_price_quote` a REST koncového bodu dostupnosti tiež uvádza požadované dni, ktoré pravidlá stretnutia odmietajú: nedele a dni skôr ako najskorší dátum stretnutia. Schémy nástrojov sa nezmenili.

## 2.13.0 (2026-12-19)

- Nový nástroj iba na čítanie `prepare_inquiry_form` vracia odkaz `inquiry` a cesty polí `omitted`. Osoba môže formulár dokončiť bez toho, aby asistentovi poskytla svoje kontaktné údaje.
- Asistenti musia pred požiadaním o kontaktné údaje požiadať o súhlas. Bez jasného súhlasu dajú osobe odkaz na formulár. Odoslanie cez `send_inquiry` stále vyžaduje osobitné schválenie súhrnu dopytu. Jeho schéma sa nezmenila.
- Odkazy na formulár môžu prenášať údaje o psovi, časy odovzdania, ďalšie pobyty a propagačný kód. Formulár ignoruje kontaktné údaje v URL. Existujúce odkazy stále fungujú.
- `check_availability`, `get_price_quote` a `prepare_inquiry_form` odmietnu neznáme kľúče podľa názvu bez toho, aby vrátili ich hodnoty. REST koncové body dostupnosti a cenovej ponuky vracajú HTTP 400 s `unknown_parameter` a názvom parametra.

## 2.12.0 (2026-12-18)

- `/mcp` obsluhuje aj revíziu protokolu MCP 2026-07-28 popri revíziách, ktoré obsluhoval predtým (2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05 a 2024-10-07). Klient, ktorý požiada o 2026-07-28, už nie je odmietnutý s 400 a nepotrebuje návrat k staršiemu `initialize`; starší klient dostane rovnaké odpovede ako predtým.
- Pri revízii 2026-07-28 server ponúka rovnaké štyri nástroje s rovnakými schémami, rovnakými informáciami o serveri a rovnakými pokynmi. Položky nástrojov nemajú `execution` a každý výsledok `tools/call` pridáva `resultType: "complete"`.
- `subscriptions/listen` dostane odpoveď 404 a `-32601 Method not found`: nástroje sa počas behu servera nikdy nemenia, takže nie je na čo sa prihlásiť.

## 2.11.0 (2026-12-16)

- `get_price_quote`: záloha sa riadi novým pravidlom hotela uvedeným v `deposit.rule`. `deposit.dueDays` je počet dní, ktoré by skutočne zostávali na zaplatenie, takže pri blízkom príchode môže byť kratší. Opisy `deposit` a `depositCzk` v `tools/list` stále opisujú predchádzajúce pravidlo; riaďte sa `deposit.rule`.
- `get_price_quote`: keď je odpoveď `heat` hodnota `no`, text môže doplniť, že háranie, ktoré skončilo krátko pred pobytom, sa do ceny nepočíta.
- `get_hotel_info`: text uvádza príplatok za šteňa a dni po háraní, ktoré sa ešte účtujú.
- Nástroje nemajú pole pre šteňa ani pre háranie, ktoré skončilo. Takéto skutočnosti vložte do `message` nástroja `send_inquiry`.

## 2.9.0 (2026-12-15)

- Odmietnuté volanie nástroja vracia iba text a `isError: true`, bez `structuredContent`. Klienti, ktorí kontrolujú `structuredContent` voči výstupnej schéme, už nehlásia chybu `-32602` namiesto dôvodu.
- Odmietnutý `send_inquiry` uvedie vo svojom texte každý plný deň a každú obsadenú hodinu.

## 2.8.0 (2026-12-12)

- `check_availability`: opis vysvetľuje, že deň, ktorý v `fullDays` chýba, má miesto, ale iné pravidlá ho stále môžu vylúčiť.
- `send_inquiry`: opisy polí hovoria, ktoré odpovede o psovi každá služba vyžaduje a že vynechanie `newsletterOptOut` zachová skoršiu voľbu osoby.
- `get_price_quote`: presnejšie opisy `depositCzk` a `depositCzkMax`.

## 2.7.10 (2026-12-12)

- Každý nástroj nesie svoj názov v `annotations.title`.
- `send_inquiry` má `destructiveHint: true`, pretože opakovaný dopyt sa zlúči s existujúcim a `newsletterOptOut` môže zmeniť skoršiu voľbu.

## 2.7.9 (2026-12-12)

- `send_inquiry`: opisy polí osoby a psa s hmotnostnými limitmi veľkostí psov.

## 2.7.7 (2026-12-11)

- `get_price_quote` vracia zálohu: `deposit` s pravidlom a `depositCzk` a `depositCzkMax` pre každú izbu.

## 2.7.5 (2026-12-11)

- `get_price_quote`: nové `heatSuppliesCzkMax` pre nohavičky a vložky, `why` s dôvodom slovami pri každej položke `notOffered` a `ask` s otázkou, ktorú treba položiť osobe, pri každej položke `missing`.
- Texty vysvetľujú, že heat (háranie) znamená suku v háraní.

## 2.7.1 (2026-12-11)

- `check_availability` vracia `notOffered`, izby alebo službu, ktoré hotel pre dané dátumy a psov nepredáva, a prijíma odpoveď, či je pes agresívny voči iným psom.
- `get_price_quote`: `czkMax` počíta nezodpovedanú veľkosť alebo odpoveď o háraní v ich najdrahšej hodnote; nové `sizeCzkMax`.
- `get_hotel_info` vracia príplatky za veľkosť a ceny nohavičiek a vložiek pre suku v háraní.

## 2.6.10 (2026-12-11)

- Prvá verejná verzia: `get_hotel_info`, `check_availability`, `get_price_quote` a `send_inquiry` cez Streamable HTTP, bez autentifikácie. Dávky JSON-RPC sú odmietnuté so stavom 400.
