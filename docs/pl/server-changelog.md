# Dziennik zmian działającego serwera

[English](../en/server-changelog.md) · [Česky](../cs/server-changelog.md) · [Slovenčina](../sk/server-changelog.md) · **Polski** · [Deutsch](../de/server-changelog.md) · [Українська](../uk/server-changelog.md)

[Strona główna](README.md) · [Połączenie i przykłady](connection.md) · [Poradnik dla agentów AI](agent-guide.md) · [Narzędzia](tools.md) · **Zmiany serwera produkcyjnego** · [Historia wydań](release-changelog.md) · [Bezpieczeństwo](security.md)



Zmiany w działającym serwerze MCP hotelu pod adresem `https://psihotelchyne.cz/mcp`, które może zauważyć klient MCP lub asystent AI. Od wersji 2.13.2 serwer przykładowy i dokumentacja stosują wersję z MCP Registry. Informacje o wydaniach znajdują się w [CHANGELOG.pl.md](release-changelog.md).

Działający serwer dzieli numer wersji ze stroną internetową hotelu, więc numery pominięte tutaj to wydania bez istotnej zmiany serwera MCP. Działająca wersja znajduje się w `serverInfo.version` odpowiedzi `initialize`. Ceny i dostępność zmieniają się bez nowej wersji. Daty podano w czasie czeskim.

## 2.47.0 (2026-12-31)

- `prepare_inquiry_form` prowadzi teraz do formularza w języku podanym w `language`. Dotąd link zawsze otwierał czeski formularz, a `language` pojawiało się w `omitted`.
- `get_price_quote` dla spotkania bez psa (`dogs` 0) zwraca teraz cenę 0 CZK zamiast pustego `quotes`.
- Opis pola `czkMax` podaje, że górna cena może obejmować dopłatę za niekastrowanego samca lub za szczenię. To jedyna zmiana w `tools/list`.

## 2.45.7 (2026-12-31)

- `tools/list` podaje dla liczb całkowitych `minimum` i `maximum`, a powtarzające się części odpowiedzi wypisuje w całości zamiast `$ref`. Przyjmowane są te same pytania, a odpowiedzi się nie zmieniają.

## 2.45.0 (2026-12-29)

- `get_hotel_info` ma dwa nowe pola, `intactMaleSurchargeCzkPerDogPerDay` i `puppySurchargeCzkPerDogPerDay`. Te kwoty były wcześniej tylko w tekście odpowiedzi.

## 2.43.0 (2026-12-29)

- `send_inquiry` i `prepare_inquiry_form` przyjmują dla każdego samca opcjonalną odpowiedź `neutered` (`yes` lub `no`), więc formularz nie pyta już osoby o kastrację. W `tools/list` to nowe pole, nic innego się w nim nie zmieniło.
- Link do formularza z kolejnym terminem (`term2_date_from` i podobne), w którym brakuje daty lub formularz jej nie przyjmuje, nie traci już tego terminu; formularz pyta o datę.

## 2.42.0 (2026-12-28)

- W `check_availability` i `get_price_quote` link `inquiry` zawiera teraz także przesłaną odpowiedź o agresji, a w `get_price_quote` również odpowiedzi o cieczce `now`, `soon` i `male`. Formularz nie pyta już o nie ponownie. `tools/list` pozostaje bez zmian.
- Link do formularza z `via=ai` otwiera teraz podsumowanie zapytania z ceną. Osoba sprawdza je i uzupełnia tylko to, czego brakuje.

## 2.37.3 (2026-12-27)

- W `send_inquiry` przyjmowane są teraz `newsletterOptOut` wysłane jako tekst `"true"` lub `"false"` oraz `dogs` wysłane jako lista zapisana w tekście JSON; wcześniej wywołanie było odrzucane z `bad_value`. Inny tekst nadal jest odrzucany, a lista wysłana jako tekst ma te same limity co lista wysłana bezpośrednio. To samo dotyczy `dogs` w `prepare_inquiry_form`. `tools/list` pozostaje bez zmian.

## 2.34.2 (2026-12-27)

- Liczba całkowita wysłana jako tekst (`"1"`) jest teraz przyjmowana jako liczba w `dogCount` narzędzi `send_inquiry` i `prepare_inquiry_form` oraz w `dogs` narzędzi `check_availability` i `get_price_quote`; wcześniej wywołanie było odrzucane z `bad_value`. Limity się nie zmieniły. Brak `dogCount` lub `confirmedByUser` jest teraz odrzucany jako `required`, a nie `bad_value`. `tools/list` pozostaje bez zmian.

