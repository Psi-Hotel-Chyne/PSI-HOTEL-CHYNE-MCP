# Přehled změn živého serveru

[English](../en/server-changelog.md) · **Česky** · [Slovenčina](../sk/server-changelog.md) · [Polski](../pl/server-changelog.md) · [Deutsch](../de/server-changelog.md) · [Українська](../uk/server-changelog.md)

[Úvod](README.md) · [Připojení a příklady](connection.md) · [Průvodce pro agenty AI](agent-guide.md) · [Nástroje](tools.md) · **Změny živého serveru** · [Historie vydání](release-changelog.md) · [Bezpečnost](security.md)



Změny živého MCP serveru hotelu na adrese `https://psihotelchyne.cz/mcp`, které může zaznamenat MCP klient nebo AI asistent. Od verze 2.13.2 se ukázkový server a dokumentace řídí verzí v registru MCP Registry. Poznámky k vydání najdete v souboru [CHANGELOG.cs.md](release-changelog.md).

Živý server sdílí číslo verze s webem hotelu, takže čísla, která zde chybí, jsou vydání bez výraznější změny MCP serveru. Běžící verze je uvedena v poli `serverInfo.version` odpovědi na `initialize`. Ceny a dostupnost se mění bez vydání nové verze. Data jsou uvedena v českém čase.

## 2.47.0 (2026-12-31)

- `prepare_inquiry_form` nyní odkazuje na formulář v jazyce zadaném v `language`. Dosud odkaz vždy otevřel český formulář a `language` bylo uvedeno v poli `omitted`.
- `get_price_quote` u schůzky bez psa (`dogs` 0) nyní vrací cenu 0 Kč místo prázdného pole `quotes`.
- Popis pole `czkMax` uvádí, že horní cena může obsahovat příplatek za nekastrovaného psa nebo za štěně. Je to jediná změna v `tools/list`.

## 2.45.7 (2026-12-31)

- `tools/list` uvádí u celých čísel `minimum` a `maximum` a opakované části odpovědi vypisuje celé místo `$ref`. Přijímají se stejné dotazy a odpovědi se nemění.

## 2.45.0 (2026-12-29)

- `get_hotel_info` má dvě nová pole, `intactMaleSurchargeCzkPerDogPerDay` a `puppySurchargeCzkPerDogPerDay`. Tyto částky dřív stály jen v textu odpovědi.

## 2.43.0 (2026-12-29)

- `send_inquiry` a `prepare_inquiry_form` přijímají u každého psa (samce) nepovinnou odpověď `neutered` (`yes` nebo `no`), takže se na kastraci formulář člověka už neptá. V `tools/list` je to nové pole, nic dalšího se v něm nezměnilo.
- Odkaz na formulář s dalším termínem (`term2_date_from` a podobně), kterému datum chybí nebo ho formulář nepřijme, už o ten termín nepřijde; formulář se na datum zeptá.

## 2.42.0 (2026-12-28)

- U `check_availability` a `get_price_quote` nese odkaz `inquiry` nově i odpověď o agresivitě, kterou jste poslali, u `get_price_quote` také odpovědi o hárání `now`, `soon` a `male`. Formulář se na ně člověka už neptá. `tools/list` se nemění.
- Odkaz na formulář s `via=ai` se nově otevře na přehledu poptávky s cenou. Člověk ho tam zkontroluje a potom doplní jen to, co chybí.

## 2.37.3 (2026-12-27)

- V `send_inquiry` se nově přijme `newsletterOptOut` poslané jako text `"true"` nebo `"false"` a `dogs` poslané jako seznam zapsaný v textu JSON; dřív volání skončilo chybou `bad_value`. Jiný text se dál odmítne a seznam poslaný jako text má stejné meze jako seznam poslaný přímo. Totéž platí pro `dogs` v `prepare_inquiry_form`. `tools/list` je beze změny.

## 2.34.2 (2026-12-27)

- Celé číslo poslané jako text (`"1"`) se nově přijme jako číslo v `dogCount` u `send_inquiry` a `prepare_inquiry_form` a v `dogs` u `check_availability` a `get_price_quote`; dřív volání skončilo chybou `bad_value`. Meze se nezměnily. Chybějící `dogCount` nebo `confirmedByUser` se nově odmítne jako `required`, ne jako `bad_value`. `tools/list` je beze změny.

