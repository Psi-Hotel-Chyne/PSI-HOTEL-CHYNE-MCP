# Narzędzia MCP

[English](../en/tools.md) · [Česky](../cs/tools.md) · [Slovenčina](../sk/tools.md) · **Polski** · [Deutsch](../de/tools.md) · [Українська](../uk/tools.md)

[Strona główna](README.md) · [Połączenie i przykłady](connection.md) · [Poradnik dla agentów AI](agent-guide.md) · **Narzędzia** · [Zmiany serwera produkcyjnego](server-changelog.md) · [Historia wydań](release-changelog.md) · [Bezpieczeństwo](security.md)



Kolumny znaczeń odtwarzają opisy ze schematów tam, gdzie zostały podane.

`check_availability`, `get_price_quote` i `prepare_inquiry_form` odrzucają nieznane parametry, podając ich nazwę, bez zwracania ich wartości. Nie należy podawać danych osobowych w tych narzędziach ani w żadnych linkach.

Przed poproszeniem o imię i nazwisko, numer telefonu lub adres e-mail należy zapytać o zgodę na ich użycie w tym zapytaniu. Bez wyraźnego „tak” należy przekazać osobie link z `prepare_inquiry_form`, aby sama wpisała swoje dane kontaktowe. Mając zgodę, należy osobno poprosić o akceptację uzupełnionego podsumowania przed wywołaniem `send_inquiry`. Serwer nie może sprawdzić, czy zgoda została uzyskana. `confirmedByUser` sygnalizuje wyłącznie akceptację zapytania.

## `get_hotel_info`

**Informacje o hotelu**

Zwraca usługi hotelu, jego pokoje z cenami za 24 godziny w CZK, klasy wielkości psów, regułę sezonu i dopłaty, dane kontaktowe oraz linki do formularza zapytania, cennika i regulaminu. Tylko odczyt; nic nie zostaje zarezerwowane.

Adnotacje to `readOnlyHint: true`, `destructiveHint: false` i `openWorldHint: false`.

### Parametry

To narzędzie przyjmuje pusty obiekt.

### Wynik

| Pole | Typ | Znaczenie |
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
| `lengthDiscounts` | array of objects | Progi zniżki za dłuższy pobyt, puste, gdy zniżka nie obowiązuje. Nie dotyczy VIP ani dni sezonu i nigdy nie łączy się z kodem rabatowym. |
| `season` | object | Sezon trwa od fromMonthDay do toMonthDay włącznie, przez przełom roku. |
| `heatSurchargeCzkPerDogPerDay` | number | |
| `intactMaleSurchargeCzkPerDogPerDay` | number | Dopłata za niewykastrowanego samca za dzień pobytu w CZK; nigdy nie dotyczy suki. VIP ma ją w cenie, a opieka dzienna jej nie nalicza. 0 oznacza brak takiej dopłaty. |
| `puppySurchargeCzkPerDogPerDay` | number | Dopłata za szczenię do 12 miesięcy za dzień pobytu w CZK, oprócz dopłaty za wielkość, nigdy razem z dopłatą za niewykastrowanego samca. VIP ma ją w cenie, a opieka dzienna jej nie nalicza. 0 oznacza brak takiej dopłaty. |
| `padCzk` | number | Cena jednej podkładki dla suki w cieczce, w CZK. |
| `padsPerDayMin` | number | Najmniejsza liczba podkładek, jakiej suka w cieczce potrzebuje dziennie. |
| `padsPerDayMax` | number | Największa liczba podkładek, jakiej suka w cieczce potrzebuje dziennie. |
| `links` | object | |

### Pola w każdym elemencie `services[]`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `key` | string (`stay`, `daycare`, `meeting`) | |
| `free` | boolean | |
| `hasRoomTiers` | boolean | Prawda, gdy pobyt jest rezerwowany w kategorii pokoju; ceny znajdują się w rooms. |
| `multiDay` | boolean | |
| `bookedByTheHour` | boolean | |
| `priceCzkPerDog` | number or null | Cena za psa dla usługi bez kategorii pokojowych; null dla pobytu i dla usługi bezpłatnej. |
| `soldInSeason` | boolean | Fałsz, gdy formularz odrzuca tę usługę w sezonie; dla pobytu należy sprawdzić rooms[].soldInSeason. |
| `passes` | array of objects | Przedpłacone karnety dla jednego wskazanego psa, zamawiane na stronie internetowej hotelu, telefonicznie lub na miejscu, nie przez te narzędzia; ważne od dnia zapłaty. |

