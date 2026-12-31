# Nástroje MCP

[English](../en/tools.md) · **Česky** · [Slovenčina](../sk/tools.md) · [Polski](../pl/tools.md) · [Deutsch](../de/tools.md) · [Українська](../uk/tools.md)

[Úvod](README.md) · [Připojení a příklady](connection.md) · [Průvodce pro agenty AI](agent-guide.md) · **Nástroje** · [Změny živého serveru](server-changelog.md) · [Historie vydání](release-changelog.md) · [Bezpečnost](security.md)



Sloupce Význam přebírají popisy ze schémat tam, kde jsou uvedeny.

Nástroje `check_availability`, `get_price_quote` a `prepare_inquiry_form` odmítnou neznámé parametry podle názvu, aniž by vrátily jejich hodnoty. Osobní údaje do těchto nástrojů ani do žádných odkazů neuvádějte.

Před vyžádáním jména, telefonního čísla nebo e-mailové adresy požádejte o souhlas s jejich použitím pro tuto poptávku. Bez jasného souhlasu předejte zájemci odkaz z nástroje `prepare_inquiry_form`, aby si kontaktní údaje zadal sám. Se souhlasem před voláním `send_inquiry` ještě zvlášť požádejte o schválení vyplněného shrnutí. Server nemůže ověřit, zda byl souhlas vyžádán. Pole `confirmedByUser` vyjadřuje pouze schválení samotné poptávky.

## `get_hotel_info`

**Informace o hotelu**

Vrací služby hotelu, pokoje s cenami za 24 hodin v CZK, velikostní kategorie psů, pravidlo sezóny a příplatky, kontaktní údaje a odkazy na poptávkový formulář, ceník a podmínky. Pouze pro čtení; nic se nerezervuje.

Anotace jsou `readOnlyHint: true`, `destructiveHint: false` a `openWorldHint: false`.

### Parametry

Tento nástroj přijímá prázdný objekt.

### Výstup

| Pole | Typ | Význam |
| --- | --- | --- |
| `name` | string | |
| `address` | string | |
| `phone` | string | |
| `email` | string | |
| `whatsapp` | string | |
| `facebook` | string | |
| `instagram` | string | |
| `currency` | string (`CZK`) | |
| `services` | array of objects | |
| `rooms` | array of objects | |
| `dogSizes` | array of objects | |
| `lengthDiscounts` | array of objects | Stupně slevy za delší pobyt, prázdné, když sleva neplatí. Nevztahuje se na VIP ani na dny sezóny a nikdy se nesčítá se slevovým kódem. |
| `season` | object | Sezóna trvá od fromMonthDay do toMonthDay včetně, přes přelom roku. |
| `heatSurchargeCzkPerDogPerDay` | number | |
| `intactMaleSurchargeCzkPerDogPerDay` | number | Příplatek za nekastrovaného samce za den pobytu v CZK; na fenu se nikdy nevztahuje. VIP ho má v ceně a denní hlídání ho neúčtuje. 0 znamená, že takový příplatek není. |
| `puppySurchargeCzkPerDogPerDay` | number | Příplatek za štěně do 12 měsíců za den pobytu v CZK, k tomu příplatek za velikost, nikdy ne zároveň s příplatkem za nekastrovaného samce. VIP ho má v ceně a denní hlídání ho neúčtuje. 0 znamená, že takový příplatek není. |
| `padCzk` | number | Cena jedné vložky pro hárající fenu v CZK. |
| `padsPerDayMin` | number | Nejnižší počet vložek, který hárající fena za den potřebuje. |
| `padsPerDayMax` | number | Nejvyšší počet vložek, který hárající fena za den potřebuje. |
| `links` | object | |

### Pole v každé položce `services[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `key` | string (`stay`, `daycare`, `meeting`) | |
| `free` | boolean | |
| `hasRoomTiers` | boolean | True, pokud se pobyt objednává podle kategorie pokoje; ceny jsou v rooms. |
| `multiDay` | boolean | |
| `bookedByTheHour` | boolean | |
| `priceCzkPerDog` | number or null | Cena za psa u služby bez kategorií pokojů; null pro pobyt a pro bezplatnou službu. |
| `soldInSeason` | boolean | False, pokud formulář tuto službu v sezóně odmítá; u pobytu viz rooms[].soldInSeason. |
| `passes` | array of objects | Předplacené permanentky pro jednoho určeného psa, objednávané na webu hotelu, telefonicky nebo na místě, ne přes tyto nástroje; platí ode dne zaplacení. |