## 2.34.1 (2026-12-27)

- O záloze nově rozhoduje hodina: pobyt ji potřebuje, když je domluvená hodina příjezdu víc než 72 hodin po odeslání poptávky; bez domluvené hodiny se dál počítají celé dny. U příjezdu přesně 3 dny ode dneška vrací `get_price_quote` hodnotu `deposit: null` a podmínku uvádí text odpovědi. Říká to i popis pole `deposit` v `tools/list`; názvy a typy polí se nezměnily.

## 2.29.0 (2026-12-26)

- Text nástroje `get_hotel_info` nově uvádí věrnostní slevu: 10. pobyt klienta během jeho roku je o 10 % levnější, 25. pobyt o 20 % a 50. pobyt o 30 %. Neplatí pro VIP a pro dny od 23. 12. do 1. 1. a ze slev platí jen ta nejvyšší. `get_price_quote` ji nezapočítává, protože nástroje klienta neznají. Schémata nástrojů jsou beze změny.

## 2.28.0 (2026-12-26)

- Text nástroje `get_hotel_info` nově také říká, že zákazník bez účtu může během pobytu o totéž požádat v poptávkovém formuláři na `https://psihotelchyne.cz/poptavka`. Nástroje takovou žádost odeslat neumějí. Schémata nástrojů jsou beze změny.

## 2.27.0 (2026-12-26)

- Text nástroje `get_hotel_info` nově uvádí cenu procházky navíc mimo zahradu (200 Kč za procházku a psa) a videohovoru přes WhatsApp (50 Kč za hovor; u Deluxe je jeden za pobyt v ceně, u VIP všechny).
- Týž text říká, že zákazník s účtem může během pobytu na `https://psihotelchyne.cz/ucet` požádat o pozdější odjezd (nejvýš o 7 dní), videohovor, procházku navíc nebo koupel; hotel to potvrdí e-mailem. Nástroje takovou žádost odeslat neumějí. Schémata nástrojů jsou beze změny.

## 2.25.0 (2026-12-25)

- Permanentku na denní hlídání lze nově objednat i na webu hotelu, na stránce `/permanentka`; uvádí to i popis nástroje `get_hotel_info`. Nástroje samy permanentky dál neprodávají.

## 2.24.0 (2026-12-25)

- `get_hotel_info` nově vrací u služby `daycare` pole `passes`: předplacené permanentky pro jednoho určeného psa, každá s `entries` (počet vstupů), `priceCzk` a `validMonths`. Prodávají se telefonicky nebo na místě, ne přes tyto nástroje; `get_price_quote` dál vrací cenu jednotlivých dnů.

## 2.22.0 (2026-12-25)

- Pro poptávky odeslané od tohoto vydání platí ceník 6. Nové klíče pokojů `deluxe` a `suite_premium`; `suite` se nyní jmenuje Suite Classic. Přijímá je každé pole `variant`.
- `get_hotel_info` nově vrací `lengthDiscounts` (sleva za delší pobyt), `bathCzkPerStay` v `dogSizes` a `bathFromDays`, `lengthDiscount` a `takesPromo` v `rooms`.
- `get_price_quote` nově vrací `lengthDiscountPercent`, `lengthDiscountCzk` a `bathIncluded`. Sleva je z `czk` i `czkMax` už odečtená; placená koupel ve výpočtu není.
- `send_inquiry` a `prepare_inquiry_form` přijímají u každého psa nepovinnou odpověď `bath`.
- `surchargeCzkPerDogPerDay` je 50 u psa velikosti `medium` (dříve 100), 100 u psa velikosti `large` (dříve 150) a 150 u psa velikosti `giant` (dříve 200).

## 2.21.0 (2026-12-25)

- `get_price_quote` vrací v `deposit.percent` hodnotu 10, dříve 30. Kdy se záloha vybírá a kdy je splatná, se nemění. Pozdní zrušení nebo nenastoupení teď stojí běžný storno poplatek a zaplacená záloha se na něj započte; celé pravidlo uvádí `deposit.rule`.
- `surchargeCzkPerDogPerDay` v `get_hotel_info` je 150 u psa velikosti `large` (dříve 200) a 200 u psa velikosti `giant` (dříve 400). Rozpětí cen v `get_price_quote` tomu odpovídá.
- Obojí platí pro poptávky odeslané od 25. prosince 2026. Schémata nástrojů jsou beze změny.