### Pola w każdym elemencie `services[].passes[]`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `entries` | number | |
| `priceCzk` | number | |
| `validMonths` | number | |

### Pola w każdym elemencie `rooms[]`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `key` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) | |
| `name` | string | |
| `priceCzkPer24h` | number | |
| `dogsCovered` | number | Ile psów z jednego gospodarstwa domowego obejmuje cena. |
| `walksPerDay` | number | |
| `dailyPhoto` | boolean | |
| `bathFromDays` | integer | Najkrótsza długość pobytu w naliczanych dniach, od której jedna kąpiel każdego psa jest wliczona w cenę pokoju; pole pominięte, gdy kąpiel jest płatna osobno. |
| `lengthDiscount` | boolean | Czy do tego pokoju stosuje się zniżka za dłuższy pobyt. |
| `takesPromo` | boolean | Czy kod rabatowy może obniżyć cenę pobytu w tym pokoju. |
| `allInclusive` | boolean | Prawda, gdy pokój obejmuje wszystkie dopłaty. Dodatkowe spacery ponad walksPerDay są nadal rozliczane osobno. |
| `wholeHouse` | boolean | Prawda, gdy rezerwacja zajmuje cały dom na swoje dni. |
| `soldInSeason` | boolean | |

### Pola w każdym elemencie `dogSizes[]`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `key` | string (`small`, `medium`, `large`, `giant`) | |
| `fromKg` | number | Wielkość zaczyna się powyżej tej wagi. |
| `toKg` | number or null | Wielkość kończy się na tej wadze włącznie; null oznacza brak górnego ograniczenia. |
| `surchargeCzkPerDogPerDay` | number | Dopłata za wielkość za psa i dzień w CZK. |
| `heatPantiesCzkPerStay` | number | Majtki dla suki w cieczce tej wielkości, naliczane raz za pobyt, w CZK. |
| `bathCzkPerStay` | number | Jedna kąpiel psa tej wielkości (szampon, suszenie i szczotkowanie, bez strzyżenia), naliczana raz za pobyt w CZK, gdy nie jest wliczona. |

### Pola w każdym elemencie `lengthDiscounts[]`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `fromDays` | integer | Najmniejsza liczba nieprzerwanych naliczanych dni dla tej zniżki. |
| `percent` | number | Zniżka procentowa na cały pobyt. |

### Pola w elemencie `season`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `fromMonthDay` | string | |
| `toMonthDay` | string | |
| `surchargeCzkPerDogPerDay` | number | |

### Pola w elemencie `links`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `inquiryForm` | string | |
| `priceList` | string | |
| `terms` | string | |
| `privacy` | string | |
| `openapi` | string | |
| `llmsTxt` | string | |

## `check_availability`

**Sprawdzanie dostępności**

Informuje, które dni zakresu dat są pełne lub zamknięte dla danej usługi. fullDays wymienia dni zamknięte i pełne: dzień, którego tam nie ma, jest otwarty i ma miejsce, ale poniższe reguły nadal mogą go wykluczyć. occupancy to przybliżony poziom (low, medium lub high) albo null. Dla opieki dziennej i godzinnego spotkania sprawdzany jest tylko pierwszy dzień zakresu, dlatego należy pytać zawsze o jeden dzień. Dla spotkania fullDays wymienia go także wtedy, gdy nie pozwalają na niego zasady spotkania, a takenHours wymienia jego zajęte godziny rozpoczęcia. Spotkanie wymaga dnia przypadającego na jutro lub później, który nie jest niedzielą, oraz godziny rozpoczęcia od 10:00 do 18:00, której nie ma w takenHours. notOffered wymienia pokoje lub całą usługę, których hotel nie sprzedaje na te daty, dla tej liczby psów lub dla psa agresywnego wobec innych psów; nigdy nie należy ich proponować, nawet w dniach nieobecnych w fullDays. Odpowiedź zawiera link do wstępnie wypełnionego niezobowiązującego formularza zapytania. Tylko odczyt; nic nie zostaje zarezerwowane.

Adnotacje to `readOnlyHint: true`, `destructiveHint: false` i `openWorldHint: false`.

### Parametry