## 2.34.1 (2026-12-27)

- O zaliczce decyduje teraz godzina: pobyt jej wymaga, gdy uzgodniona godzina przyjazdu wypada ponad 72 godziny po wysłaniu zapytania; bez uzgodnionej godziny nadal liczą się całe dni. Przy przyjeździe dokładnie za 3 dni od dziś `get_price_quote` zwraca `deposit: null`, a warunek podaje tekst odpowiedzi. Mówi o tym także opis pola `deposit` w `tools/list`; nazwy i typy pól się nie zmieniły.

## 2.29.0 (2026-12-26)

- Tekst narzędzia `get_hotel_info` podaje teraz rabat lojalnościowy: 10. pobyt klienta w ciągu jego roku jest tańszy o 10 %, 25. pobyt o 20 %, a 50. pobyt o 30 %. Nie dotyczy VIP ani dni od 23.12 do 1.01, a z rabatów obowiązuje tylko najwyższy. `get_price_quote` go nie uwzględnia, ponieważ narzędzia nie znają klienta. Schematy narzędzi pozostają bez zmian.

## 2.28.0 (2026-12-26)

- Tekst narzędzia `get_hotel_info` informuje teraz również, że klient bez konta może podczas pobytu poprosić o to samo w formularzu zapytania na `https://psihotelchyne.cz/poptavka`. Narzędzia nie mogą wysłać takiej prośby. Schematy narzędzi pozostają bez zmian.

## 2.27.0 (2026-12-26)

- Tekst narzędzia `get_hotel_info` podaje teraz cenę dodatkowego spaceru poza ogrodem (200 Kč za spacer i psa) oraz wideorozmowy przez WhatsApp (50 Kč za rozmowę; w Deluxe jedna na pobyt jest w cenie, w VIP wszystkie).
- Ten sam tekst informuje, że klient mający konto może podczas pobytu na `https://psihotelchyne.cz/ucet` poprosić o późniejszy wyjazd (najwyżej o 7 dni), wideorozmowę, dodatkowy spacer lub kąpiel; hotel potwierdza to e-mailem. Narzędzia nie mogą wysłać takiej prośby. Schematy narzędzi pozostają bez zmian.

## 2.25.0 (2026-12-25)

- Karnet na opiekę dzienną można teraz zamówić także na stronie internetowej hotelu, pod adresem `/permanentka`; informuje o tym opis narzędzia `get_hotel_info`. Same narzędzia nadal nie sprzedają karnetów.

## 2.24.0 (2026-12-25)

- `get_hotel_info` zwraca dodatkowo przy usłudze `daycare` pole `passes`: przedpłacone karnety dla jednego wskazanego psa, każdy z `entries` (liczba wejść), `priceCzk` i `validMonths`. Są sprzedawane telefonicznie lub na miejscu, nie przez te narzędzia; `get_price_quote` nadal podaje cenę pojedynczych dni.

## 2.22.0 (2026-12-25)

- Dla zapytań wysłanych od tego wydania obowiązuje cennik 6. Nowe klucze pokoi `deluxe` i `suite_premium`; `suite` nazywa się teraz Suite Classic. Przyjmuje je każde pole `variant`.
- `get_hotel_info` zwraca dodatkowo `lengthDiscounts` (zniżka za dłuższy pobyt), `bathCzkPerStay` w `dogSizes` oraz `bathFromDays`, `lengthDiscount` i `takesPromo` w `rooms`.
- `get_price_quote` zwraca dodatkowo `lengthDiscountPercent`, `lengthDiscountCzk` i `bathIncluded`. Zniżka jest już odjęta od `czk` i `czkMax`; płatna kąpiel nie jest ujęta w wycenie.
- `send_inquiry` i `prepare_inquiry_form` przyjmują dla każdego psa opcjonalną odpowiedź `bath`.
- `surchargeCzkPerDogPerDay` wynosi 50 dla psa wielkości `medium` (wcześniej 100), 100 dla psa wielkości `large` (wcześniej 150) i 150 dla psa wielkości `giant` (wcześniej 200).

## 2.21.0 (2026-12-25)