## 2.14.0 (2026-12-22)

- `dogCount` v `send_inquiry` a `prepare_inquiry_form` přijímá jen 0 až 4 nebo `more` a `message` v `send_inquiry` nejvýše 2000 znaků. Vstupní schémata teď uvádějí limity, které formulář hotelu měl vždy, takže hodnota mimo ně je odmítnuta jako `bad_value`.
- `fullDays` je popsáno tak, jak funguje od verze 2.13.1: u denního hlídání a schůzky se ověřuje jen první den dotazu a den schůzky je uveden i tehdy, když ho její pravidla nedovolují. Ptejte se vždy na jeden den. Když dotaz zahrnuje více dní, text odpovědi uvede jediný den, který byl ověřen.
- Popisy polí `deposit`, `depositCzk`, `depositCzkMax`, `dueDays` a `allInclusive` odpovídají současnému pravidlu o záloze a procházkám navíc. `notOffered` už nezmiňuje dotaz na více termínů, který tyto nástroje nepřijímají. `bite` uvádí, že se nad 2 psy ignoruje.

## 2.13.2 (2026-12-19)

- `prepare_inquiry_form` také vynechá z odkazu `inquiry` promo kód, který vypadá jako telefonní číslo nebo e-mailová adresa (obsahuje `@` nebo alespoň šest číslic), a uvede `promoCode` v poli `omitted`.
- Kontrola jména psa, plemene a promo kódu započítává také znaky plné šířky (fullwidth) a číslice libovolného písma, takže i `+４２０ １２３ ４５６ ７８９` nebo `jana＠example.com` zůstane mimo odkaz. Schémata nástrojů jsou beze změny.

## 2.13.1 (2026-12-19)

- `prepare_inquiry_form` vynechá z odkazu `inquiry` jméno nebo plemeno psa, které vypadá jako telefonní číslo nebo e-mailová adresa (obsahuje `@` nebo alespoň šest číslic), a uvede jeho cestu v poli `omitted`, takže taková hodnota nikdy necestuje v odkazu.
- Horní hranice rozpětí v `get_price_quote` zohledňuje také příplatek za štěně do 12 měsíců, pokud odpověď ohledně hárání není uvedena nebo je `no` či `male`; text odpovědi zmiňuje nekastrovaného psa nebo štěně.
- U služby schůzky uvádí `fullDays` v nástroji `check_availability`, v části `availability` nástroje `get_price_quote` a v koncovém bodu REST pro dostupnost také ty z dotázaných dnů, které pravidla schůzky odmítají: neděle a dny dřívější než nejbližší možný termín schůzky. Schémata nástrojů jsou beze změny.

## 2.13.0 (2026-12-19)

- Nový nástroj pouze pro čtení `prepare_inquiry_form` vrací odkaz `inquiry` a cesty polí v `omitted`. Zájemce může formulář dokončit, aniž by asistentovi předával své kontaktní údaje.
- Asistenti si musí před vyžádáním kontaktních údajů vyžádat souhlas. Bez jasného souhlasu předají zájemci odkaz na formulář. Odeslání prostřednictvím `send_inquiry` nadále vyžaduje zvláštní schválení shrnutí poptávky. Jeho schéma je beze změny.
- Odkazy na formulář mohou přenášet údaje o psech, časy předání a vyzvednutí, další pobyty a promo kód. Formulář kontaktní údaje v URL ignoruje. Stávající odkazy nadále fungují.
- `check_availability`, `get_price_quote` a `prepare_inquiry_form` odmítají neznámé klíče podle názvu, aniž by vracely jejich hodnoty. Koncové body REST pro dostupnost a cenovou nabídku vracejí HTTP 400 s kódem `unknown_parameter` a názvem parametru.

## 2.12.0 (2026-12-18)