| Parametr | Typ | Wymagany | Dozwolone wartości | Znaczenie |
| --- | --- | --- | --- | --- |
| `service` | string | Nie | `stay`, `daycare`, `meeting` | Usługa; pominięcie oznacza pobyt. |
| `variant` | string | Nie | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Wariant pokoju. |
| `from` | string | Tak | | Pierwszy dzień, YYYY-MM-DD. |
| `to` | string | Tak | | Ostatni dzień, YYYY-MM-DD. |
| `dogs` | integer | Nie | | Liczba psów; pominięcie oznacza jednego. |
| `sizes` | array of strings | Nie | Każdy element to `small`, `medium`, `large`, `giant` lub `""`. | Wielkość każdego psa, po kolei; pusty element oznacza nieznaną. |
| `bite` | array of strings | Nie | Każdy element to `no`, `yes` lub `""`. | Czy każdy pies kiedykolwiek był agresywny wobec innych psów, po kolei, zgodnie z tym, co powiedziała osoba; pusty element oznacza brak odpowiedzi. Przy 1 do 2 psów yes oznacza pobyt tylko w VIP. Powyżej 2 psów ta odpowiedź jest ignorowana; szczegóły należy omówić z hotelem telefonicznie. |

### Wynik

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `fullDays` | array of strings | Daty, które są pełne lub zamknięte, YYYY-MM-DD; w przypadku opieki dziennej i spotkania sprawdzany jest tylko pierwszy dzień zapytania, a dzień spotkania jest podany także wtedy, gdy nie pozwalają na niego jego zasady. |
| `occupancy` | string (`low`, `medium`, `high`) or null | Przybliżony poziom obłożenia albo null, gdy niedostępny. |
| `takenHours` | array of strings | Zajęte godziny rozpoczęcia spotkań, HH:MM. |
| `notOffered` | array of objects | Pokoje lub cała usługa, których hotel nie sprzedaje na te daty, dla tej liczby psów lub dla psa agresywnego wobec innych psów, każdy z powodem. |
| `inquiry` | string | Link do wstępnie wypełnionego formularza zapytania, gdy dostępny. |

### Pola w każdym elemencie `notOffered[]`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Klucz odrzuconego pokoju albo null, gdy cała usługa jest niedostępna. |
| `reason` | string (`season_variant`, `variant_dogs`, `season_service`, `vip_only`) | Kod wyjaśniający, dlaczego oferta jest niedostępna. |
| `term` | integer | Pozycja odrzuconego terminu pobytu na liście terminów, 1 = pierwszy; tylko przy zapytaniu o kilka terminów. |

## `get_price_quote`

**Pobieranie orientacyjnej wyceny**

Podaje orientacyjną cenę za każdy oferowany pokój lub dla usługi bez pokoi (zakres od czk do czkMax) na podane daty, dla liczby psów oraz, gdy są znane, wielkości, odpowiedzi o cieczce i odpowiedzi o agresji wobec psów każdego psa, wraz z dostępnością tych samych dat. Należy poprosić osobę o wielkości i odpowiedzi o cieczkę; lista missing mówi, czego wciąż brakuje. Cena jest orientacyjna, a ostateczną cenę potwierdza hotel. Tylko odczyt; nic nie zostaje zarezerwowane. Termin heat (cieczka) oznacza u suki okres rui (czeski: hárání), nigdy pogodę.

Adnotacje to `readOnlyHint: true`, `destructiveHint: false` i `openWorldHint: false`.

### Parametry

| Parametr | Typ | Wymagany | Dozwolone wartości | Znaczenie |
| --- | --- | --- | --- | --- |
| `service` | string | Nie | `stay`, `daycare`, `meeting` | Usługa; pominięcie oznacza pobyt. |
| `variant` | string | Nie | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Wariant pokoju. |
| `from` | string | Tak | | Pierwszy dzień, YYYY-MM-DD. |
| `to` | string | Tak | | Ostatni dzień, YYYY-MM-DD. |
| `dogs` | integer | Nie | | Liczba psów; pominięcie oznacza jednego. |
| `sizes` | array of strings | Nie | Każdy element to `small`, `medium`, `large`, `giant` lub `""`. | Wielkość każdego psa, po kolei; pusty element oznacza nieznaną. |
| `bite` | array of strings | Nie | Każdy element to `no`, `yes` lub `""`. | Czy każdy pies kiedykolwiek był agresywny wobec innych psów, po kolei, zgodnie z tym, co powiedziała osoba; pusty element oznacza brak odpowiedzi. Przy 1 do 2 psów yes oznacza pobyt tylko w VIP. Powyżej 2 psów ta odpowiedź jest ignorowana; szczegóły należy omówić z hotelem telefonicznie. |
| `heat` | array of strings | Nie | Każdy element to `now`, `soon`, `no`, `male`, `unknown` lub `""`. | Odpowiedź o cieczce każdego psa, po kolei; pusty element oznacza brak odpowiedzi. Termin heat (cieczka) oznacza u suki okres rui (czeski: hárání), nigdy pogodę. |