- `get_price_quote` zwraca w `deposit.percent` wartość 10, wcześniej 30. Zasady, kiedy zaliczka jest pobierana i kiedy należy ją wpłacić, pozostają bez zmian. Późne anulowanie lub nieprzyjazd kosztuje teraz zwykłą opłatę za anulowanie, a wpłacona zaliczka jest na nią zaliczana; całą zasadę podaje `deposit.rule`.
- `surchargeCzkPerDogPerDay` w `get_hotel_info` wynosi 150 dla psa wielkości `large` (wcześniej 200) i 200 dla psa wielkości `giant` (wcześniej 400). Zakresy cen w `get_price_quote` są z tym zgodne.
- Obie zmiany dotyczą zapytań wysłanych od 25 grudnia 2026. Schematy narzędzi pozostają bez zmian.

## 2.14.0 (2026-12-22)

- `dogCount` w `send_inquiry` i `prepare_inquiry_form` przyjmuje tylko wartości od 0 do 4 lub `more`, a `message` w `send_inquiry` najwyżej 2000 znaków. Schematy wejściowe podają teraz limity, które formularz hotelu miał zawsze, więc wartość spoza nich jest odrzucana jako `bad_value`.
- Opis `fullDays` odpowiada działaniu od wersji 2.13.1: w przypadku opieki dziennej i spotkania sprawdzany jest tylko pierwszy dzień zapytania, a dzień spotkania jest podany także wtedy, gdy nie pozwalają na niego jego zasady. Należy pytać zawsze o jeden dzień. Gdy zapytanie obejmuje więcej dni, tekst odpowiedzi podaje jedyny sprawdzony dzień.
- Opisy pól `deposit`, `depositCzk`, `depositCzkMax`, `dueDays` i `allInclusive` odpowiadają obecnej zasadzie zaliczki i dodatkowym spacerom. `notOffered` nie wspomina już o zapytaniu o kilka terminów, którego te narzędzia nie przyjmują. `bite` informuje, że powyżej 2 psów jest ignorowane.

## 2.13.2 (2026-12-19)

- `prepare_inquiry_form` pomija w linku `inquiry` także kod promocyjny, który wygląda jak numer telefonu lub adres e-mail (zawiera `@` lub co najmniej sześć cyfr), i wskazuje `promoCode` w `omitted`.
- Sprawdzenie imienia psa, rasy i kodu promocyjnego uwzględnia też znaki pełnej szerokości i cyfry dowolnego pisma, dzięki czemu `+４２０ １２３ ４５６ ７８９` i `jana＠example.com` również nie trafiają do linku. Schematy narzędzi pozostają bez zmian.

## 2.13.1 (2026-12-19)

- `prepare_inquiry_form` pomija w linku `inquiry` imię psa lub rasę, które wyglądają jak numer telefonu lub adres e-mail (zawierają `@` lub co najmniej sześć cyfr), i wskazuje ich ścieżkę w `omitted`, dzięki czemu taka wartość nigdy nie trafia do linku.
- Górny koniec zakresu `get_price_quote` uwzględnia też dopłatę za szczenię do 12 miesięcy, gdy odpowiedź o cieczce nie została podana albo ma wartość `no` lub `male`; tekst odpowiedzi wymienia niewykastrowanego psa lub szczenię.
- Dla usługi spotkania `fullDays` w `check_availability`, w części `availability` narzędzia `get_price_quote` oraz w punkcie REST dostępności wymienia też żądane dni odrzucane przez zasady spotkań: niedziele i dni wcześniejsze niż najwcześniejsza data spotkania. Schematy narzędzi pozostają bez zmian.

## 2.13.0 (2026-12-19)

- Nowe narzędzie tylko do odczytu `prepare_inquiry_form` zwraca link `inquiry` i ścieżki pól `omitted`. Osoba może dokończyć formularz bez przekazywania asystentowi swoich danych kontaktowych.
- Asystenci muszą poprosić o zgodę, zanim zażądają danych kontaktowych. Bez wyraźnej zgody przekazują osobie link do formularza. Wysyłanie przez `send_inquiry` nadal wymaga osobnej akceptacji podsumowania zapytania. Jego schemat pozostaje bez zmian.
- Linki do formularza mogą przenosić dane psów, godziny przekazania, dodatkowe pobyty i kod promocyjny. Formularz ignoruje dane kontaktowe w adresie URL. Istniejące linki nadal działają.
- `check_availability`, `get_price_quote` i `prepare_inquiry_form` odrzucają nieznane klucze, podając ich nazwę, bez zwracania ich wartości. Punkty REST dostępności i wyceny zwracają HTTP 400 z `unknown_parameter` i nazwą parametru.

## 2.12.0 (2026-12-18)