### Pole v každé položce `services[].passes[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `entries` | number | |
| `priceCzk` | number | |
| `validMonths` | number | |

### Pole v každé položce `rooms[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `key` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) | |
| `name` | string | |
| `priceCzkPer24h` | number | |
| `dogsCovered` | number | Kolik psů z jedné domácnosti cena zahrnuje. |
| `walksPerDay` | number | |
| `dailyPhoto` | boolean | |
| `bathFromDays` | integer | Nejkratší délka pobytu v účtovaných dnech, od které je jedna koupel pro každého psa v ceně pokoje; pole chybí, když se koupel platí zvlášť. |
| `lengthDiscount` | boolean | Zda se na tento pokoj vztahuje sleva za delší pobyt. |
| `takesPromo` | boolean | Zda lze na pobyt v tomto pokoji uplatnit slevový kód. |
| `allInclusive` | boolean | True, pokud pokoj zahrnuje všechny příplatky. Procházky navíc nad rámec walksPerDay se i nadále účtují zvlášť. |
| `wholeHouse` | boolean | True, pokud rezervace na dané dny zabere celý dům. |
| `soldInSeason` | boolean | |

### Pole v každé položce `dogSizes[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `key` | string (`small`, `medium`, `large`, `giant`) | |
| `fromKg` | number | Velikost začíná nad touto hmotností. |
| `toKg` | number or null | Velikost končí na této hmotnosti včetně; null znamená bez horní hranice. |
| `surchargeCzkPerDogPerDay` | number | Příplatek za velikost na psa a den v CZK. |
| `heatPantiesCzkPerStay` | number | Kalhotky pro hárající fenu této velikosti, účtované jednou za pobyt, v CZK. |
| `bathCzkPerStay` | number | Jedna koupel psa této velikosti (šampon, vysušení a vykartáčování, bez stříhání), účtovaná jednou za pobyt v CZK, když není v ceně. |

### Pole v každé položce `lengthDiscounts[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `fromDays` | integer | Nejnižší počet nepřerušených účtovaných dní pro tuto slevu. |
| `percent` | number | Procentní sleva na celý pobyt. |

### Pole v `season`

| Pole | Typ | Význam |
| --- | --- | --- |
| `fromMonthDay` | string | |
| `toMonthDay` | string | |
| `surchargeCzkPerDogPerDay` | number | |

### Pole v `links`

| Pole | Typ | Význam |
| --- | --- | --- |
| `inquiryForm` | string | |
| `priceList` | string | |
| `terms` | string | |
| `privacy` | string | |
| `openapi` | string | |
| `llmsTxt` | string | |

## `check_availability`

**Kontrola dostupnosti**

Sděluje, které dny v zadaném rozmezí dat jsou pro danou službu obsazené nebo zavřené. fullDays uvádí zavřené a plné dny: den, který v něm chybí, je otevřený a má volné místo, ale pravidla níže jej přesto mohou vyloučit. occupancy je přibližná úroveň (low, medium nebo high), nebo null. U denního hlídání a hodinové schůzky se ověřuje jen první den rozmezí, proto se ptejte vždy na jeden den. U schůzky ho fullDays uvede i tehdy, když ho pravidla schůzky nedovolují, a takenHours uvádí jeho obsazené časy začátku. Schůzka vyžaduje den od zítřka dále, který není neděle, a čas začátku od 10:00 do 18:00, který není v takenHours. notOffered uvádí pokoje nebo celou službu, které hotel pro tyto termíny, tento počet psů nebo pro psa agresivního vůči jiným psům neprodává; nikdy je nenabízejte, a to ani ve dnech, které v fullDays chybí. Odpověď obsahuje odkaz na předvyplněný formulář nezávazné poptávky. Pouze pro čtení; nic se nerezervuje.

Anotace jsou `readOnlyHint: true`, `destructiveHint: false` a `openWorldHint: false`.

### Parametry