### Wynik

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `service` | string (`stay`, `daycare`, `meeting`) | Żądana usługa. |
| `from` | string | Pierwsza data, YYYY-MM-DD. |
| `to` | string | Ostatnia data, YYYY-MM-DD. |
| `dogs` | number | Liczba psów w pytaniu. |
| `currency` | string (`CZK`) | Waluta cen. |
| `indicative` | boolean (`true`) | Wycena jest orientacyjna i niczego nie rezerwuje. |
| `quotes` | array of objects | Orientacyjne ceny dla oferowanych pokoi lub usługi. |
| `notOffered` | array of objects | Pokoje lub cała usługa, których hotel nie sprzedaje na te daty, dla tej liczby psów lub dla psa agresywnego wobec innych psów, każdy z powodem. Każdy element zawiera why, czyli powód wyrażony słowami; reason to jego kod. |
| `missing` | array of objects | Psy, których wielkość lub odpowiedź o cieczce nie zostały podane. Ich brakujące odpowiedzi liczą się jako najtańsza w czk i jako najdroższa w czkMax; należy zapytać osobę i poprosić ponownie o bardziej pewny zakres. Każdy element zawiera ask, czyli pytanie do zadania osobie. |
| `deposit` | object or null | Zaliczka za pobyt, gdyby zapytanie zostało dzisiaj wysłane i potwierdzone. Jeśli co najmniej jeden pokój ma cenę, null oznacza, że zaliczka nie jest wymagana. Wyjątkiem jest przyjazd dokładnie za 3 dni od dziś: zaliczka jest wymagana, jeśli uzgodniona godzina przyjazdu wypada ponad 72 godziny po wysłaniu zapytania. Jeśli żaden pokój nie ma ceny, null nic nie mówi o zaliczce. Należy kierować się deposit.rule i [aktualnym regulaminem](https://psihotelchyne.cz/podminky-pobytu). |
| `availability` | object | Dostępność na te same daty. |
| `inquiry` | string or null | Link do wstępnie wypełnionego formularza zapytania albo null, gdy niedostępny. |

### Pola w każdym elemencie `quotes[]`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Klucz pokoju albo null dla usługi bez pokoi. |
| `depositCzk` | number or null | Najniższa orientacyjna zaliczka w CZK dla tego pokoju, gdyby zapytanie zostało dzisiaj wysłane i potwierdzone. Należy użyć zwróconej kwoty i deposit.rule. Null, gdy zaliczka nie jest wymagana. |
| `depositCzkMax` | number or null | Najwyższa orientacyjna zaliczka w CZK dla tego pokoju, gdyby zapytanie zostało dzisiaj wysłane i potwierdzone. Należy użyć zwróconej kwoty. Nie należy obliczać jej z czkMax. Dopłaty za niekastrowanego samca i za szczenię nie są w niej uwzględnione i podnoszą rzeczywistą zaliczkę. Null, gdy zaliczka nie jest wymagana. |
| `czk` | number | Najniższa orientacyjna cena całego pobytu w CZK. Brak odpowiedzi o wielkości lub cieczce liczy się jako najtańsza. Cena to zakres od czk do czkMax; ostateczną cenę potwierdza hotel. |
| `czkMax` | number | Najwyższa orientacyjna cena całego pobytu w CZK. Brak odpowiedzi o wielkości lub cieczce liczy się jako najdroższa. Może też obejmować dopłatę za niekastrowanego samca lub za szczenię, o które to pytanie nie pyta, więc może być wyższa niż czk, nawet gdy missing jest puste. Równa czk, gdy range ma wartość false. |
| `range` | boolean | Czy maksimum przekracza cenę minimalną. |
| `days` | number | Liczba naliczonych dni. |
| `unitCzk` | number | Cena bazowa w CZK za dzień: za naliczony pokój przy pobycie (pokój może obejmować więcej niż jednego psa), za psa przy opiece dziennej i zero za bezpłatne spotkanie. |
| `seasonCzk` | number | Dopłata sezonowa zawarta w cenie minimalnej w CZK. |
| `sizeCzk` | number | Dopłata za wielkość zawarta w cenie minimalnej w CZK. |
| `sizeCzkMax` | number | Dopłata za wielkość zawarta w czkMax. Brak odpowiedzi o wielkości liczy się jako najdroższa. |
| `heatCzkMax` | number | Dopłata za cieczkę zawarta w czkMax. Termin heat (cieczka) oznacza u suki okres rui (czeski: hárání), nigdy pogodę. Majtki i podkładki nie są jej częścią; znajdują się w heatSuppliesCzkMax. |
| `heatSuppliesCzkMax` | number | Majtki i podkładki dla suki w cieczce, zawarte w czkMax i niebędące częścią heatCzkMax. |
| `lengthDiscountPercent` | number | Procent zniżki za dłuższy pobyt już uwzględniony w wycenie albo zero, gdy żadna zniżka nie obowiązuje. |
| `lengthDiscountCzk` | number | Zniżka za dłuższy pobyt w CZK, już odjęta od najniższej ceny czk, albo zero bez zniżki. |
| `bathIncluded` | boolean | Czy przy tej długości pobytu jedna kąpiel każdego psa jest wliczona w cenę pokoju; płatna kąpiel nie jest ujęta w wycenie. |
| `allInclusive` | boolean | Czy wybrany pokój obejmuje wszystko. |

### Pola w każdym elemencie `notOffered[]`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Klucz odrzuconego pokoju albo null, gdy cała usługa jest niedostępna. |
| `reason` | string (`season_variant`, `variant_dogs`, `season_service`, `vip_only`) | Kod wyjaśniający, dlaczego oferta jest niedostępna. |
| `term` | integer | Pozycja odrzuconego terminu pobytu na liście terminów, 1 = pierwszy; tylko przy zapytaniu o kilka terminów. |
| `why` | string | Powód wyrażony słowami; reason to jego kod. |

### Pola w każdym elemencie `missing[]`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `dog` | number | Pozycja psa, liczona od 1. |
| `field` | string (`size`, `heat`) | Pole bez odpowiedzi. |
| `ask` | string | Pytanie do zadania osobie, aby uzyskać tę odpowiedź. |

### Pola w elemencie `deposit`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `percent` | number | Procent zaliczki. |
| `dueDays` | number | Rzeczywista liczba dni na zapłatę po wezwaniu do wpłaty zaliczki. Okres płatności może być krótszy, gdy przyjazd jest blisko. |
| `rule` | string | Zasady zaliczki i anulowania. |

### Pola w elemencie `availability`

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `fullDays` | array of strings | Daty, które są pełne lub zamknięte, YYYY-MM-DD; w przypadku opieki dziennej i spotkania sprawdzany jest tylko pierwszy dzień zapytania, a dzień spotkania jest podany także wtedy, gdy nie pozwalają na niego jego zasady. |
| `occupancy` | string (`low`, `medium`, `high`) or null | Przybliżony poziom obłożenia albo null, gdy niedostępny. |
| `takenHours` | array of strings | Zajęte godziny rozpoczęcia spotkań, HH:MM. |
| `notOffered` | array of objects | Pokoje lub cała usługa, których hotel nie sprzedaje na te daty, dla tej liczby psów lub dla psa agresywnego wobec innych psów, każdy z powodem. |

## `prepare_inquiry_form`

**Przygotowanie formularza zapytania**

Tworzy link do formularza hotelu wyłącznie z danych pobytu. Nigdy nie należy umieszczać danych kontaktowych osoby. Należy przekazać osobie zwrócony link bez zmian i wskazać pominięte pola. Osoba sama uzupełnia dane kontaktowe i wysyła formularz. Tylko odczyt. Nic nie zostaje wysłane ani zarezerwowane.

Adnotacje to `readOnlyHint: true`, `destructiveHint: false` i `openWorldHint: false`.

Należy użyć tego narzędzia, jeśli osoba chce sama wysłać zapytanie albo nie zgodziła się wyraźnie na udostępnienie danych kontaktowych. Należy zadawać jedno pytanie naraz i podawać dostępne opcje. Należy pomijać to, co już zostało odpowiedziane. O godziny, dodatkowe pobyty i kod promocyjny należy pytać tylko wtedy, gdy osoba o to poprosi.

Link zawiera w swoim adresie URL podane dane psów i kod promocyjny. Należy zachować go w poufności. Osoba może dodać kolejne daty i datę zakończenia cieczki bezpośrednio w formularzu. Te pola są poza schematem wejściowym narzędzia. Formularz sprawdza dostępność przy otwarciu. Hotel sprawdza promocję przy wysłaniu zapytania.

### Parametry

| Parametr | Typ | Wymagany | Dozwolone wartości | Znaczenie |
| --- | --- | --- | --- | --- |
| `service` | string | Nie | `stay`, `daycare`, `meeting` | Pominięcie oznacza pobyt, dla którego wymagany jest variant. |
| `from` | string | Tak | Do 4000 znaków | Pierwszy dzień, YYYY-MM-DD. |
| `to` | string | Nie | Do 4000 znaków | Ostatni dzień, YYYY-MM-DD. Pomijany przy jednym dniu. |
| `variant` | string | Nie | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Wymagany klucz pokoju dla pobytu; należy wybrać vip, gdy przy 1 do 2 psów któryś pies jest agresywny wobec innych psów. Należy pominąć dla innych usług. |
| `dogCount` | integer or string | Tak | Liczba całkowita od 0 do 4 lub ciąg `more`. | Liczba całkowita od 0 do 4, zgodnie z zasadami usługi; 0 dotyczy spotkania. "more" oznacza więcej niż 2 psy. Powyżej 2 rekordy psów są ignorowane, a szczegóły ustala się z hotelem telefonicznie. |
| `dogs` | array of objects | Tak | Do 4 elementów | Rekordy psów po kolei, od zera do 4. Rekordy są odczytywane tylko dla 1 do 2 psów; powyżej 2, także przy "more", są ignorowane, a szczegóły ustala się z hotelem telefonicznie. |
| `arrivalTime` | string | Nie | Do 4000 znaków | Przywiezienie jako pełna godzina od 08:00 do 20:00 albo puste, jeśli ustalone później. Wymagane przy opiece dziennej; przy spotkaniu należy podać godzinę rozpoczęcia od 10:00 do 18:00. |
| `departureTime` | string | Nie | Do 4000 znaków | Odbiór jako pełna godzina od 08:00 do 20:00 albo puste, jeśli ustalone później. Wymagane przy opiece dziennej i ściśle po przywiezieniu; przy spotkaniu należy pozostawić puste. |
| `language` | string | Nie | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | Język zapytania; domyślnie język domyślny strony. |
| `promoCode` | string | Nie | Do 80 znaków | Opcjonalny kod promocyjny podany przez osobę. |

### Pola w każdym elemencie `dogs[]`

| Parametr | Typ | Wymagany | Dozwolone wartości | Znaczenie |
| --- | --- | --- | --- | --- |
| `name` | string | Tak | Do 60 znaków | Imię psa. |
| `breed` | string | Tak | Do 80 znaków | Rasa psa podana przez osobę. |
| `size` | string | Nie | `small`, `medium`, `large`, `giant` | Wielkość według wagi, nie rasy: small: do 10 kg włącznie; medium: powyżej 10 kg i do 20 kg włącznie; large: powyżej 20 kg i do 30 kg włącznie; giant: powyżej 30 kg. Wymagana przy pobycie z 1 do 2 psów, chyba że rasa określa wielkość; mieszaniec ani rasa, której wzorzec obejmuje granicę wielkości, tego nie robi, więc w razie wątpliwości należy zapytać o wagę i podać wielkość. Wielkość poniżej wzorca rasy liczy się jako brakująca. Niewymagana przy opiece dziennej ani przy spotkaniu. |
| `sex` | string | Nie | `male`, `female` | Płeć psa. Przy wycenie pies płci męskiej jest traktowany tak, jakby odpowiedź heat miała wartość male. |
| `neutered` | string | Nie | `no`, `yes` | Czy ten pies (samiec) jest wykastrowany? Odczytywane tylko przy płci male; formularz pyta o to tylko przy pobycie. Niewykastrowany samiec może kosztować więcej za dzień pobytu, dlatego należy zapytać osobę i nigdy nie zgadywać. |
| `heat` | string | Nie | `now`, `soon`, `no`, `male`, `unknown` | Cieczka suki: now oznacza cieczkę teraz, soon oznacza możliwą cieczkę w czasie pobytu, no oznacza brak cieczki, male oznacza psa płci męskiej, unknown oznacza, że osoba nie wie. |
| `bite` | string | Nie | `no`, `yes` | Czy pies kiedykolwiek był agresywny wobec innych psów? Wymagane przy pobycie i przy opiece dziennej z 1 do 2 psów; opcjonalne przy spotkaniu. Przy 1 do 2 psów yes oznacza pobyt tylko w VIP. Powyżej 2 psów ta odpowiedź jest ignorowana; szczegóły należy omówić z hotelem telefonicznie. |
| `biteDog` | string | Nie | `no`, `yes` | Czy pies kiedykolwiek ugryzł psa innej osoby? Pytanie zadawane tylko wtedy, gdy bite ma wartość yes; wtedy wymagane przy pobycie i przy opiece dziennej z 1 do 2 psów. |
| `bath` | string | Nie | `no`, `yes` | Opcjonalna kąpiel tego psa podczas pobytu (szampon, suszenie i szczotkowanie, bez strzyżenia; raz za pobyt, bezpłatna w wariantach i przy długościach pobytu, które ją obejmują, w innych przypadkach naliczana według wielkości). Tylko przy pobycie z 1 do 2 psów; przy opiece dziennej ustala się ją telefonicznie, a ta odpowiedź jest ignorowana. Nigdy nie należy jej zgadywać; trzeba zapytać osobę. |

### Wynik

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `inquiry` | string | Link do formularza hotelu z przyjętymi danymi pobytu. Nic nie zostało wysłane. |
| `omitted` | array of strings | Ścieżki podanych pól, których link do formularza nie mógł przenieść. Należy je sprawdzić w formularzu. |

Link otwiera formularz w języku podanym w `language`, a bez niego po czesku. Ścieżki psów używają indeksów od zera, na przykład `dogs[0].biteDog`.

## `send_inquiry`

**Wysyłanie niezobowiązującego zapytania**

Wysyła niezobowiązujące zapytanie do hotelu w imieniu osoby, którą reprezentujesz. Nie jest to rezerwacja i niczego nie rezerwuje; hotel odpowiada telefonicznie lub e-mailem. Należy je wywołać tylko po tym, jak osoba zaakceptuje podsumowanie zapytania, i dopiero wtedy ustawić confirmedByUser na true. Telefon i adres e-mail osoby są wymagane. Opisy pól mówią, jakich odpowiedzi o psie wymaga każda usługa; odrzucenie wymienia te, których wciąż brakuje. Odpowiedzi o usposobieniu, gryzieniu i cieczce muszą pochodzić od osoby. Należy zapytać, czy osoba chce otrzymywać e-maile z nowościami hotelu, i ustawić newsletterOptOut na true, gdy nie chce. Odrzucenie to błąd, który wymienia pola do poprawienia albo czas oczekiwania.

**Nie należy wywoływać `send_inquiry` w celach testowych. Wysyła prawdziwe zapytanie do hotelu.**

Adnotacje to `readOnlyHint: false`, `destructiveHint: true` i `openWorldHint: false`. Narzędzie jest oznaczone jako destrukcyjne, ponieważ powtórzone zapytanie jest łączone z istniejącym zapytaniem w hotelu, a `newsletterOptOut` zmienia preferencje dotyczące nowości u istniejącego klienta.

### Parametry

| Parametr | Typ | Wymagany | Dozwolone wartości | Znaczenie |
| --- | --- | --- | --- | --- |
| `confirmedByUser` | boolean | Tak | `true` | Musi mieć wartość true: osoba poprosiła o wysłanie tego zapytania i zaakceptowała jego treść. |
| `name` | string | Tak | Do 120 znaków | Imię i nazwisko osoby składającej zapytanie. |
| `phone` | string | Tak | Do 40 znaków | Numer telefonu osoby do odpowiedzi hotelu. |
| `email` | string | Tak | Do 160 znaków | Adres e-mail osoby do odpowiedzi hotelu: prawidłowy adres o długości najwyżej 160 znaków. |
| `service` | string | Nie | `stay`, `daycare`, `meeting` | Pominięcie oznacza pobyt, dla którego wymagany jest variant. |
| `from` | string | Tak | Do 4000 znaków | Pierwszy dzień, YYYY-MM-DD. |
| `to` | string | Nie | Do 4000 znaków | Ostatni dzień, YYYY-MM-DD. Pomijany przy jednym dniu. |
| `variant` | string | Nie | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Wymagany klucz pokoju dla pobytu; należy wybrać vip, gdy przy 1 do 2 psów któryś pies jest agresywny wobec innych psów. Należy pominąć dla innych usług. |
| `dogCount` | integer or string | Tak | Liczba całkowita od 0 do 4 lub ciąg `more`. | Liczba całkowita od 0 do 4, zgodnie z zasadami usługi; 0 dotyczy spotkania. "more" oznacza więcej niż 2 psy. Powyżej 2 rekordy psów są ignorowane, a szczegóły ustala się z hotelem telefonicznie. |
| `dogs` | array of objects | Tak | Do 4 elementów | Rekordy psów po kolei, od zera do 4. Rekordy są odczytywane tylko dla 1 do 2 psów; powyżej 2, także przy "more", są ignorowane, a szczegóły ustala się z hotelem telefonicznie. |
| `arrivalTime` | string | Nie | Do 4000 znaków | Przywiezienie jako pełna godzina od 08:00 do 20:00 albo puste, jeśli ustalone później. Wymagane przy opiece dziennej; przy spotkaniu należy podać godzinę rozpoczęcia od 10:00 do 18:00. |
| `departureTime` | string | Nie | Do 4000 znaków | Odbiór jako pełna godzina od 08:00 do 20:00 albo puste, jeśli ustalone później. Wymagane przy opiece dziennej i ściśle po przywiezieniu; przy spotkaniu należy pozostawić puste. |
| `message` | string | Nie | Do 2000 znaków | Opcjonalna wiadomość do hotelu, do 2000 znaków. |
| `language` | string | Nie | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | Język zapytania; domyślnie język domyślny strony. |
| `promoCode` | string | Nie | Do 80 znaków | Opcjonalny kod promocyjny podany przez osobę. |
| `newsletterOptOut` | boolean | Nie | `true`, `false` | True wypisuje osobę z e-maili z nowościami hotelu. False lub pominięcie nie przesyła żadnego wyboru, więc wcześniejszy wybór osoby pozostaje: osoba, która wcześniej się wypisała, pozostaje wypisana. |

### Pola w każdym elemencie `dogs[]`

| Parametr | Typ | Wymagany | Dozwolone wartości | Znaczenie |
| --- | --- | --- | --- | --- |
| `name` | string | Tak | Do 60 znaków | Imię psa. |
| `breed` | string | Tak | Do 80 znaków | Rasa psa podana przez osobę. |
| `size` | string | Nie | `small`, `medium`, `large`, `giant` | Wielkość według wagi, nie rasy: small: do 10 kg włącznie; medium: powyżej 10 kg i do 20 kg włącznie; large: powyżej 20 kg i do 30 kg włącznie; giant: powyżej 30 kg. Wymagana przy pobycie z 1 do 2 psów, chyba że rasa określa wielkość; mieszaniec ani rasa, której wzorzec obejmuje granicę wielkości, tego nie robi, więc w razie wątpliwości należy zapytać o wagę i podać wielkość. Wielkość poniżej wzorca rasy liczy się jako brakująca. Niewymagana przy opiece dziennej ani przy spotkaniu. |
| `sex` | string | Nie | `male`, `female` | Płeć psa. Przy wycenie pies płci męskiej jest traktowany tak, jakby odpowiedź heat miała wartość male. |
| `neutered` | string | Nie | `no`, `yes` | Czy ten pies (samiec) jest wykastrowany? Odczytywane tylko przy płci male; formularz pyta o to tylko przy pobycie. Niewykastrowany samiec może kosztować więcej za dzień pobytu, dlatego należy zapytać osobę i nigdy nie zgadywać. |
| `heat` | string | Nie | `now`, `soon`, `no`, `male`, `unknown` | Cieczka suki: now oznacza cieczkę teraz, soon oznacza możliwą cieczkę w czasie pobytu, no oznacza brak cieczki, male oznacza psa płci męskiej, unknown oznacza, że osoba nie wie. |
| `bite` | string | Nie | `no`, `yes` | Czy pies kiedykolwiek był agresywny wobec innych psów? Wymagane przy pobycie i przy opiece dziennej z 1 do 2 psów; opcjonalne przy spotkaniu. Przy 1 do 2 psów yes oznacza pobyt tylko w VIP. Powyżej 2 psów ta odpowiedź jest ignorowana; szczegóły należy omówić z hotelem telefonicznie. |
| `biteDog` | string | Nie | `no`, `yes` | Czy pies kiedykolwiek ugryzł psa innej osoby? Pytanie zadawane tylko wtedy, gdy bite ma wartość yes; wtedy wymagane przy pobycie i przy opiece dziennej z 1 do 2 psów. |
| `bath` | string | Nie | `no`, `yes` | Opcjonalna kąpiel tego psa podczas pobytu (szampon, suszenie i szczotkowanie, bez strzyżenia; raz za pobyt, bezpłatna w wariantach i przy długościach pobytu, które ją obejmują, w innych przypadkach naliczana według wielkości). Tylko przy pobycie z 1 do 2 psów; przy opiece dziennej ustala się ją telefonicznie, a ta odpowiedź jest ignorowana. Nigdy nie należy jej zgadywać; trzeba zapytać osobę. |

### Wynik

| Pole | Typ | Znaczenie |
| --- | --- | --- |
| `inquiryNumber` | number or null | Numer nowego zapytania; przy powtórzeniu numer wcześniejszego zapytania; null, jeśli zapisano w zapasowym magazynie. |
| `repeated` | boolean | True, jeśli zapytanie zostało rozpoznane jako powtórzenie. |
| `promo` | string (`applied`, `not_applied`, `not_requested`) | Wynik promocji: applied, not_applied albo not_requested, gdy żaden kod nie został przetworzony, także przy powtórzonych zapytaniach. |
