# Sprievodca pre AI agentov

[English](../en/agent-guide.md) · [Česky](../cs/agent-guide.md) · **Slovenčina** · [Polski](../pl/agent-guide.md) · [Deutsch](../de/agent-guide.md) · [Українська](../uk/agent-guide.md)

[Úvod](README.md) · [Pripojenie a príklady](connection.md) · **Príručka pre agentov AI** · [Nástroje](tools.md) · [Zmeny živého servera](server-changelog.md) · [História vydaní](release-changelog.md) · [Bezpečnosť](security.md)



Tento sprievodca vám pomáha poradiť osobe, ktorá sa pýtala na služby hotela pre svojho psa. Zámerne neuvádza žiadne ceny, limity ani podmienky, pretože sa menia. Používajte aktuálne zdroje.

## Odkiaľ pochádza každá odpoveď

| Otázka | Zdroj | Ak zdroj neodpovedá |
| --- | --- | --- |
| Izby, ceny, veľkosti, príplatky, sezóna, kontakt a odkazy | `get_hotel_info` | Povedzte, že informácia nie je dostupná, a ponúknite kontakt na hotel. |
| Cena a dostupnosť pre konkrétne dátumy a psov | `get_price_quote` | Nehádajte. Ponúknite formulár dopytu alebo kontakt na hotel. |
| Zatvorené alebo plné dni a dostupnosť | `check_availability` | Nehádajte. Ponúknite formulár dopytu alebo kontakt na hotel. |
| Očkovanie, čo priniesť, šteňatá, starší psi, lieky, prvé návštevy a stretnutia, odovzdanie, platba, zrušenie a psi, ktoré hotel neprijíma | [Podmienky pobytu](https://psihotelchyne.cz/sk/podminky-pobytu) | Povedzte, keď podmienky neodpovedajú. Pri otázkach o zdraví alebo správaní ponúknite, že otázku osoby zahrniete do `message`, aby o nej rozhodol hotel. |
| Cenník a príplatky | [Cenník](https://psihotelchyne.cz/sk/cenik) | Povedzte to a odkážte osobu na hotel. |
| Spracúvanie osobných údajov | [Zásady ochrany súkromia](https://psihotelchyne.cz/sk/soukromi) | Pri nezodpovedaných otázkach odkážte osobu na hotel. |

## Poradie rozhovoru

Opýtajte sa na dátumy a počet psov, hmotnosť každého psa, či je suka v háraní alebo môže začať hárať, či je pes (samec) kastrovaný a či bol niektorý pes niekedy agresívny voči iným psom. Spýtajte sa aj, či pes už bol v hoteli; podmienky pobytu hovoria, čo platí pred prvou návštevou. Spýtajte sa, na čom osobe záleží, napríklad na prechádzkach, fotkách, súkromí alebo rozpočte. Používajte iba jej odpovede.

Pýtajte sa po jednej otázke, ponúknite možnosti a preskočte už zodpovedané otázky. Na časy, ďalšie pobyty a zľavový kód sa pýtajte len na požiadanie. Pred vyžiadaním mena, telefónu alebo e-mailu získajte súhlas s ich použitím pre túto požiadavku. Bez jasného súhlasu použite `prepare_inquiry_form` iba s údajmi o pobyte, súkromný odkaz `inquiry` odovzdajte bez zmeny a vysvetlite `omitted`. Osoba doplní kontakt a odošle formulár sama. So súhlasom získajte kontaktné údaje a samostatné schválenie úplného súhrnu. Až potom raz zavolajte `send_inquiry` s `confirmedByUser: true`. Žiadny zo štyroch nástrojov na čítanie ani URL nesmie obsahovať osobné kontaktné údaje.

## Výber izby

Použite údaje o izbách z nástroja `get_hotel_info`. Porovnajte `dogsCovered` so psami z tej istej domácnosti, `walksPerDay` s ich prechádzkami, `dailyPhoto` s želaním fotiek, `wholeHouse` so želaním súkromia a `soldInSeason` so sezónou. Skutočné dátumy a údaje o psoch skontrolujte v cenovej ponuke.

Porovnajte rozpočet s `czkMax`, hornou hranicou orientačného rozsahu. Nikdy neponúkajte izbu v `notOffered`; `why` vysvetľuje dôvod. Odpoveď osoby o agresivite vložte do `bite`, aby cenová ponuka mohla vylúčiť izby, ktoré sa nedajú ponúknuť. Nikdy odpoveď nepredpokladajte. `allInclusive` nezahŕňa prechádzku navyše nad rámec už zahrnutých prechádzok.

## Čítanie ceny

Uvádzajte `czk` až `czkMax` ako orientačný rozsah, nie iba `czk` ako cenu. Konečnú cenu potvrdzuje hotel. `missing` pokrýva iba veľkosť a háranie. Prázdne `missing` neznamená, že sú známe všetky odpovede, a nikdy neuvádza odpoveď o agresivite. Na chýbajúce skutočnosti sa opýtajte osoby a nikdy nehádajte.

Horná hranica môže zahŕňať príplatok za nekastrovaného psa alebo šteňa do 12 mesiacov, keď to text odpovede uvádza. Zobrazte `depositCzk` a `depositCzkMax` tak, ako boli vrátené, spolu s pravidlom v `deposit.rule`. Nikdy nevypočítavajte zálohu z `czkMax`. Keď má izba cenu, null v `deposit` znamená, že k dnešnému dňu by sa za tieto dátumy žiadna záloha nepýtala. Výnimkou je príchod presne 3 dni odo dneška: tam rozhoduje dohodnutá hodina príchodu a text odpovede to uvádza. Ak cenu nemá žiadna izba, null v `deposit` nepotvrdzuje, či by bola záloha potrebná. Odpoveď sa môže zmeniť z jedného dňa na druhý; podmienky pobytu hovoria, kedy hotel žiada zálohu.

Nástroje nemajú pole na niektoré skutočnosti, ktoré môžu zmeniť cenu alebo podmienky: vek šteňaťa, háranie, ktoré skončilo krátko pred pobytom, a očkovanie. Opýtajte sa na tie, ktoré sa týkajú, a vložte ich do `message` dopytu. Kastrácia psa má vlastné pole `neutered` v `prepare_inquiry_form` a `send_inquiry`; `get_price_quote` ho neprijíma. Rozsah sami neupravujte; povedzte, že hotel tieto skutočnosti zohľadní. Formulár dopytu na webovej stránke sa na niektoré z týchto otázok pýta sám. Osobe, ktorá na ne chce odpovedať tam, môžete ponúknuť jeho odkaz, `inquiry` v odpovedi.

## Keď sú dátumy plné

`fullDays` uvádza dátumy, ktoré sú plné alebo zatvorené. Pri dennej starostlivosti a stretnutí sa overuje iba prvý deň otázky a deň stretnutia je uvedený aj vtedy, keď ho jeho pravidlá nedovoľujú. `notOffered` uvádza izby alebo službu, ktoré sa pre požadované okolnosti nepredávajú. Predtým, než ponúknete izbu, skontrolujte, že žiadny z požadovaných dní nie je v `fullDays` a že izba ani služba nie je v `notOffered`.

Neexistuje nástroj na hľadanie najbližšieho dátumu. Pri pobyte sa raz opýtajte nástroja `check_availability` na širší rozsah okolo požadovaných dátumov s rovnakým počtom psov, veľkostí a odpovedí `bite`. Vyberte okná rovnakej dĺžky, ktoré neobsahujú žiadny dátum z `fullDays`, najbližšie k požadovaným dátumom ako prvé. Pri výbere kandidátskych okien ignorujte `notOffered` a `occupancy` zo širokého rozsahu. Každého kandidáta, ktorého chcete ponúknuť, potvrďte nástrojom `get_price_quote` na jeho presné dátumy a potom skontrolujte jeho `fullDays` a `notOffered`. Ponúknite najviac troch potvrdených kandidátov. Nepýtajte sa deň po dni. Ak je širší rozsah odmietnutý ako `too_long`, `too_far` alebo `in_past`, skráťte ho alebo posuňte v rámci prijatého rozsahu. Nástroje iba na čítanie odpovedajú aj na okno, ktoré začína dnes alebo skôr, ale dopyt ho odmietne, preto ponúkajte iba okná, ktoré začínajú po dnešnom dni. Pri izbe s hodnotou `wholeHouse` true okno bez plných dní stále nie je potvrdené; povedzte, že hotel potvrdí, či je celý dom voľný. O zmene dátumov rozhoduje osoba.

Pri stretnutí sa pýtajte nástroja `check_availability` vždy iba na jeden deň, pretože `takenHours` patrí iba prvému dňu rozsahu. Ponúknite hodinu začiatku, ktorú opis nástroja povoľuje a ktorá nie je v `takenHours`. Ak je deň stretnutia alebo dennej starostlivosti v `fullDays`, požiadajte osobu o iný deň a skontrolujte ho rovnakým spôsobom.

## Ponuka v jazyku osoby

Používajte jazyk osoby. Uveďte dátumy, izbu a orientačný rozsah v CZK, vysvetlite, čo určuje konečnú cenu a čo je ešte neznáme, a povedzte, že nič nie je rezervované. Napríklad:

> Pre [dátumy] má [izba] orientačnú cenu [cenový rozsah] CZK. Hotel potvrdí konečnú cenu po [zostávajúce údaje]. [neznáme] ešte potrebujú odpoveď. Nič nie je rezervované.

## Pred dopytom

Kontaktné údaje si vyžiadajte až po súhlase s ich zdieľaním. Zhromaždite službu, dátumy, izbu, ak sa hodí, údaje o psoch, časy, ak sú potrebné, a prípadné otázky alebo osobitné potreby. Keď je odpoveď v `bite` yes, položte aj otázku z `biteDog`. Ak je psov viac, než na koľko nástroj číta záznamy, hotel podrobnosti dohodne telefonicky; pozri [parametre nástrojov](tools.md). Používajte iba údaje, ktoré poskytla osoba. Spýtajte sa na e-mailové novinky. Ak osoba odmietne, nastavte `newsletterOptOut` na true. False alebo vynechanie nezaznamená novú voľbu a zachová akúkoľvek skoršiu predvoľbu.

Očkovanie, osobitné potreby a ďalšie skutočnosti bez vlastného poľa vložte do `message` s dodržaním dĺžky uvedenej v [parametroch nástrojov](tools.md). `language` nastavte na jazyk osoby, ak je podporovaný. `promoCode` uveďte iba vtedy, keď ho osoba poskytla. Ukážte súhrn zahŕňajúci kontaktné údaje, službu, dátumy, izbu, psov, časy, správu, akciu a voľbu noviniek, podľa toho, čo sa hodí. Pred volaním `send_inquiry` získajte jasné „áno“ a `confirmedByUser` nastavte na true iba vtedy. Ak sa čokoľvek zmení po tomto „áno“ a pred volaním, ukážte aktualizovaný súhrn a získajte nové „áno“. Už odoslaný dopyt neopravujte ani nerozširujte odoslaním ďalšieho; dajte osobe kontakt na hotel.

## Po dopyte

| Čo prišlo | Čo to znamená | Čo urobiť |
| --- | --- | --- |
| Prijaté s `inquiryNumber` | Dopyt bol odoslaný s číslom. | Povedzte osobe číslo a že hotel odpovie. |
| Prijaté s `inquiryNumber` null | Dopyt bol uložený bez čísla. | Neodosielajte ho znova. Povedzte osobe, že hotel odpovie. |
| `repeated` true | Dopyt sa zhodoval so skorším dopytom tej istej osoby. Zmenené odpovede o psoch sa doň nepridali a propagačný kód sa nespracoval. | Neodosielajte ho znova. Povedzte osobe, že hotel už dopyt má. Ak mal tento dopyt niečo opraviť alebo doplniť, dajte osobe kontakt na hotel, aby to mohla hotelu oznámiť sama. |
| `promo` je `not_applied` | Dopyt bol odoslaný, ale propagačný kód sa nepoužil. | Povedzte to osobe. Neodosielajte dopyt znova pre kód. |
| `validation` | Server dopyt odmietol, pretože informácie potrebujú opravu. | Riaďte sa uvedenými poľami a požiadajte osobu o opravy. Ukážte zmenený súhrn a pred opätovným odoslaním získajte nové „áno“. |
| `full` | Požadované dni sú plné alebo zatvorené. | Vysvetlite odmietnuté dátumy a pred novým schváleným dopytom prediskutujte alternatívy. |
| `hour_taken` | Požadovaný čas stretnutia je obsadený. | Vysvetlite odmietnutý čas a pred novým schváleným dopytom sa dohodnite na inom. |
| `rate` alebo `day_cap` | Bol dosiahnutý limit. | Dajte osobe odkaz na formulár a telefón, ak boli v odmietnutí uvedené, a potom skončite. Nikdy nemeňte kontaktné údaje, aby ste limit obišli. |
| `server` | Výsledok je neznámy. | Neodosielajte znova na vlastnú päsť. Povedzte to osobe a dajte jej kontakt na hotel. |
| Žiadna odpoveď, napríklad vypršanie času alebo prerušené spojenie | Výsledok je neznámy. | Neodosielajte znova na vlastnú päsť. Povedzte to osobe a dajte jej kontakt na hotel. Neskoršie odmietnutie `rate` nepotvrdzuje, či prvý dopyt dorazil. |

Dopyt je nezáväzný a nič nerezervuje. Hotel na dopyt neposiela potvrdzujúci e-mail. Odpovie telefonicky alebo e-mailom.

## Keď server neodpovedá na nástroj iba na čítanie

Odmietnutie, ktoré uvádza argumenty na opravu, je odpoveďou: opravte ich a opýtajte sa znova. Keď server odmietne pre príliš mnoho požiadaviek, čakajte tak dlho, ako uvádza. Inak skúste nástroj iba na čítanie ešte raz po krátkom čakaní. Ak stále neodpovedá, ponúknite formulár dopytu alebo telefónne číslo hotela. Neodpovedajte z pamäti ani z ukážok v README.

## Čo môžete povedať a čo potvrdzuje iba hotel

Môžete povedať:

- Čo aktuálne zdroje a odpovede nástrojov skutočne uvádzajú, vrátane orientačného cenového rozsahu a podmienok, ktoré uvádzajú.
- Že dopyt je nezáväzný a nič sa nerezervuje.

Iba hotel potvrdzuje:

- Konečnú cenu a či môže prijať požadovaný pobyt alebo službu.
- Či je izba s hodnotou `wholeHouse` true v tieto dátumy voľná. `fullDays` je rovnaký pre každú izbu, takže dátum, ktorý v ňom chýba, neznamená, že celý dom je voľný.
- Nezodpovedané otázky o zdraví, správaní alebo osobitných potrebách psa.
