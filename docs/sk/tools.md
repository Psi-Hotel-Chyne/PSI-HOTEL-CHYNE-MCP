# Nástroje MCP

[English](../en/tools.md) · [Česky](../cs/tools.md) · **Slovenčina** · [Polski](../pl/tools.md) · [Deutsch](../de/tools.md) · [Українська](../uk/tools.md)

[Úvod](README.md) · [Pripojenie a príklady](connection.md) · [Príručka pre agentov AI](agent-guide.md) · **Nástroje** · [Zmeny živého servera](server-changelog.md) · [História vydaní](release-changelog.md) · [Bezpečnosť](security.md)



Stĺpce s významom preberajú opisy zo schém, ak sú uvedené.

`check_availability`, `get_price_quote` a `prepare_inquiry_form` odmietnu neznáme parametre podľa názvu bez toho, aby vrátili ich hodnoty. Do týchto nástrojov ani do žiadnych odkazov nevkladajte osobné údaje.

Predtým, než požiadate o meno, telefónne číslo alebo e-mailovú adresu, požiadajte o súhlas s ich použitím pre tento dopyt. Bez jasného „áno“ dajte osobe odkaz z nástroja `prepare_inquiry_form`, aby mohla svoje kontaktné údaje zadať sama. So súhlasom si pred volaním `send_inquiry` osobitne vyžiadajte schválenie vyplneného súhrnu. Server nemôže overiť, či bol súhlas vyžiadaný. `confirmedByUser` označuje iba schválenie dopytu.

## `get_hotel_info`

**Informácie o hoteli**

Vracia služby hotela, jeho izby s cenami za 24 hodín v CZK, veľkostné triedy psov, pravidlo sezóny a príplatky, kontaktné údaje a odkazy na formulár dopytu, cenník a podmienky. Iba na čítanie; nič sa nerezervuje.

Anotácie sú `readOnlyHint: true`, `destructiveHint: false` a `openWorldHint: false`.

### Parametre

Tento nástroj prijíma prázdny objekt.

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
| `lengthDiscounts` | array of objects | Stupne zľavy za dlhší pobyt, prázdne, keď zľava neplatí. Nevzťahuje sa na VIP ani na dni sezóny a nikdy sa nesčítava so zľavovým kódom. |
| `season` | object | Sezóna trvá od fromMonthDay do toMonthDay vrátane, aj cez prelom roka. |
| `heatSurchargeCzkPerDogPerDay` | number | |
| `intactMaleSurchargeCzkPerDogPerDay` | number | Príplatok za nekastrovaného samca za deň pobytu v CZK; na suku sa nikdy nevzťahuje. VIP ho má v cene a denné opatrovanie ho neúčtuje. 0 znamená, že taký príplatok nie je. |
| `puppySurchargeCzkPerDogPerDay` | number | Príplatok za šteňa do 12 mesiacov za deň pobytu v CZK, k tomu príplatok za veľkosť, nikdy nie zároveň s príplatkom za nekastrovaného samca. VIP ho má v cene a denné opatrovanie ho neúčtuje. 0 znamená, že taký príplatok nie je. |
| `padCzk` | number | Cena jednej vložky pre suku v háraní, v CZK. |
| `padsPerDayMin` | number | Najmenší počet vložiek, ktoré suka v háraní potrebuje za deň. |
| `padsPerDayMax` | number | Najväčší počet vložiek, ktoré suka v háraní potrebuje za deň. |
| `links` | object | |

### Polia v každej položke `services[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `key` | string (`stay`, `daycare`, `meeting`) | |
| `free` | boolean | |
| `hasRoomTiers` | boolean | Platí, keď sa pobyt objednáva v kategórii izby; ceny sú v poli rooms. |
| `multiDay` | boolean | |
| `bookedByTheHour` | boolean | |
| `priceCzkPerDog` | number or null | Cena za psa pri službe bez kategórií izieb; null pri pobyte a pri bezplatnej službe. |
| `soldInSeason` | boolean | Neplatí, keď formulár túto službu v sezóne odmietne; pri pobyte pozri rooms[].soldInSeason. |
| `passes` | array of objects | Predplatené permanentky pre jedného určeného psa, objednávané na webe hotela, telefonicky alebo na mieste, nie cez tieto nástroje; platia odo dňa zaplatenia. |

### Polia v každej položke `services[].passes[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `entries` | number | |
| `priceCzk` | number | |
| `validMonths` | number | |