| Parametr | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `service` | string | Ne | `stay`, `daycare`, `meeting` | Služba; vynechání znamená stay (pobyt). |
| `variant` | string | Ne | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Varianta pokoje. |
| `from` | string | Ano | | První den, YYYY-MM-DD. |
| `to` | string | Ano | | Poslední den, YYYY-MM-DD. |
| `dogs` | integer | Ne | | Počet psů; vynechání znamená jednoho. |
| `sizes` | array of strings | Ne | Každá položka je `small`, `medium`, `large`, `giant` nebo `""`. | Velikost každého psa v pořadí; prázdná položka znamená neznámá. |
| `bite` | array of strings | Ne | Každá položka je `no`, `yes` nebo `""`. | Zda byl každý pes někdy agresivní vůči jiným psům, v pořadí, jak uvedl zájemce; prázdná položka znamená nezodpovězeno. Pro 1 až 2 psy odpověď yes omezuje pobyt pouze na variantu VIP. Nad 2 psy je tato odpověď ignorována; podrobnosti projednejte s hotelem telefonicky. |

### Výstup

| Pole | Typ | Význam |
| --- | --- | --- |
| `fullDays` | array of strings | Data, která jsou obsazená nebo zavřená, YYYY-MM-DD; u denního hlídání a schůzky se ověřuje jen první den dotazu a den schůzky je uveden i tehdy, když ho její pravidla nedovolují. |
| `occupancy` | string (`low`, `medium`, `high`) or null | Přibližná úroveň obsazenosti, nebo null, pokud není k dispozici. |
| `takenHours` | array of strings | Obsazené časy začátku schůzky, HH:MM. |
| `notOffered` | array of objects | Pokoje nebo celá služba, které hotel pro tyto termíny, tento počet psů nebo pro psa agresivního vůči jiným psům neprodává, vždy s důvodem. |
| `inquiry` | string | Odkaz na předvyplněný poptávkový formulář, pokud je k dispozici. |

### Pole v každé položce `notOffered[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Odmítnutý klíč pokoje, nebo null, pokud není dostupná celá služba. |
| `reason` | string (`season_variant`, `variant_dogs`, `season_service`, `vip_only`) | Kód vysvětlující, proč nabídka není dostupná. |
| `term` | integer | Pořadí odmítnutého termínu v seznamu termínů, 1 = první; pouze při dotazu na více termínů. |

## `get_price_quote`

**Získání orientační cenové nabídky**

Uvádí orientační cenu za nabízený pokoj nebo za službu bez pokojů (rozpětí od czk do czkMax) pro zadaná data, počet psů a, pokud jsou známy, velikost, odpověď ohledně hárání a odpověď ohledně agrese vůči psům u každého psa, spolu s dostupností pro stejná data. Zeptejte se zájemce na velikosti a odpovědi ohledně hárání; seznam missing uvádí, co ještě zůstává nezodpovězené. Cena je orientační a konečnou cenu potvrdí hotel. Pouze pro čtení; nic se nerezervuje. Výraz heat znamená hárající fenu (říje, česky: hárání), nikdy ne počasí.

Anotace jsou `readOnlyHint: true`, `destructiveHint: false` a `openWorldHint: false`.

### Parametry

| Parametr | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `service` | string | Ne | `stay`, `daycare`, `meeting` | Služba; vynechání znamená stay (pobyt). |
| `variant` | string | Ne | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Varianta pokoje. |
| `from` | string | Ano | | První den, YYYY-MM-DD. |
| `to` | string | Ano | | Poslední den, YYYY-MM-DD. |
| `dogs` | integer | Ne | | Počet psů; vynechání znamená jednoho. |
| `sizes` | array of strings | Ne | Každá položka je `small`, `medium`, `large`, `giant` nebo `""`. | Velikost každého psa v pořadí; prázdná položka znamená neznámá. |
| `bite` | array of strings | Ne | Každá položka je `no`, `yes` nebo `""`. | Zda byl každý pes někdy agresivní vůči jiným psům, v pořadí, jak uvedl zájemce; prázdná položka znamená nezodpovězeno. Pro 1 až 2 psy odpověď yes omezuje pobyt pouze na variantu VIP. Nad 2 psy je tato odpověď ignorována; podrobnosti projednejte s hotelem telefonicky. |
| `heat` | array of strings | Ne | Každá položka je `now`, `soon`, `no`, `male`, `unknown` nebo `""`. | Odpověď ohledně hárání pro každého psa v pořadí; prázdná položka znamená nezodpovězeno. Výraz heat znamená hárající fenu (říje, česky: hárání), nikdy ne počasí. |