- Koncový bod `/mcp` kromě dříve podporovaných revizí protokolu MCP (2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05 a 2024-10-07) obsluhuje také revizi 2026-07-28. Klient žádající o verzi 2026-07-28 již není odmítnut chybou 400 a nemusí přecházet na starší `initialize`; starší klient dostává stejné odpovědi jako dříve.
- V revizi 2026-07-28 server nabízí stejné čtyři nástroje se stejnými schématy, stejné informace o serveru a stejné instrukce. Záznamy nástrojů neobsahují `execution` a každý výsledek `tools/call` přidává `resultType: "complete"`.
- Požadavek `subscriptions/listen` vrací 404 a `-32601 Method not found`: nástroje se za běhu serveru nemění, takže není co odebírat.

## 2.11.0 (2026-12-16)

- `get_price_quote`: záloha se řídí novým pravidlem hotelu uvedeným v `deposit.rule`. `deposit.dueDays` je počet dnů, které by skutečně zbývaly k úhradě, takže u blízkého příjezdu může být kratší. Popisy polí `deposit` a `depositCzk` v `tools/list` stále popisují předchozí pravidlo; řiďte se podle `deposit.rule`.
- `get_price_quote`: pokud je odpověď `heat` rovna `no`, text může dodat, že hárání, které skončilo krátce před pobytem, není v ceně započítáno.
- `get_hotel_info`: text uvádí příplatek za štěně a počet dnů po skončení hárání, které se ještě účtují.
- Nástroje nemají pole pro štěně ani pro ukončené hárání. Tyto skutečnosti uveďte do pole `message` v nástroji `send_inquiry`.

## 2.9.0 (2026-12-15)

- Odmítnuté volání nástroje vrací pouze text a `isError: true`, bez `structuredContent`. Klienti, kteří kontrolují `structuredContent` vůči výstupnímu schématu, již nehlásí chybu `-32602` místo skutečného důvodu.
- Odmítnuté volání `send_inquiry` ve svém textu vyjmenuje každý obsazený den a každou obsazenou hodinu.

## 2.8.0 (2026-12-12)

- `check_availability`: popis vysvětluje, že den chybějící v `fullDays` má volné místo, ale jiná pravidla jej přesto mohou vyloučit.
- `send_inquiry`: popisy polí uvádějí, které odpovědi o psovi jednotlivé služby vyžadují, a že vynechání `newsletterOptOut` zachová dřívější volbu zájemce.
- `get_price_quote`: přesnější popisy polí `depositCzk` a `depositCzkMax`.

## 2.7.10 (2026-12-12)

- Každý nástroj nese svůj název v `annotations.title`.
- `send_inquiry` má `destructiveHint: true`, protože opakovaná poptávka se sloučí s existující a `newsletterOptOut` může změnit dřívější volbu.

## 2.7.9 (2026-12-12)

- `send_inquiry`: popisy polí zájemce a psa včetně hmotnostních hranic velikostí psů.

## 2.7.7 (2026-12-11)

- `get_price_quote` vrací zálohu: `deposit` s jejím pravidlem a pole `depositCzk` a `depositCzkMax` pro každý pokoj.

## 2.7.5 (2026-12-11)

- `get_price_quote`: nové pole `heatSuppliesCzkMax` pro kalhotky a vložky, pole `why` s důvodem slovy u každé položky `notOffered` a pole `ask` s otázkou pro zájemce u každé položky `missing`.
- Texty vysvětlují, že výraz heat znamená hárající fenu.

## 2.7.1 (2026-12-11)

- `check_availability` vrací `notOffered`, tedy pokoje nebo službu, které hotel pro zadaná data a psy neprodává, a přijímá odpověď, zda je pes agresivní vůči jiným psům.
- `get_price_quote`: `czkMax` započítává nezodpovězenou velikost nebo odpověď ohledně hárání v nejdražší hodnotě; nové pole `sizeCzkMax`.
- `get_hotel_info` vrací příplatky za velikost a ceny kalhotek a vložek pro hárající fenu.

## 2.6.10 (2026-12-11)

- První veřejná verze: `get_hotel_info`, `check_availability`, `get_price_quote` a `send_inquiry` přes Streamable HTTP bez ověřování. Dávky JSON-RPC jsou odmítány se stavovým kódem 400.