### Polia v každej položke `rooms[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `key` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) | |
| `name` | string | |
| `priceCzkPer24h` | number | |
| `dogsCovered` | number | Koľko psov z jednej domácnosti cena pokrýva. |
| `walksPerDay` | number | |
| `dailyPhoto` | boolean | |
| `bathFromDays` | integer | Najkratšia dĺžka pobytu v účtovaných dňoch, od ktorej je jeden kúpeľ pre každého psa v cene izby; pole chýba, keď sa kúpeľ platí osobitne. |
| `lengthDiscount` | boolean | Či sa na túto izbu vzťahuje zľava za dlhší pobyt. |
| `takesPromo` | boolean | Či možno na pobyt v tejto izbe uplatniť zľavový kód. |
| `allInclusive` | boolean | Platí, keď izba zahŕňa všetky príplatky. Prechádzky nad rámec walksPerDay sa stále účtujú osobitne. |
| `wholeHouse` | boolean | Platí, keď rezervácia na svoje dni zaberá celý dom. |
| `soldInSeason` | boolean | |

### Polia v každej položke `dogSizes[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `key` | string (`small`, `medium`, `large`, `giant`) | |
| `fromKg` | number | Veľkosť začína nad touto hmotnosťou. |
| `toKg` | number or null | Veľkosť končí touto hmotnosťou vrátane; null znamená žiadny horný limit. |
| `surchargeCzkPerDogPerDay` | number | Príplatok za veľkosť na psa a deň v CZK. |
| `heatPantiesCzkPerStay` | number | Nohavičky pre suku v háraní tejto veľkosti, účtované raz za pobyt, v CZK. |
| `bathCzkPerStay` | number | Jeden kúpeľ psa tejto veľkosti (šampón, vysušenie a vykefovanie, bez strihania), účtovaný raz za pobyt v CZK, keď nie je v cene. |

### Polia v každej položke `lengthDiscounts[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `fromDays` | integer | Najnižší počet neprerušených účtovaných dní pre túto zľavu. |
| `percent` | number | Percentuálna zľava na celý pobyt. |

### Polia v objekte `season`

| Pole | Typ | Význam |
| --- | --- | --- |
| `fromMonthDay` | string | |
| `toMonthDay` | string | |
| `surchargeCzkPerDogPerDay` | number | |

### Polia v objekte `links`

| Pole | Typ | Význam |
| --- | --- | --- |
| `inquiryForm` | string | |
| `priceList` | string | |
| `terms` | string | |
| `privacy` | string | |
| `openapi` | string | |
| `llmsTxt` | string | |

## `check_availability`

**Skontrolovať dostupnosť**

Hovorí, ktoré dni v rozsahu dátumov sú pre službu plné alebo zatvorené. fullDays uvádza zatvorené a plné dni: deň, ktorý v ňom chýba, je otvorený a má miesto, ale pravidlá nižšie ho môžu stále vylúčiť. occupancy je približná úroveň (low, medium alebo high) alebo null. Pri dennej starostlivosti a hodinovom stretnutí sa overuje iba prvý deň rozsahu, preto sa pýtajte vždy na jeden deň. Pri stretnutí ho fullDays uvádza aj vtedy, keď ho pravidlá stretnutia nedovoľujú, a takenHours uvádza jeho obsadené hodiny začiatku. Stretnutie potrebuje deň, ktorý je od zajtrajška alebo neskorší a nie je nedeľa, a hodinu začiatku od 10:00 do 18:00, ktorá nie je v takenHours. notOffered uvádza izby alebo celú službu, ktoré hotel pre tieto dátumy, tento počet psov alebo psa agresívneho voči iným psom nepredáva; nikdy ich neponúkajte, ani v dňoch, ktoré v fullDays chýbajú. Odpoveď obsahuje odkaz na predvyplnený nezáväzný formulár dopytu. Iba na čítanie; nič sa nerezervuje.

Anotácie sú `readOnlyHint: true`, `destructiveHint: false` a `openWorldHint: false`.

### Parametre

