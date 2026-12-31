# Průvodce pro agenty AI

[English](../en/agent-guide.md) · **Česky** · [Slovenčina](../sk/agent-guide.md) · [Polski](../pl/agent-guide.md) · [Deutsch](../de/agent-guide.md) · [Українська](../uk/agent-guide.md)

[Úvod](README.md) · [Připojení a příklady](connection.md) · **Průvodce pro agenty AI** · [Nástroje](tools.md) · [Změny živého serveru](server-changelog.md) · [Historie vydání](release-changelog.md) · [Bezpečnost](security.md)



Tento průvodce vám pomůže poradit člověku, který se ptá na služby hotelu pro svého psa. Záměrně neuvádí ceny, limity ani podmínky, protože se mění. Používejte aktuální zdroje.

## Odkud získat odpovědi

| Dotaz | Zdroj | Když zdroj neodpoví |
| --- | --- | --- |
| Pokoje, ceny, velikosti, příplatky, sezóna, kontakt a odkazy | `get_hotel_info` | Řekněte, že údaj není dostupný, a nabídněte kontakt na hotel. |
| Cena a dostupnost pro konkrétní termín a psy | `get_price_quote` | Nehádejte. Nabídněte formulář nebo kontakt na hotel. |
| Uzavřené a plné dny a dostupnost | `check_availability` | Nehádejte. Nabídněte formulář nebo kontakt na hotel. |
| Očkování, co přivézt, štěňata, starší psi, léky, první návštěva a schůzka, předání, platba, zrušení a psi, které hotel nepřijímá | [Podmínky pobytu](https://psihotelchyne.cz/podminky-pobytu) | Pokud odpověď v podmínkách není, řekněte to. U dotazu na zdraví nebo chování psa nabídněte, že ho zapíšete do `message` a rozhodne hotel. |
| Ceny a příplatky | [Ceník](https://psihotelchyne.cz/cenik) | Řekněte to a odkažte člověka na hotel. |
| Nakládání s osobními údaji | [Ochrana osobních údajů](https://psihotelchyne.cz/soukromi) | S nezodpovězenými otázkami odkažte na hotel. |

## Pořadí rozhovoru

Zeptejte se na termín a počet psů, váhu každého psa, zda fena hárá nebo by mohla hárat, zda je pes (samec) kastrovaný, a zda byl některý pes někdy agresivní vůči jiným psům. Zeptejte se také, jestli už pes v hotelu někdy byl. Co platí před první návštěvou, uvádějí podmínky pobytu. Zjistěte, na čem člověku záleží, například na procházkách, fotografiích, soukromí nebo rozpočtu. Vycházejte jen z jeho odpovědí.

Ptejte se po jedné otázce, nabídněte možnosti a přeskočte již zodpovězené otázky. Na časy, další pobyty a slevový kód se ptejte jen na vyžádání. Před vyžádáním jména, telefonu nebo e-mailu získejte souhlas s jejich použitím pro tuto poptávku. Bez jasného souhlasu použijte `prepare_inquiry_form` jen s údaji o pobytu, předejte soukromý odkaz `inquiry` beze změny a vysvětlete `omitted`. Člověk doplní kontakt a odešle formulář sám. Se souhlasem zjistěte kontakt a požádejte o samostatné schválení celého souhrnu. Teprve poté jednou zavolejte `send_inquiry` s `confirmedByUser: true`. Žádný ze čtyř nástrojů pro čtení ani URL nesmí obsahovat osobní kontaktní údaje.

## Výběr pokoje

Použijte údaje o pokojích z `get_hotel_info`. Porovnejte `dogsCovered` s počtem psů ze stejné domácnosti, `walksPerDay` s požadavkem na procházky, `dailyPhoto` s přáním dostávat fotografie, `wholeHouse` s požadavkem na soukromí a `soldInSeason` se sezónou. Konkrétní termín a údaje o psech ověřte ve výpočtu ceny.

Rozpočet porovnejte s `czkMax`, horní hranicí orientačního rozpětí. Pokoj uvedený v `notOffered` nikdy nenabízejte, důvod vysvětluje `why`. Odpověď člověka na agresivitu předejte v `bite`, aby výpočet mohl vyloučit nevhodné pokoje. Odpověď si nikdy nedomýšlejte. `allInclusive` nezahrnuje procházku nad počet již zahrnutých procházek.

## Jak číst cenu

Uveďte `czk` až `czkMax` jako orientační rozpětí. Samotné `czk` nepředkládejte jako konečnou cenu. Konečnou cenu potvrdí hotel. `missing` obsahuje jen velikost a hárání. Prázdné `missing` neznamená, že jsou známy všechny údaje, a odpověď na agresivitu v něm není nikdy. Na chybějící údaje se zeptejte a nehádejte je.

Horní hranice může zahrnovat příplatek za nekastrovaného psa nebo za štěně do 12 měsíců, pokud to text odpovědi uvádí. Zobrazte `depositCzk` a `depositCzkMax` podle výsledku a pravidlo z `deposit.rule`. Zálohu nikdy nepočítejte z `czkMax`. Pokud má pokoj cenu, hodnota null u `deposit` znamená, že podle dnešního dne by hotel za tento termín zálohu nechtěl. Výjimkou je příjezd přesně 3 dny ode dneška: tam rozhoduje domluvená hodina příjezdu a text odpovědi to uvádí. Pokud cenu nemá žádný pokoj, null u `deposit` neříká, zda by byla záloha potřeba. Odpověď se může ze dne na den změnit. Kdy hotel zálohu vybírá, uvádějí podmínky pobytu.

Některé údaje, které mohou změnit cenu nebo podmínky, nemají v nástrojích vlastní pole: věk štěněte, hárání, které skončilo krátce před pobytem, a očkování. Na ty, které se psa týkají, se zeptejte a napište je do `message` v poptávce. Kastrace psa má vlastní pole `neutered` v `prepare_inquiry_form` a `send_inquiry`; `get_price_quote` ho nepřijímá. Rozpětí sami neupravujte, jen řekněte, že hotel k těmto údajům přihlédne. Na některé z nich se ptá přímo poptávkový formulář na webu. Člověku, který je chce raději vyplnit tam, můžete nabídnout odkaz na formulář z pole `inquiry`.

## Když je termín plný

`fullDays` obsahuje plné nebo uzavřené dny. U denního hlídání a schůzky se ověřuje jen první den dotazu a den schůzky je uveden i tehdy, když ho její pravidla nedovolují. `notOffered` obsahuje pokoje nebo službu, které se za zadaných okolností neprodávají. Před nabídkou pokoje ověřte, že žádný požadovaný den není v `fullDays` a pokoj ani služba nejsou v `notOffered`.

Nástroj pro hledání nejbližšího termínu neexistuje. U pobytu se pomocí `check_availability` jednou zeptejte na širší období kolem požadovaných dat se stejným počtem psů, velikostmi a odpověďmi `bite`. Vyberte stejně dlouhé termíny bez dne z `fullDays`, nejbližší původnímu termínu jako první. Při výběru kandidátů ignorujte `notOffered` a `occupancy` za široké období. Každý termín, který chcete nabídnout, ověřte pomocí `get_price_quote` pro jeho přesná data a znovu zkontrolujte `fullDays` a `notOffered`. Nabídněte nejvýše tři takto ověřené možnosti. Neptejte se po jednotlivých dnech. Pokud server širší období odmítne jako `too_long`, `too_far` nebo `in_past`, zkraťte je nebo posuňte do přijímaného rozsahu. Čtecí nástroje odpovědí i na termín, který začíná dnes nebo dříve, ale poptávka ho odmítne. Nabízejte proto jen termíny, které začínají až po dnešním dni. U pokoje, který má `wholeHouse` true, není ani termín bez plných dnů potvrzený. Řekněte, že volný dům potvrdí hotel. O změně termínu rozhoduje člověk.

U schůzky se pomocí `check_availability` ptejte vždy na jeden den, protože `takenHours` platí jen pro první den dotazu. Nabídněte začátek, který popis nástroje připouští a který není v `takenHours`. Pokud je den schůzky nebo denního hlídání v `fullDays`, zeptejte se člověka na jiný den a ověřte ho stejně.

## Nabídka v jazyce člověka

Odpovězte v jeho jazyce. Uveďte termín, pokoj a orientační rozpětí v Kč, vysvětlete, na čem závisí konečná cena a co ještě není známé. Řekněte, že nic není rezervováno. Například:

> Pro [termín] vychází [pokoj] orientačně na [cenové rozpětí] Kč. Konečnou cenu hotel potvrdí, až bude znát [zbývající údaje]. Ještě je potřeba doplnit [neznámé údaje]. Nic není rezervováno.

## Před odesláním poptávky

Po souhlasu se sdílením kontaktních údajů si je vyžádejte. Zjistěte službu, termín, případně pokoj, údaje o psech, potřebné časy a případné dotazy nebo zvláštní potřeby. Pokud je odpověď v `bite` ano, položte i otázku pole `biteDog`. U většího počtu psů, než pro kolik nástroj čte údaje, domluví hotel podrobnosti telefonicky, viz [parametry nástrojů](tools.md). Používejte jen údaje, které sdělil. Zeptejte se, zda chce dostávat novinky hotelu e-mailem. Pokud je odmítne, nastavte `newsletterOptOut` na true. Hodnota false ani vynechání nezaznamená novou volbu a předchozí preference zůstane.

Očkování, zvláštní potřeby a další údaje bez vlastního pole uveďte do `message` a dodržte délku popsanou v [parametrech nástrojů](tools.md). Do `language` uveďte jazyk člověka, pokud je podporován. `promoCode` přidejte, jen pokud jej člověk sdělil. Ukažte souhrn s kontaktem, službou, termínem, pokojem, psy, časy, zprávou, slevovým kódem a volbou novinek podle potřeby. Před voláním `send_inquiry` získejte výslovné ano a teprve poté nastavte `confirmedByUser` na true. Pokud se po tomto ano a před odesláním něco změní, ukažte nový souhrn a požádejte o nové ano. Už odeslanou poptávku neopravujte ani nedoplňujte další poptávkou, předejte člověku kontakt na hotel.

## Po odeslání poptávky

| Co přišlo | Co to znamená | Co udělat |
| --- | --- | --- |
| Přijetí s `inquiryNumber` | Poptávka byla odeslána s číslem. | Sdělte číslo a řekněte, že hotel odpoví. |
| Přijetí s `inquiryNumber` null | Poptávka byla uložena bez čísla. | Neposílejte ji znovu. Řekněte, že hotel odpoví. |
| `repeated` true | Poptávka odpovídá dřívější poptávce téhož člověka. Změněné odpovědi o psech se k ní nepřidaly a slevový kód se nezpracoval. | Neposílejte ji znovu. Řekněte, že hotel poptávku už má. Pokud měla něco opravit nebo doplnit, předejte člověku kontakt na hotel, aby to hotelu sdělil sám. |
| `promo` má hodnotu `not_applied` | Poptávka byla odeslána, ale slevový kód se nepoužil. | Řekněte to člověku. Kvůli kódu neposílejte poptávku znovu. |
| `validation` | Server poptávku odmítl kvůli údajům k opravě. | Řiďte se uvedenými poli a požádejte člověka o opravu. Před novým odesláním ukažte změněný souhrn a získejte nové ano. |
| `full` | Požadované dny jsou plné nebo uzavřené. | Vysvětlete odmítnuté dny a před novou schválenou poptávkou proberte jiné možnosti. |
| `hour_taken` | Požadovaný čas schůzky je obsazený. | Vysvětlete odmítnutý čas a před novou schválenou poptávkou domluvte jiný. |
| `rate` nebo `day_cap` | Byl dosažen limit. | Předejte odkaz na formulář a telefon, pokud je odmítnutí uvádí, a skončete. Neměňte kontaktní údaje kvůli obejití limitu. |
| `server` | Výsledek není známý. | Sami poptávku neposílejte znovu. Řekněte to člověku a předejte mu kontakt na hotel. |
| Žádná odpověď, například vypršení času nebo přerušení spojení | Výsledek není známý. | Sami poptávku neposílejte znovu. Řekněte to člověku a předejte mu kontakt na hotel. Pozdější odmítnutí `rate` neříká, zda první poptávka dorazila. |

Poptávka je nezávazná a nic nerezervuje. Hotel k ní neposílá potvrzovací e-mail. Odpoví sám telefonicky nebo e-mailem.

## Když server neodpovídá na čtecí nástroj

Odmítnutí, které jmenuje údaje k opravě, je odpověď. Opravte je a zeptejte se znovu. Když server odmítne kvůli příliš mnoha dotazům, počkejte tak dlouho, jak uvádí. Jinak po krátké prodlevě zkuste čtecí nástroj ještě jednou. Pokud stále neodpovídá, nabídněte poptávkový formulář nebo telefon hotelu. Neodpovídejte z paměti ani podle ukázek v README.

## Co můžete sdělit a co potvrzuje hotel

Můžete sdělit:

- Co skutečně uvádějí aktuální zdroje a odpovědi nástrojů, včetně orientačního cenového rozpětí a uvedených podmínek.
- Že poptávka je nezávazná a nic není rezervováno.

Hotel potvrzuje:

- Konečnou cenu a to, zda může požadovaný pobyt nebo službu přijmout.
- Zda je v daném termínu volný pokoj, který má `wholeHouse` true. `fullDays` je pro všechny pokoje stejné, takže den, který v něm není, ještě neznamená, že je volný celý dům.
- Nezodpovězené otázky o zdraví, chování nebo zvláštních potřebách psa.