### Výstup

| Pole | Typ | Význam |
| --- | --- | --- |
| `service` | string (`stay`, `daycare`, `meeting`) | Požadovaná služba. |
| `from` | string | První datum, YYYY-MM-DD. |
| `to` | string | Poslední datum, YYYY-MM-DD. |
| `dogs` | number | Počet psů v dotazu. |
| `currency` | string (`CZK`) | Měna cen. |
| `indicative` | boolean (`true`) | Nabídka je orientační a nic nerezervuje. |
| `quotes` | array of objects | Orientační ceny pro nabízené pokoje nebo službu. |
| `notOffered` | array of objects | Pokoje nebo celá služba, které hotel pro tyto termíny, tento počet psů nebo pro psa agresivního vůči jiným psům neprodává, vždy s důvodem. Každá položka obsahuje why, tedy důvod slovy; reason je jeho kód. |
| `missing` | array of objects | Psi, jejichž velikost nebo odpověď ohledně hárání nebyla uvedena. Jejich nezodpovězené odpovědi se v czk započítávají jako nejlevnější a v czkMax jako nejdražší; zeptejte se zájemce a pro přesnější rozpětí se dotažte znovu. Každá položka obsahuje ask, tedy otázku, kterou máte zájemci položit. |
| `deposit` | object or null | Záloha za pobyt, pokud se poptávka dnes odešle i potvrdí. Pokud má alespoň jeden pokoj cenu, null znamená, že se záloha nepožaduje. Výjimkou je příjezd přesně 3 dny ode dneška, kde se požaduje, když je domluvená hodina příjezdu víc než 72 hodin po odeslání poptávky. Pokud žádný pokoj cenu nemá, null o záloze nic nevypovídá. Řiďte se podle deposit.rule a [platných podmínek](https://psihotelchyne.cz/podminky-pobytu). |
| `availability` | object | Dostupnost pro stejná data. |
| `inquiry` | string or null | Odkaz na předvyplněný poptávkový formulář, nebo null, pokud není k dispozici. |

### Pole v každé položce `quotes[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Klíč pokoje, nebo null u služby bez pokojů. |
| `depositCzk` | number or null | Nejnižší orientační záloha v CZK za tento pokoj, pokud se poptávka dnes odešle i potvrdí. Použijte vrácenou částku a deposit.rule. Null, pokud se záloha nepožaduje. |
| `depositCzkMax` | number or null | Nejvyšší orientační záloha v CZK za tento pokoj, pokud se poptávka dnes odešle i potvrdí. Použijte vrácenou částku. Nepočítejte ji z czkMax. Příplatky za nekastrovaného psa a za štěně v ní nejsou započteny a skutečnou zálohu zvyšují. Null, pokud se záloha nepožaduje. |
| `czk` | number | Nejnižší orientační cena celého pobytu v CZK. Nezodpovězená velikost nebo odpověď ohledně hárání se započítává jako nejlevnější varianta. Cena je rozpětí od czk do czkMax; konečnou cenu potvrdí hotel. |
| `czkMax` | number | Nejvyšší orientační cena celého pobytu v CZK. Nezodpovězená velikost nebo odpověď ohledně hárání se započítává jako nejdražší varianta. Může obsahovat i příplatek za nekastrovaného psa nebo za štěně, na které se tento dotaz neptá, takže může být vyšší než czk, i když je missing prázdné. Rovná se czk, když je range false. |
| `range` | boolean | Zda maximální cena převyšuje minimální cenu. |
| `days` | number | Počet účtovaných dnů. |
| `unitCzk` | number | Základní cena v CZK za den: za účtovaný pokoj u pobytu (pokoj může zahrnovat více než jednoho psa), za psa u denního hlídání a nula u bezplatné schůzky. |
| `seasonCzk` | number | Příplatek za sezónu zahrnutý v minimální ceně v CZK. |
| `sizeCzk` | number | Příplatek za velikost zahrnutý v minimální ceně v CZK. |
| `sizeCzkMax` | number | Příplatek za velikost zahrnutý v czkMax. Nezodpovězená velikost se započítává jako nejdražší varianta. |
| `heatCzkMax` | number | Příplatek za hárání zahrnutý v czkMax. Výraz heat znamená hárající fenu (říje, česky: hárání), nikdy ne počasí. Kalhotky a vložky nejsou jeho součástí; ty jsou v heatSuppliesCzkMax. |
| `heatSuppliesCzkMax` | number | Kalhotky a vložky pro hárající fenu, zahrnuté v czkMax a nikoli v heatCzkMax. |
| `lengthDiscountPercent` | number | Procento slevy za delší pobyt, které je v ceně už započtené, nebo nula, když žádná neplatí. |
| `lengthDiscountCzk` | number | Sleva za delší pobyt v CZK, už odečtená z nejnižší ceny czk, nebo nula bez slevy. |
| `bathIncluded` | boolean | Zda je při této délce pobytu jedna koupel každého psa v ceně pokoje; placená koupel ve výpočtu ceny není. |
| `allInclusive` | boolean | Zda je vybraný pokoj all-inclusive. |

### Pole v každé položce `notOffered[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Odmítnutý klíč pokoje, nebo null, pokud není dostupná celá služba. |
| `reason` | string (`season_variant`, `variant_dogs`, `season_service`, `vip_only`) | Kód vysvětlující, proč nabídka není dostupná. |
| `term` | integer | Pořadí odmítnutého termínu v seznamu termínů, 1 = první; pouze při dotazu na více termínů. |
| `why` | string | Důvod slovy; reason je jeho kód. |

### Pole v každé položce `missing[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `dog` | number | Pořadí psa, počínaje od 1. |
| `field` | string (`size`, `heat`) | Nezodpovězené pole. |
| `ask` | string | Otázka, kterou máte zájemci položit, abyste tuto odpověď získali. |

### Pole v `deposit`

| Pole | Typ | Význam |
| --- | --- | --- |
| `percent` | number | Procento zálohy. |
| `dueDays` | number | Skutečný počet dnů zbývajících k úhradě po vyžádání zálohy. Lhůta splatnosti může být kratší, pokud se blíží datum příjezdu. |
| `rule` | string | Pravidla pro zálohu a storno. |

### Pole v `availability`

| Pole | Typ | Význam |
| --- | --- | --- |
| `fullDays` | array of strings | Data, která jsou obsazená nebo zavřená, YYYY-MM-DD; u denního hlídání a schůzky se ověřuje jen první den dotazu a den schůzky je uveden i tehdy, když ho její pravidla nedovolují. |
| `occupancy` | string (`low`, `medium`, `high`) or null | Přibližná úroveň obsazenosti, nebo null, pokud není k dispozici. |
| `takenHours` | array of strings | Obsazené časy začátku schůzky, HH:MM. |
| `notOffered` | array of objects | Pokoje nebo celá služba, které hotel pro tyto termíny, tento počet psů nebo pro psa agresivního vůči jiným psům neprodává, vždy s důvodem. |

## `prepare_inquiry_form`

**Příprava poptávkového formuláře**

Sestaví odkaz na hotelový formulář pouze z údajů o pobytu. Nikdy nevkládejte kontaktní údaje zájemce. Předejte zájemci vrácený odkaz beze změny a upozorněte jej na případná vynechaná pole. Kontaktní údaje doplní a formulář odešle zájemce sám. Pouze pro čtení. Nic se neodesílá ani nerezervuje.

Anotace jsou `readOnlyHint: true`, `destructiveHint: false` a `openWorldHint: false`.

Tento nástroj použijte, pokud zájemce chce poptávku odeslat sám nebo nedal jasný souhlas se sdílením kontaktních údajů. Pokládejte vždy jednu otázku a nabídněte dostupné možnosti. Přeskočte vše, co již bylo zodpovězeno. Na časy, další pobyty a promo kód se ptejte pouze na vyžádání.

Odkaz obsahuje poskytnuté údaje o psech a promo kód přímo v URL adrese. Uchovejte jej v soukromí. Zájemce může další data a datum ukončení hárání doplnit přímo ve formuláři. Tato pole jsou mimo vstupní schéma nástroje. Formulář při otevření zkontroluje dostupnost. Hotel ověří slevovou akci při odeslání poptávky.

### Parametry

| Parametr | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `service` | string | Ne | `stay`, `daycare`, `meeting` | Vynechání znamená pobyt, pro který je vyžadována hodnota variant. |
| `from` | string | Ano | Do 4000 znaků | První den, YYYY-MM-DD. |
| `to` | string | Ne | Do 4000 znaků | Poslední den, YYYY-MM-DD. Vynechá se u jednoho dne. |
| `variant` | string | Ne | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Povinný klíč pokoje pro pobyt; u 1 až 2 psů zvolte vip, pokud je některý pes agresivní vůči jiným psům. U ostatních služeb vynechte. |
| `dogCount` | integer or string | Ano | Celé číslo od 0 do 4 nebo řetězec `more`. | Celé číslo od 0 do 4 podle pravidel služby; 0 je určeno pro schůzku. „more“ znamená více než 2 psy. Nad 2 psy jsou záznamy o psech ignorovány a podrobnosti se s hotelem domlouvají telefonicky. |
| `dogs` | array of objects | Ano | Do 4 položek | Záznamy o psech v pořadí, od nuly do 4. Záznamy se čtou pouze pro 1 až 2 psy; nad 2 psy, včetně „more“, jsou ignorovány a podrobnosti se s hotelem domlouvají telefonicky. |
| `arrivalTime` | string | Ne | Do 4000 znaků | Čas předání jako celá hodina od 08:00 do 20:00, nebo prázdný řetězec při pozdější domluvě. Povinné pro denní hlídání; pro schůzku použijte hodinu začátku od 10:00 do 18:00. |
| `departureTime` | string | Ne | Do 4000 znaků | Čas vyzvednutí jako celá hodina od 08:00 do 20:00, nebo prázdný řetězec při pozdější domluvě. Povinné pro denní hlídání a striktně po čase předání; pro schůzku ponechte prázdné. |
| `language` | string | Ne | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | Jazyk poptávky; výchozí je výchozí jazyk webu. |
| `promoCode` | string | Ne | Do 80 znaků | Volitelný promo kód poskytnutý zájemcem. |

### Pole v každé položce `dogs[]`

| Parametr | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `name` | string | Ano | Do 60 znaků | Jméno psa. |
| `breed` | string | Ano | Do 80 znaků | Plemeno psa tak, jak jej uvedl zájemce. |
| `size` | string | Ne | `small`, `medium`, `large`, `giant` | Velikost podle hmotnosti, nikoli podle plemene: small: do 10 kg včetně; medium: nad 10 kg do 20 kg včetně; large: nad 20 kg do 30 kg včetně; giant: nad 30 kg. Povinné pro pobyt s 1 až 2 psy, pokud velikost jednoznačně neurčuje plemeno; u křížence nebo plemene, jehož standard přesahuje hranici velikosti, tomu tak není, proto se v případě pochybností zeptejte na hmotnost a odešlete příslušnou velikost. Velikost pod standardem plemene se považuje za chybějící. Není povinné pro denní hlídání ani pro schůzku. |
| `sex` | string | Ne | `male`, `female` | Pohlaví psa. Samec se pro výpočet ceny bere jako heat: male. |
| `neutered` | string | Ne | `no`, `yes` | Je tento pes (samec) kastrovaný? Čte se jen s pohlavím male; formulář se na to ptá jen u pobytu. Nekastrovaný pes může stát za den pobytu víc, proto se zájemce zeptejte a nikdy to nehádejte. |
| `heat` | string | Ne | `now`, `soon`, `no`, `male`, `unknown` | Hárání feny: now znamená, že nyní hárá, soon znamená možná během pobytu, no znamená nehárá, male znamená pes (samec), unknown znamená, že zájemce neví. |
| `bite` | string | Ne | `no`, `yes` | Byl pes někdy agresivní vůči jiným psům? Povinné pro pobyt a denní hlídání s 1 až 2 psy; volitelné pro schůzku. Pro 1 až 2 psy odpověď yes omezuje pobyt pouze na variantu VIP. Nad 2 psy je tato odpověď ignorována; podrobnosti projednejte s hotelem telefonicky. |
| `biteDog` | string | Ne | `no`, `yes` | Pokousal pes někdy cizího psa? Dotaz se pokládá pouze poté, co je bite yes; poté je povinné pro pobyt a denní hlídání s 1 až 2 psy. |
| `bath` | string | Ne | `no`, `yes` | Nepovinná koupel tohoto psa během pobytu (šampon, vysušení a vykartáčování, bez stříhání; jednou za pobyt, zdarma ve variantách a délkách pobytu, které ji zahrnují, jinak účtovaná podle velikosti). Jen pro pobyt s 1 až 2 psy; u denního hlídání se domlouvá telefonicky a tato odpověď se ignoruje. Nikdy ji neodhadujte, zeptejte se člověka. |

### Výstup

| Pole | Typ | Význam |
| --- | --- | --- |
| `inquiry` | string | Odkaz na hotelový formulář s přijatými údaji o pobytu. Nic nebylo odesláno. |
| `omitted` | array of strings | Cesty poskytnutých polí, které odkaz na formulář nemohl přenést. Zkontrolujte je přímo ve formuláři. |

Odkaz otevře formulář v jazyce zadaném v `language`, jinak v češtině. Cesty u psů používají indexování od nuly, například `dogs[0].biteDog`.

## `send_inquiry`

**Odeslání nezávazné poptávky**

Odešle nezávaznou poptávku do hotelu za osobu, za kterou jednáte. Nejedná se o rezervaci a nic se tím nerezervuje; hotel odpoví telefonicky nebo e-mailem. Volejte jej až poté, co zájemce schválí shrnutí poptávky, a teprve tehdy nastavte confirmedByUser na true. Telefonní číslo a e-mail zájemce jsou povinné. Popisy polí uvádějí, které odpovědi o psovi jednotlivé služby vyžadují; odmítnutí vyjmenuje všechna pole, která ještě chybí. Odpovědi ohledně povahy, kousání a hárání musí pocházet od zájemce. Zeptejte se, zda si přeje dostávat novinky hotelu e-mailem, a pokud ne, nastavte newsletterOptOut na true. Odmítnutí je chyba, která uvádí pole k opravě nebo dobu, po kterou je nutné vyčkat.

**Nevolejte `send_inquiry` pro testování. Odešle do hotelu skutečnou poptávku.**

Anotace jsou `readOnlyHint: false`, `destructiveHint: true` a `openWorldHint: false`. Nástroj je označen jako destruktivní, protože opakovaná poptávka se sloučí s existující poptávkou v hotelu a `newsletterOptOut` mění nastavení odběru novinek stávajícího klienta.

### Parametry

| Parametr | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `confirmedByUser` | boolean | Ano | `true` | Musí být true: zájemce požádal o odeslání této poptávky a schválil její obsah. |
| `name` | string | Ano | Do 120 znaků | Jméno osoby podávající poptávku. |
| `phone` | string | Ano | Do 40 znaků | Telefonní číslo zájemce pro odpověď hotelu. |
| `email` | string | Ano | Do 160 znaků | E-mailová adresa zájemce pro odpověď hotelu: platná adresa o délce nejvýše 160 znaků. |
| `service` | string | Ne | `stay`, `daycare`, `meeting` | Vynechání znamená pobyt, pro který je vyžadována hodnota variant. |
| `from` | string | Ano | Do 4000 znaků | První den, YYYY-MM-DD. |
| `to` | string | Ne | Do 4000 znaků | Poslední den, YYYY-MM-DD. Vynechá se u jednoho dne. |
| `variant` | string | Ne | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Povinný klíč pokoje pro pobyt; u 1 až 2 psů zvolte vip, pokud je některý pes agresivní vůči jiným psům. U ostatních služeb vynechte. |
| `dogCount` | integer or string | Ano | Celé číslo od 0 do 4 nebo řetězec `more`. | Celé číslo od 0 do 4 podle pravidel služby; 0 je určeno pro schůzku. „more“ znamená více než 2 psy. Nad 2 psy jsou záznamy o psech ignorovány a podrobnosti se s hotelem domlouvají telefonicky. |
| `dogs` | array of objects | Ano | Do 4 položek | Záznamy o psech v pořadí, od nuly do 4. Záznamy se čtou pouze pro 1 až 2 psy; nad 2 psy, včetně „more“, jsou ignorovány a podrobnosti se s hotelem domlouvají telefonicky. |
| `arrivalTime` | string | Ne | Do 4000 znaků | Čas předání jako celá hodina od 08:00 do 20:00, nebo prázdný řetězec při pozdější domluvě. Povinné pro denní hlídání; pro schůzku použijte hodinu začátku od 10:00 do 18:00. |
| `departureTime` | string | Ne | Do 4000 znaků | Čas vyzvednutí jako celá hodina od 08:00 do 20:00, nebo prázdný řetězec při pozdější domluvě. Povinné pro denní hlídání a striktně po čase předání; pro schůzku ponechte prázdné. |
| `message` | string | Ne | Do 2000 znaků | Volitelná zpráva pro hotel, nejvýše 2000 znaků. |
| `language` | string | Ne | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | Jazyk poptávky; výchozí je výchozí jazyk webu. |
| `promoCode` | string | Ne | Do 80 znaků | Volitelný promo kód poskytnutý zájemcem. |
| `newsletterOptOut` | boolean | Ne | `true`, `false` | True odhlásí zájemce z odběru novinek hotelu e-mailem. False nebo vynechání neodešle žádnou volbu, takže zůstane zachována dřívější volba zájemce: osoba, která se dříve odhlásila, zůstává odhlášená. |

### Pole v každé položce `dogs[]`

| Parametr | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `name` | string | Ano | Do 60 znaků | Jméno psa. |
| `breed` | string | Ano | Do 80 znaků | Plemeno psa tak, jak jej uvedl zájemce. |
| `size` | string | Ne | `small`, `medium`, `large`, `giant` | Velikost podle hmotnosti, nikoli podle plemene: small: do 10 kg včetně; medium: nad 10 kg do 20 kg včetně; large: nad 20 kg do 30 kg včetně; giant: nad 30 kg. Povinné pro pobyt s 1 až 2 psy, pokud velikost jednoznačně neurčuje plemeno; u křížence nebo plemene, jehož standard přesahuje hranici velikosti, tomu tak není, proto se v případě pochybností zeptejte na hmotnost a odešlete příslušnou velikost. Velikost pod standardem plemene se považuje za chybějící. Není povinné pro denní hlídání ani pro schůzku. |
| `sex` | string | Ne | `male`, `female` | Pohlaví psa. Samec se pro výpočet ceny bere jako heat: male. |
| `neutered` | string | Ne | `no`, `yes` | Je tento pes (samec) kastrovaný? Čte se jen s pohlavím male; formulář se na to ptá jen u pobytu. Nekastrovaný pes může stát za den pobytu víc, proto se zájemce zeptejte a nikdy to nehádejte. |
| `heat` | string | Ne | `now`, `soon`, `no`, `male`, `unknown` | Hárání feny: now znamená, že nyní hárá, soon znamená možná během pobytu, no znamená nehárá, male znamená pes (samec), unknown znamená, že zájemce neví. |
| `bite` | string | Ne | `no`, `yes` | Byl pes někdy agresivní vůči jiným psům? Povinné pro pobyt a denní hlídání s 1 až 2 psy; volitelné pro schůzku. Pro 1 až 2 psy odpověď yes omezuje pobyt pouze na variantu VIP. Nad 2 psy je tato odpověď ignorována; podrobnosti projednejte s hotelem telefonicky. |
| `biteDog` | string | Ne | `no`, `yes` | Pokousal pes někdy cizího psa? Dotaz se pokládá pouze poté, co je bite yes; poté je povinné pro pobyt a denní hlídání s 1 až 2 psy. |
| `bath` | string | Ne | `no`, `yes` | Nepovinná koupel tohoto psa během pobytu (šampon, vysušení a vykartáčování, bez stříhání; jednou za pobyt, zdarma ve variantách a délkách pobytu, které ji zahrnují, jinak účtovaná podle velikosti). Jen pro pobyt s 1 až 2 psy; u denního hlídání se domlouvá telefonicky a tato odpověď se ignoruje. Nikdy ji neodhadujte, zeptejte se člověka. |

### Výstup

| Pole | Typ | Význam |
| --- | --- | --- |
| `inquiryNumber` | number or null | Číslo nové poptávky; u opakované poptávky dřívější číslo poptávky; null, pokud byla uložena do záložního úložiště. |
| `repeated` | boolean | True, pokud byla poptávka rozpoznána jako opakovaná. |
| `promo` | string (`applied`, `not_applied`, `not_requested`) | Výsledek slevové akce: applied, not_applied, nebo not_requested, pokud nebyl zpracován žádný kód, včetně opakovaných poptávek. |