| Parameter | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `service` | string | Nie | `stay`, `daycare`, `meeting` | Služba; ak chýba, znamená pobyt. |
| `variant` | string | Nie | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Variant izby. |
| `from` | string | Áno | | Prvý deň, YYYY-MM-DD. |
| `to` | string | Áno | | Posledný deň, YYYY-MM-DD. |
| `dogs` | integer | Nie | | Počet psov; ak chýba, znamená jeden. |
| `sizes` | array of strings | Nie | Každá položka je `small`, `medium`, `large`, `giant` alebo `""`. | Veľkosť každého psa v poradí; prázdna položka znamená neznámu. |
| `bite` | array of strings | Nie | Každá položka je `no`, `yes` alebo `""`. | Či bol každý pes niekedy agresívny voči iným psom, v poradí, ako to osoba uviedla; prázdna položka znamená nezodpovedané. Pri 1 až 2 psoch hodnota yes znamená, že pobyt je iba VIP. Pri viac ako 2 psoch sa táto odpoveď ignoruje; podrobnosti dohodnite s hotelom telefonicky. |

### Výstup

| Pole | Typ | Význam |
| --- | --- | --- |
| `fullDays` | array of strings | Dátumy, ktoré sú plné alebo zatvorené, YYYY-MM-DD; pri dennej starostlivosti a stretnutí sa overuje iba prvý deň otázky a deň stretnutia je uvedený aj vtedy, keď ho jeho pravidlá nedovoľujú. |
| `occupancy` | string (`low`, `medium`, `high`) or null | Približná úroveň obsadenosti alebo null, ak nie je dostupná. |
| `takenHours` | array of strings | Obsadené hodiny začiatku stretnutí, HH:MM. |
| `notOffered` | array of objects | Izby alebo celá služba, ktoré hotel pre tieto dátumy, tento počet psov alebo psa agresívneho voči iným psom nepredáva, každá s dôvodom. |
| `inquiry` | string | Odkaz na predvyplnený formulár dopytu, ak je dostupný. |

### Polia v každej položke `notOffered[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Odmietnutý kľúč izby alebo null, keď je nedostupná celá služba. |
| `reason` | string (`season_variant`, `variant_dogs`, `season_service`, `vip_only`) | Kód vysvetľujúci, prečo ponuka nie je dostupná. |
| `term` | integer | Poradie odmietnutého termínu v zozname termínov, 1 = prvý; iba pri otázke na viac termínov. |

## `get_price_quote`

**Získať orientačnú cenovú ponuku**

Poskytuje orientačnú cenu za ponúkanú izbu alebo za službu bez izieb (rozsah od czk po czkMax) pre dátumy, počet psov a, ak sú známe, veľkosť, odpoveď o háraní a odpoveď o agresivite voči psom pri každom psovi, spolu s dostupnosťou rovnakých dátumov. Požiadajte osobu o veľkosti a odpovede o háraní; zoznam missing hovorí, čo ešte zostáva nezodpovedané. Cena je orientačná a konečnú cenu potvrdzuje hotel. Iba na čítanie; nič sa nerezervuje. Výraz heat (háranie) znamená suku v háraní (oestrus, po česky hárání), nikdy nie počasie.

Anotácie sú `readOnlyHint: true`, `destructiveHint: false` a `openWorldHint: false`.

### Parametre

| Parameter | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `service` | string | Nie | `stay`, `daycare`, `meeting` | Služba; ak chýba, znamená pobyt. |
| `variant` | string | Nie | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Variant izby. |
| `from` | string | Áno | | Prvý deň, YYYY-MM-DD. |
| `to` | string | Áno | | Posledný deň, YYYY-MM-DD. |
| `dogs` | integer | Nie | | Počet psov; ak chýba, znamená jeden. |
| `sizes` | array of strings | Nie | Každá položka je `small`, `medium`, `large`, `giant` alebo `""`. | Veľkosť každého psa v poradí; prázdna položka znamená neznámu. |
| `bite` | array of strings | Nie | Každá položka je `no`, `yes` alebo `""`. | Či bol každý pes niekedy agresívny voči iným psom, v poradí, ako to osoba uviedla; prázdna položka znamená nezodpovedané. Pri 1 až 2 psoch hodnota yes znamená, že pobyt je iba VIP. Pri viac ako 2 psoch sa táto odpoveď ignoruje; podrobnosti dohodnite s hotelom telefonicky. |
| `heat` | array of strings | Nie | Každá položka je `now`, `soon`, `no`, `male`, `unknown` alebo `""`. | Odpoveď o háraní pri každom psovi v poradí; prázdna položka znamená nezodpovedané. Výraz heat (háranie) znamená suku v háraní (oestrus, po česky hárání), nikdy nie počasie. |

### Výstup