- `/mcp` obsługuje też rewizję protokołu MCP 2026-07-28 obok rewizji obsługiwanych wcześniej (2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05 i 2024-10-07). Klient, który prosi o 2026-07-28, nie jest już odrzucany kodem 400 i nie potrzebuje przejścia awaryjnego do starszego `initialize`; starszy klient otrzymuje takie same odpowiedzi jak wcześniej.
- W wersji protokołu 2026-07-28 serwer oferuje te same cztery narzędzia z tymi samymi schematami, tymi samymi informacjami o serwerze i tymi samymi instrukcjami. Wpisy narzędzi nie zawierają `execution`, a każdy wynik `tools/call` dodaje `resultType: "complete"`.
- Na `subscriptions/listen` odpowiada 404 i `-32601 Method not found`: narzędzia nie zmieniają się w czasie działania serwera, więc nie ma na co subskrybować.

## 2.11.0 (2026-12-16)

- `get_price_quote`: zaliczka podlega nowej zasadzie hotelu, podanej w `deposit.rule`. `deposit.dueDays` to liczba dni, które naprawdę pozostałyby na zapłatę, więc może być mniejsza przy bliskim przyjeździe. Opisy `deposit` i `depositCzk` w `tools/list` nadal opisują poprzednią zasadę; należy kierować się `deposit.rule`.
- `get_price_quote`: gdy odpowiedź `heat` ma wartość `no`, tekst może dodać, że cieczka zakończona krótko przed pobytem nie jest wliczana do ceny.
- `get_hotel_info`: tekst wymienia dopłatę za szczenię i dni po cieczce, które są nadal naliczane.
- Narzędzia nie mają pola na szczenię ani na zakończoną cieczkę. Takie informacje należy umieścić w `message` narzędzia `send_inquiry`.

## 2.9.0 (2026-12-15)

- Odrzucone wywołanie narzędzia zwraca tylko tekst i `isError: true`, bez `structuredContent`. Klienci, którzy sprawdzają `structuredContent` względem schematu wyjściowego, nie zgłaszają już błędu `-32602` zamiast powodu.
- Odrzucone `send_inquiry` wymienia w swoim tekście każdy pełny dzień i każdą zajętą godzinę.

## 2.8.0 (2026-12-12)

- `check_availability`: opis wyjaśnia, że dzień nieobecny w `fullDays` ma miejsce, ale inne reguły nadal mogą go wykluczyć.
- `send_inquiry`: opisy pól mówią, jakich odpowiedzi o psie wymaga każda usługa i że pominięcie `newsletterOptOut` zachowuje wcześniejszy wybór osoby.
- `get_price_quote`: dokładniejsze opisy `depositCzk` i `depositCzkMax`.

## 2.7.10 (2026-12-12)

- Każde narzędzie ma swój tytuł w `annotations.title`.
- `send_inquiry` ma `destructiveHint: true`, ponieważ powtórzone zapytanie jest łączone z istniejącym, a `newsletterOptOut` może zmienić wcześniejszy wybór.

## 2.7.9 (2026-12-12)

- `send_inquiry`: opisy pól osoby i psa, z limitami wagi dla wielkości psów.

## 2.7.7 (2026-12-11)

- `get_price_quote` zwraca zaliczkę: `deposit` z jej zasadą oraz `depositCzk` i `depositCzkMax` dla każdego pokoju.

## 2.7.5 (2026-12-11)

- `get_price_quote`: nowe `heatSuppliesCzkMax` dla majtek i podkładek, `why` z powodem wyrażonym słowami dla każdego elementu `notOffered` oraz `ask` z pytaniem do zadania osobie dla każdego elementu `missing`.
- Teksty wyjaśniają, że heat (cieczka) oznacza u suki okres rui.

## 2.7.1 (2026-12-11)

- `check_availability` zwraca `notOffered`, czyli pokoje lub usługę, których hotel nie sprzedaje na podane daty i psy, oraz przyjmuje odpowiedź, czy pies jest agresywny wobec innych psów.
- `get_price_quote`: `czkMax` liczy brak odpowiedzi o wielkości lub cieczce według najdroższej wartości; nowe `sizeCzkMax`.
- `get_hotel_info` zwraca dopłaty za wielkość oraz ceny majtek i podkładek dla suki w cieczce.

## 2.6.10 (2026-12-11)

- Pierwsza publiczna wersja: `get_hotel_info`, `check_availability`, `get_price_quote` i `send_inquiry` przez Streamable HTTP, bez uwierzytelniania. Pakiety JSON-RPC są odrzucane ze statusem 400.