| Pole | Typ | Význam |
| --- | --- | --- |
| `service` | string (`stay`, `daycare`, `meeting`) | Požadovaná služba. |
| `from` | string | Prvý dátum, YYYY-MM-DD. |
| `to` | string | Posledný dátum, YYYY-MM-DD. |
| `dogs` | number | Počet psov v otázke. |
| `currency` | string (`CZK`) | Mena cien. |
| `indicative` | boolean (`true`) | Ponuka je orientačná a nič nerezervuje. |
| `quotes` | array of objects | Orientačné ceny za ponúkané izby alebo za službu. |
| `notOffered` | array of objects | Izby alebo celá služba, ktoré hotel pre tieto dátumy, tento počet psov alebo psa agresívneho voči iným psom nepredáva, každá s dôvodom. Každá položka obsahuje why, dôvod slovami; reason je jeho kód. |
| `missing` | array of objects | Psy, pri ktorých nebola uvedená veľkosť ani odpoveď o háraní. Ich nezodpovedané odpovede sa v czk počítajú ako najlacnejšie a v czkMax ako najdrahšie; opýtajte sa osoby a potom sa opýtajte znova pre presnejší rozsah. Každá položka obsahuje ask, otázku, ktorú treba osobe položiť. |
| `deposit` | object or null | Záloha za pobyt, ak sa dopyt dnes odošle aj potvrdí. Ak má aspoň jedna izba cenu, null znamená, že sa záloha nežiada. Výnimkou je príchod presne 3 dni odo dneška, kde sa žiada, keď je dohodnutá hodina príchodu viac než 72 hodín po odoslaní dopytu. Ak cenu nemá žiadna izba, null vám o zálohe nič nehovorí. Riaďte sa deposit.rule a [aktuálnymi podmienkami](https://psihotelchyne.cz/podminky-pobytu). |
| `availability` | object | Dostupnosť pre rovnaké dátumy. |
| `inquiry` | string or null | Odkaz na predvyplnený formulár dopytu alebo null, ak nie je dostupný. |

### Polia v každej položke `quotes[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Kľúč izby alebo null pri službe bez izieb. |
| `depositCzk` | number or null | Najnižšia orientačná záloha v CZK pre túto izbu, ak sa dopyt dnes odošle aj potvrdí. Použite vrátenú sumu a deposit.rule. Null, keď sa žiadna záloha nežiada. |
| `depositCzkMax` | number or null | Najvyššia orientačná záloha v CZK pre túto izbu, ak sa dopyt dnes odošle aj potvrdí. Použite vrátenú sumu. Nevypočítavajte ju z czkMax. Príplatky za nekastrovaného psa a za šteňa v nej nie sú započítané a skutočnú zálohu zvyšujú. Null, keď sa žiadna záloha nežiada. |
| `czk` | number | Najnižšia orientačná cena celého pobytu v CZK. Nezodpovedaná veľkosť alebo odpoveď o háraní sa počíta ako najlacnejšia. Cena je rozsah od czk po czkMax; konečnú cenu potvrdzuje hotel. |
| `czkMax` | number | Najvyššia orientačná cena celého pobytu v CZK. Nezodpovedaná veľkosť alebo odpoveď o háraní sa počíta ako najdrahšia. Môže obsahovať aj príplatok za nekastrovaného psa alebo za šteňa, na ktoré sa táto otázka nepýta, takže môže byť vyššia než czk, aj keď je missing prázdne. Rovná sa czk, keď je range false. |
| `range` | boolean | Či maximum prevyšuje minimálnu cenu. |
| `days` | number | Počet účtovaných dní. |
| `unitCzk` | number | Základná cena v CZK za deň: za účtovanú izbu pri pobyte (izba môže pokryť viac ako jedného psa), za psa pri dennej starostlivosti a nula pri bezplatnom stretnutí. |
| `seasonCzk` | number | Príplatok za sezónu zahrnutý v minimálnej cene v CZK. |
| `sizeCzk` | number | Príplatok za veľkosť zahrnutý v minimálnej cene v CZK. |
| `sizeCzkMax` | number | Príplatok za veľkosť zahrnutý v czkMax. Nezodpovedaná veľkosť sa počíta ako najdrahšia. |
| `heatCzkMax` | number | Príplatok za háranie zahrnutý v czkMax. Výraz heat (háranie) znamená suku v háraní (oestrus, po česky hárání), nikdy nie počasie. Nohavičky a vložky doň nepatria; sú v heatSuppliesCzkMax. |
| `heatSuppliesCzkMax` | number | Nohavičky a vložky pre suku v háraní, zahrnuté v czkMax a nepatriace do heatCzkMax. |
| `lengthDiscountPercent` | number | Percento zľavy za dlhší pobyt, ktoré je v cene už započítané, alebo nula, keď žiadna neplatí. |
| `lengthDiscountCzk` | number | Zľava za dlhší pobyt v CZK, už odpočítaná z najnižšej ceny czk, alebo nula bez zľavy. |
| `bathIncluded` | boolean | Či je pri tejto dĺžke pobytu jeden kúpeľ každého psa v cene izby; platený kúpeľ vo výpočte ceny nie je. |
| `allInclusive` | boolean | Či je vybraná izba all-inclusive. |

### Polia v každej položke `notOffered[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Odmietnutý kľúč izby alebo null, keď je nedostupná celá služba. |
| `reason` | string (`season_variant`, `variant_dogs`, `season_service`, `vip_only`) | Kód vysvetľujúci, prečo ponuka nie je dostupná. |
| `term` | integer | Poradie odmietnutého termínu v zozname termínov, 1 = prvý; iba pri otázke na viac termínov. |
| `why` | string | Dôvod slovami; reason je jeho kód. |

### Polia v každej položke `missing[]`

| Pole | Typ | Význam |
| --- | --- | --- |
| `dog` | number | Poradie psa, začína od 1. |
| `field` | string (`size`, `heat`) | Nezodpovedané pole. |
| `ask` | string | Otázka, ktorú treba osobe položiť, aby ste dostali túto odpoveď. |

### Polia v objekte `deposit`

| Pole | Typ | Význam |
| --- | --- | --- |
| `percent` | number | Percento zálohy. |
| `dueDays` | number | Skutočný počet dní, ktoré zostávajú na zaplatenie po vyžiadaní zálohy. Lehota na zaplatenie môže byť kratšia, keď je príchod blízko. |
| `rule` | string | Pravidlá zálohy a zrušenia. |

### Polia v objekte `availability`

| Pole | Typ | Význam |
| --- | --- | --- |
| `fullDays` | array of strings | Dátumy, ktoré sú plné alebo zatvorené, YYYY-MM-DD; pri dennej starostlivosti a stretnutí sa overuje iba prvý deň otázky a deň stretnutia je uvedený aj vtedy, keď ho jeho pravidlá nedovoľujú. |
| `occupancy` | string (`low`, `medium`, `high`) or null | Približná úroveň obsadenosti alebo null, ak nie je dostupná. |
| `takenHours` | array of strings | Obsadené hodiny začiatku stretnutí, HH:MM. |
| `notOffered` | array of objects | Izby alebo celá služba, ktoré hotel pre tieto dátumy, tento počet psov alebo psa agresívneho voči iným psom nepredáva, každá s dôvodom. |

## `prepare_inquiry_form`

**Pripraviť formulár dopytu**

Vytvorí odkaz na formulár hotela iba z údajov o pobyte. Nikdy neuvádzajte kontaktné údaje osoby. Dajte osobe vrátený odkaz nezmenený a upozornite na vynechané polia. Osoba sama doplní svoje kontaktné údaje a formulár odošle. Iba na čítanie. Nič sa neodošle ani nerezervuje.

Anotácie sú `readOnlyHint: true`, `destructiveHint: false` a `openWorldHint: false`.

Tento nástroj použite, ak osoba chce dopyt odoslať sama alebo nedala jasný súhlas s poskytnutím kontaktných údajov. Pýtajte sa po jednej otázke a ponúkajte dostupné možnosti. Všetko, čo už bolo zodpovedané, vynechajte. Na časy, ďalšie pobyty a propagačný kód sa pýtajte iba vtedy, ak o to požiadala.

Odkaz obsahuje v svojej URL dodané údaje o psovi a propagačný kód. Uchovajte ho v súkromí. Osoba môže priamo vo formulári doplniť ďalšie dátumy a dátum ukončenia hárania. Tieto polia sú mimo vstupnej schémy nástroja. Formulár pri otvorení skontroluje dostupnosť. Hotel skontroluje akciu pri odoslaní dopytu.

### Parametre

| Parameter | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `service` | string | Nie | `stay`, `daycare`, `meeting` | Ak chýba, znamená pobyt, pre ktorý je povinný variant. |
| `from` | string | Áno | Najviac 4000 znakov | Prvý deň, YYYY-MM-DD. |
| `to` | string | Nie | Najviac 4000 znakov | Posledný deň, YYYY-MM-DD. Ak chýba, ide o jeden deň. |
| `variant` | string | Nie | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Povinný kľúč izby pri pobyte; zvoľte vip, keď je pri 1 až 2 psoch niektorý pes agresívny voči iným psom. Pri iných službách ho vynechajte. |
| `dogCount` | integer or string | Áno | Celé číslo od 0 do 4 alebo reťazec `more`. | Celé číslo od 0 do 4 podľa pravidiel služby; 0 je pre stretnutie. "more" znamená viac ako 2 psy. Pri viac ako 2 psoch sa záznamy o psoch ignorujú a podrobnosti sa dohodnú s hotelom telefonicky. |
| `dogs` | array of objects | Áno | Najviac 4 položky | Záznamy o psoch v poradí, od nuly do 4. Záznamy sa čítajú iba pri 1 až 2 psoch; pri viac ako 2, vrátane "more", sa ignorujú a podrobnosti sa dohodnú s hotelom telefonicky. |
| `arrivalTime` | string | Nie | Najviac 4000 znakov | Odovzdanie psa ako celá hodina od 08:00 do 20:00 alebo prázdne, ak sa dohodne neskôr. Povinné pre dennú starostlivosť; pri stretnutí použite hodinu začiatku od 10:00 do 18:00. |
| `departureTime` | string | Nie | Najviac 4000 znakov | Vyzdvihnutie psa ako celá hodina od 08:00 do 20:00 alebo prázdne, ak sa dohodne neskôr. Povinné pre dennú starostlivosť a striktne po príchode; pri stretnutí ponechajte prázdne. |
| `language` | string | Nie | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | Jazyk dopytu; predvolene jazyk webovej stránky. |
| `promoCode` | string | Nie | Najviac 80 znakov | Voliteľný propagačný kód, ktorý poskytla osoba. |

### Polia v každej položke `dogs[]`

| Parameter | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `name` | string | Áno | Najviac 60 znakov | Meno psa. |
| `breed` | string | Áno | Najviac 80 znakov | Plemeno psa, ako ho uviedla osoba. |
| `size` | string | Nie | `small`, `medium`, `large`, `giant` | Veľkosť podľa hmotnosti, nie podľa plemena: small: do 10 kg vrátane; medium: nad 10 kg do 20 kg vrátane; large: nad 20 kg do 30 kg vrátane; giant: nad 30 kg. Povinné pri pobyte s 1 až 2 psami, pokiaľ veľkosť neurčuje plemeno; kríženec ani plemeno, ktorého štandard presahuje hranicu veľkosti, ju neurčuje, preto v prípade pochybností požiadajte o hmotnosť a pošlite veľkosť. Veľkosť pod štandardom plemena sa počíta ako chýbajúca. Nepovinné pri dennej starostlivosti a stretnutí. |
| `sex` | string | Nie | `male`, `female` | Pohlavie psa. Pes sa pri výpočte ceny považuje za heat: male. |
| `neutered` | string | Nie | `no`, `yes` | Je tento pes (samec) kastrovaný? Číta sa len s pohlavím male; formulár sa na to pýta len pri pobyte. Nekastrovaný pes môže stáť za deň pobytu viac, preto sa osoby opýtajte a nikdy to nehádajte. |
| `heat` | string | Nie | `now`, `soon`, `no`, `male`, `unknown` | Háranie suky: now znamená práve v háraní, soon znamená možno počas pobytu, no znamená nie v háraní, male znamená psa, unknown znamená, že osoba nevie. |
| `bite` | string | Nie | `no`, `yes` | Bol pes niekedy agresívny voči iným psom? Povinné pri pobyte a pri dennej starostlivosti s 1 až 2 psami; nepovinné pri stretnutí. Pri 1 až 2 psoch hodnota yes znamená, že pobyt je iba VIP. Pri viac ako 2 psoch sa táto odpoveď ignoruje; podrobnosti dohodnite s hotelom telefonicky. |
| `biteDog` | string | Nie | `no`, `yes` | Uhryzol pes niekedy psa inej osoby? Pýta sa iba vtedy, keď je bite yes; potom je povinné pri pobyte a pri dennej starostlivosti s 1 až 2 psami. |
| `bath` | string | Nie | `no`, `yes` | Nepovinný kúpeľ tohto psa počas pobytu (šampón, vysušenie a vykefovanie, bez strihania; raz za pobyt, zadarmo vo variantoch a dĺžkach pobytu, ktoré ho zahŕňajú, inak účtovaný podľa veľkosti). Iba pri pobyte s 1 až 2 psami; pri dennej starostlivosti sa dohaduje telefonicky a táto odpoveď sa ignoruje. Nikdy ju neodhadujte, opýtajte sa človeka. |

### Výstup

| Pole | Typ | Význam |
| --- | --- | --- |
| `inquiry` | string | Odkaz na formulár hotela s prijatými údajmi o pobyte. Nič nebolo odoslané. |
| `omitted` | array of strings | Cesty dodaných polí, ktoré odkaz na formulár nemohol preniesť. Skontrolujte ich vo formulári. |

Odkaz otvorí formulár v jazyku zadanom v `language`, inak v češtine. Cesty psov používajú indexy od nuly, napríklad `dogs[0].biteDog`.

## `send_inquiry`

**Odoslať nezáväzný dopyt**

Odošle nezáväzný dopyt hotelu za osobu, ktorú zastupujete. Nie je to rezervácia a nič nerezervuje; hotel odpovie telefonicky alebo e-mailom. Volajte ho iba po tom, ako osoba schválila súhrn dopytu, a confirmedByUser nastavte na true iba vtedy. Telefónne číslo a e-mail osoby sú povinné. Opisy polí hovoria, ktoré odpovede o psovi každá služba vyžaduje; odmietnutie uvedie všetky, ktoré ešte chýbajú. Odpovede o povahe, uhryznutí a háraní musia pochádzať od osoby. Spýtajte sa, či chce novinky hotela e-mailom, a keď nie, nastavte newsletterOptOut na true. Odmietnutie je chyba, ktorá uvedie polia na opravu alebo ako dlho čakať.

**Nevolajte `send_inquiry` na test. Odosiela skutočný dopyt hotelu.**

Anotácie sú `readOnlyHint: false`, `destructiveHint: true` a `openWorldHint: false`. Nástroj je označený ako deštruktívny, pretože opakovaný dopyt sa zlúči s existujúcim dopytom hotela a `newsletterOptOut` mení predvoľbu noviniek existujúceho klienta.

### Parametre

| Parameter | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `confirmedByUser` | boolean | Áno | `true` | Musí byť true: osoba požiadala o odoslanie tohto dopytu a schválila jeho obsah. |
| `name` | string | Áno | Najviac 120 znakov | Meno osoby, ktorá dopyt podáva. |
| `phone` | string | Áno | Najviac 40 znakov | Telefónne číslo osoby pre odpoveď hotela. |
| `email` | string | Áno | Najviac 160 znakov | E-mailová adresa osoby pre odpoveď hotela: platná adresa s najviac 160 znakmi. |
| `service` | string | Nie | `stay`, `daycare`, `meeting` | Ak chýba, znamená pobyt, pre ktorý je povinný variant. |
| `from` | string | Áno | Najviac 4000 znakov | Prvý deň, YYYY-MM-DD. |
| `to` | string | Nie | Najviac 4000 znakov | Posledný deň, YYYY-MM-DD. Ak chýba, ide o jeden deň. |
| `variant` | string | Nie | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Povinný kľúč izby pri pobyte; zvoľte vip, keď je pri 1 až 2 psoch niektorý pes agresívny voči iným psom. Pri iných službách ho vynechajte. |
| `dogCount` | integer or string | Áno | Celé číslo od 0 do 4 alebo reťazec `more`. | Celé číslo od 0 do 4 podľa pravidiel služby; 0 je pre stretnutie. "more" znamená viac ako 2 psy. Pri viac ako 2 psoch sa záznamy o psoch ignorujú a podrobnosti sa dohodnú s hotelom telefonicky. |
| `dogs` | array of objects | Áno | Najviac 4 položky | Záznamy o psoch v poradí, od nuly do 4. Záznamy sa čítajú iba pri 1 až 2 psoch; pri viac ako 2, vrátane "more", sa ignorujú a podrobnosti sa dohodnú s hotelom telefonicky. |
| `arrivalTime` | string | Nie | Najviac 4000 znakov | Odovzdanie psa ako celá hodina od 08:00 do 20:00 alebo prázdne, ak sa dohodne neskôr. Povinné pre dennú starostlivosť; pri stretnutí použite hodinu začiatku od 10:00 do 18:00. |
| `departureTime` | string | Nie | Najviac 4000 znakov | Vyzdvihnutie psa ako celá hodina od 08:00 do 20:00 alebo prázdne, ak sa dohodne neskôr. Povinné pre dennú starostlivosť a striktne po príchode; pri stretnutí ponechajte prázdne. |
| `message` | string | Nie | Najviac 2000 znakov | Voliteľná správa pre hotel, najviac 2000 znakov. |
| `language` | string | Nie | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | Jazyk dopytu; predvolene jazyk webovej stránky. |
| `promoCode` | string | Nie | Najviac 80 znakov | Voliteľný propagačný kód, ktorý poskytla osoba. |
| `newsletterOptOut` | boolean | Nie | `true`, `false` | True odhlási osobu z e-mailových noviniek hotela. False alebo vynechanie neposiela žiadnu voľbu, takže predchádzajúca voľba osoby zostáva: osoba, ktorá sa predtým odhlásila, zostáva odhlásená. |

### Polia v každej položke `dogs[]`

| Parameter | Typ | Povinný | Povolené hodnoty | Význam |
| --- | --- | --- | --- | --- |
| `name` | string | Áno | Najviac 60 znakov | Meno psa. |
| `breed` | string | Áno | Najviac 80 znakov | Plemeno psa, ako ho uviedla osoba. |
| `size` | string | Nie | `small`, `medium`, `large`, `giant` | Veľkosť podľa hmotnosti, nie podľa plemena: small: do 10 kg vrátane; medium: nad 10 kg do 20 kg vrátane; large: nad 20 kg do 30 kg vrátane; giant: nad 30 kg. Povinné pri pobyte s 1 až 2 psami, pokiaľ veľkosť neurčuje plemeno; kríženec ani plemeno, ktorého štandard presahuje hranicu veľkosti, ju neurčuje, preto v prípade pochybností požiadajte o hmotnosť a pošlite veľkosť. Veľkosť pod štandardom plemena sa počíta ako chýbajúca. Nepovinné pri dennej starostlivosti a stretnutí. |
| `sex` | string | Nie | `male`, `female` | Pohlavie psa. Pes sa pri výpočte ceny považuje za heat: male. |
| `neutered` | string | Nie | `no`, `yes` | Je tento pes (samec) kastrovaný? Číta sa len s pohlavím male; formulár sa na to pýta len pri pobyte. Nekastrovaný pes môže stáť za deň pobytu viac, preto sa osoby opýtajte a nikdy to nehádajte. |
| `heat` | string | Nie | `now`, `soon`, `no`, `male`, `unknown` | Háranie suky: now znamená práve v háraní, soon znamená možno počas pobytu, no znamená nie v háraní, male znamená psa, unknown znamená, že osoba nevie. |
| `bite` | string | Nie | `no`, `yes` | Bol pes niekedy agresívny voči iným psom? Povinné pri pobyte a pri dennej starostlivosti s 1 až 2 psami; nepovinné pri stretnutí. Pri 1 až 2 psoch hodnota yes znamená, že pobyt je iba VIP. Pri viac ako 2 psoch sa táto odpoveď ignoruje; podrobnosti dohodnite s hotelom telefonicky. |
| `biteDog` | string | Nie | `no`, `yes` | Uhryzol pes niekedy psa inej osoby? Pýta sa iba vtedy, keď je bite yes; potom je povinné pri pobyte a pri dennej starostlivosti s 1 až 2 psami. |
| `bath` | string | Nie | `no`, `yes` | Nepovinný kúpeľ tohto psa počas pobytu (šampón, vysušenie a vykefovanie, bez strihania; raz za pobyt, zadarmo vo variantoch a dĺžkach pobytu, ktoré ho zahŕňajú, inak účtovaný podľa veľkosti). Iba pri pobyte s 1 až 2 psami; pri dennej starostlivosti sa dohaduje telefonicky a táto odpoveď sa ignoruje. Nikdy ju neodhadujte, opýtajte sa človeka. |

### Výstup

| Pole | Typ | Význam |
| --- | --- | --- |
| `inquiryNumber` | number or null | Číslo nového dopytu; pri opakovaní číslo skoršieho dopytu; null, ak bol uložený do záložného úložiska. |
| `repeated` | boolean | True, ak bol dopyt rozpoznaný ako opakovaný. |
| `promo` | string (`applied`, `not_applied`, `not_requested`) | Výsledok akcie: applied, not_applied alebo not_requested, keď nebol spracovaný žiadny kód, vrátane opakovaných dopytov. |
