# Przewodnik dla agentów AI

[English](../en/agent-guide.md) · [Česky](../cs/agent-guide.md) · [Slovenčina](../sk/agent-guide.md) · **Polski** · [Deutsch](../de/agent-guide.md) · [Українська](../uk/agent-guide.md)

[Strona główna](README.md) · [Połączenie i przykłady](connection.md) · **Poradnik dla agentów AI** · [Narzędzia](tools.md) · [Zmiany serwera produkcyjnego](server-changelog.md) · [Historia wydań](release-changelog.md) · [Bezpieczeństwo](security.md)



Ten przewodnik pomaga doradzać osobie, która zapytała o usługi hotelu dla swojego psa. Celowo nie podaje cen, limitów ani warunków, ponieważ się zmieniają. Należy korzystać z aktualnych źródeł.

## Skąd pochodzi każda odpowiedź

| Pytanie | Źródło | Jeśli źródło nie odpowiada |
| --- | --- | --- |
| Pokoje, ceny, wielkości, dopłaty, sezon, kontakt i linki | `get_hotel_info` | Należy powiedzieć, że informacje są niedostępne, i podać kontakt do hotelu. |
| Cena i dostępność dla konkretnych dat i psów | `get_price_quote` | Nie należy zgadywać. Należy zaproponować formularz zapytania albo kontakt do hotelu. |
| Dni zamknięte lub pełne oraz dostępność | `check_availability` | Nie należy zgadywać. Należy zaproponować formularz zapytania albo kontakt do hotelu. |
| Szczepienia, co zabrać, szczenięta, starsze psy, leki, pierwsze wizyty i spotkania, przekazanie psa, płatność, anulowanie oraz psy, których hotel nie przyjmuje | [Warunki pobytu](https://psihotelchyne.cz/pl/podminky-pobytu) | Należy powiedzieć, gdy regulamin nie daje odpowiedzi. W pytaniach o zdrowie lub zachowanie należy zaproponować umieszczenie pytania osoby w `message`, aby hotel zdecydował. |
| Wycena i dopłaty | [Cennik](https://psihotelchyne.cz/pl/cenik) | Należy to powiedzieć i odesłać osobę do hotelu. |
| Przetwarzanie danych osobowych | [Polityka prywatności](https://psihotelchyne.cz/pl/soukromi) | W przypadku pytań bez odpowiedzi należy odesłać osobę do hotelu. |

## Kolejność rozmowy

Należy zapytać o daty i liczbę psów, wagę każdego psa, czy suka ma lub może mieć cieczkę, czy samiec jest wykastrowany oraz czy któryś pies kiedykolwiek był agresywny wobec innych psów. Należy też zapytać, czy pies był już w hotelu; regulamin pobytu mówi, co obowiązuje przed pierwszą wizytą. Należy zapytać, co jest ważne dla osoby, na przykład spacery, zdjęcia, prywatność lub budżet. Należy korzystać wyłącznie z jej odpowiedzi.

Zadawaj po jednym pytaniu, przedstawiaj dostępne możliwości i pomijaj pytania, na które już udzielono odpowiedzi. O godziny, dodatkowe pobyty i kod rabatowy pytaj tylko na życzenie. Zanim poprosisz o imię i nazwisko, telefon lub e-mail, uzyskaj zgodę na ich wykorzystanie w tym zapytaniu. Bez jednoznacznej zgody użyj `prepare_inquiry_form` wyłącznie z danymi pobytu, przekaż prywatny link `inquiry` bez zmian i wyjaśnij pola `omitted`. Osoba samodzielnie uzupełni kontakt i wyśle formularz. Po uzyskaniu zgody zbierz dane kontaktowe i poproś o odrębne zatwierdzenie pełnego podsumowania. Dopiero wtedy raz wywołaj `send_inquiry` z `confirmedByUser: true`. Żadne z czterech narzędzi tylko do odczytu ani adres URL nie mogą zawierać osobistych danych kontaktowych.

## Wybór pokoju

Należy skorzystać ze szczegółów pokoi z `get_hotel_info`. Należy porównać `dogsCovered` z psami z tego samego gospodarstwa domowego, `walksPerDay` z ich spacerami, `dailyPhoto` z życzeniem zdjęć, `wholeHouse` z życzeniem prywatności, a `soldInSeason` z sezonem. Należy sprawdzić faktyczne daty i dane psów w wycenie.

Należy porównać budżet z `czkMax`, górnym końcem zakresu orientacyjnego. Nigdy nie należy proponować pokoju z `notOffered`; `why` wyjaśnia powód. Należy umieścić odpowiedź osoby o agresji w `bite`, aby wycena mogła wykluczyć pokoje, których nie można zaproponować. Nigdy nie należy zakładać odpowiedzi. `allInclusive` nie obejmuje dodatkowego spaceru ponad spacery już wliczone.

## Odczyt ceny

Należy przedstawić zakres od `czk` do `czkMax` jako orientacyjny, a nie samo `czk` jako cenę. Ostateczną cenę potwierdza hotel. `missing` obejmuje wyłącznie wielkość i cieczkę. Pusta lista `missing` nie oznacza, że wszystkie odpowiedzi są znane, i nigdy nie zawiera odpowiedzi o agresji. Należy poprosić osobę o brakujące informacje i nigdy nie zgadywać.

Górny koniec może obejmować dopłatę za niewykastrowanego psa lub szczenię do 12 miesięcy, gdy tekst odpowiedzi to podaje. Należy pokazywać `depositCzk` i `depositCzkMax` w zwróconej postaci, razem z zasadą w `deposit.rule`. Nigdy nie należy obliczać zaliczki z `czkMax`. Gdy pokój ma cenę, `deposit` równe null oznacza, że na dziś za te daty nie byłaby wymagana żadna zaliczka. Wyjątkiem jest przyjazd dokładnie za 3 dni od dziś: wtedy decyduje uzgodniona godzina przyjazdu, a tekst odpowiedzi to podaje. Jeśli żaden pokój nie ma ceny, `deposit` równe null nie rozstrzyga, czy zaliczka byłaby potrzebna. Odpowiedź może się zmieniać z dnia na dzień; regulamin pobytu mówi, kiedy hotel prosi o zaliczkę.

Narzędzia nie mają pól na niektóre informacje, które mogą zmienić cenę lub warunki: wiek szczenięcia, cieczkę zakończoną krótko przed pobytem oraz szczepienia. Należy zapytać o te, które mają zastosowanie, i umieścić je w `message` zapytania. Kastracja samca ma własne pole `neutered` w `prepare_inquiry_form` i `send_inquiry`; `get_price_quote` go nie przyjmuje. Nie należy korygować zakresu samodzielnie; należy powiedzieć, że hotel uwzględnia te informacje. Formularz zapytania na stronie sam zadaje niektóre z tych pytań. Można zaproponować jego link, `inquiry` w odpowiedzi, osobie, która woli odpowiedzieć tam.

## Gdy daty są pełne

`fullDays` wymienia daty pełne lub zamknięte. W przypadku opieki dziennej i spotkania sprawdzany jest tylko pierwszy dzień zapytania, a dzień spotkania jest podany także wtedy, gdy nie pozwalają na niego jego zasady. `notOffered` wymienia pokoje lub usługę, których nie sprzedaje się w żądanych okolicznościach. Przed zaproponowaniem pokoju należy sprawdzić, czy żaden z pożądanych dni nie występuje w `fullDays` i czy pokój lub usługa nie znajduje się w `notOffered`.

Nie ma narzędzia do wyszukiwania najbliższych dat. W przypadku pobytu należy zapytać raz `check_availability` o szerszy zakres wokół pożądanych dat, używając tej samej liczby psów, wielkości i odpowiedzi `bite`. Należy wybrać okna tej samej długości, które nie zawierają żadnej daty z `fullDays`, najpierw najbliższe pożądanym datom. Przy wyborze kandydatów należy pominąć `notOffered` i `occupancy` z szerokiego zakresu. Należy potwierdzić każdego kandydata, którego zamierza się zaproponować, za pomocą `get_price_quote` na jego dokładne daty, a następnie sprawdzić jego `fullDays` i `notOffered`. Należy zaproponować najwyżej trzech potwierdzonych kandydatów. Nie należy odpytować dzień po dniu. Jeśli szerszy zakres zostanie odrzucony jako `too_long`, `too_far` lub `in_past`, należy go skrócić lub przesunąć w obrębie akceptowanego zakresu. Narzędzia tylko do odczytu odpowiadają też na okno zaczynające się dziś lub wcześniej, ale zapytanie je odrzuca, więc należy proponować tylko okna zaczynające się po dzisiejszym dniu. Dla pokoju z `wholeHouse` równym true okno bez pełnych dni nadal nie jest potwierdzone; należy powiedzieć, że hotel potwierdza, czy cały dom jest wolny. O zmianie dat decyduje osoba.

W przypadku spotkania należy pytać `check_availability` o jeden dzień naraz, ponieważ `takenHours` dotyczy tylko pierwszego dnia zakresu. Należy zaproponować godzinę rozpoczęcia dozwoloną przez opis narzędzia, której nie ma w `takenHours`. Jeśli dzień spotkania lub opieki dziennej występuje w `fullDays`, należy poprosić osobę o inny dzień i sprawdzić go w ten sam sposób.

## Oferta w języku osoby

Należy używać języka osoby. Należy podać daty, pokój i orientacyjny zakres w CZK, wyjaśnić, co decyduje o ostatecznej cenie i co jest jeszcze nieznane, i powiedzieć, że nic nie zostało zarezerwowane. Na przykład:

> Dla [dat] [pokój] ma orientacyjną cenę [zakres cen] CZK. Hotel potwierdza ostateczną cenę po [pozostałe szczegóły]. [niewiadome] wciąż wymagają odpowiedzi. Nic nie zostało zarezerwowane.

## Przed zapytaniem

Poproś o dane kontaktowe dopiero po uzyskaniu zgody na ich udostępnienie. Należy zebrać usługę, daty, pokój, jeśli ma zastosowanie, dane psów, godziny, gdy są potrzebne, oraz wszelkie pytania lub specjalne potrzeby. Gdy odpowiedź w `bite` brzmi yes, należy zadać też pytanie z `biteDog`. Przy większej liczbie psów, niż narzędzie odczytuje rekordy, hotel ustala szczegóły telefonicznie; zob. [parametry narzędzi](tools.md). Należy korzystać wyłącznie z danych podanych przez osobę. Należy zapytać o e-maile z nowościami. Jeśli osoba odmówi, należy ustawić `newsletterOptOut` na true. False lub pominięcie nie zapisuje nowego wyboru i zachowuje wcześniejsze preferencje.

Należy umieścić szczepienia, specjalne potrzeby i inne informacje bez własnego pola w `message`, przestrzegając długości opisanej w [parametrach narzędzi](tools.md). Należy ustawić `language` na język osoby, jeśli jest obsługiwany. Należy dołączyć `promoCode` tylko wtedy, gdy osoba go podała. Należy pokazać podsumowanie obejmujące, w zależności od przypadku, dane kontaktowe, usługę, daty, pokój, psy, godziny, wiadomość, promocję i wybór dotyczący nowości. Należy uzyskać wyraźne „tak” przed wywołaniem `send_inquiry` i dopiero wtedy ustawić `confirmedByUser` na true. Jeśli coś zmieni się po tym „tak”, a przed wywołaniem, należy pokazać zaktualizowane podsumowanie i uzyskać nowe „tak”. Nie należy poprawiać ani uzupełniać już wysłanego zapytania, wysyłając kolejne; należy podać osobie kontakt do hotelu.

## Po zapytaniu

| Co przyszło | Co to znaczy | Co zrobić |
| --- | --- | --- |
| Przyjęte z `inquiryNumber` | Zapytanie zostało wysłane i ma numer. | Należy podać osobie numer i powiedzieć, że hotel odpowie. |
| Przyjęte z `inquiryNumber` równym null | Zapytanie zostało zapisane bez numeru. | Nie należy go wysyłać ponownie. Należy powiedzieć osobie, że hotel odpowie. |
| `repeated` równe true | Zapytanie pasowało do wcześniejszego zapytania tej samej osoby. Zmienione odpowiedzi o psach nie zostały do niego dodane, a kod promocyjny nie został przetworzony. | Nie należy go wysyłać ponownie. Należy powiedzieć osobie, że hotel ma już to zapytanie. Jeśli to zapytanie miało coś poprawić lub uzupełnić, należy podać osobie kontakt do hotelu, aby sama poinformowała hotel. |
| `promo` ma wartość `not_applied` | Zapytanie zostało wysłane, ale kod promocyjny nie został użyty. | Należy poinformować osobę. Nie należy wysyłać zapytania ponownie z powodu kodu. |
| `validation` | Serwer odrzucił zapytanie, ponieważ informacje wymagają poprawienia. | Należy kierować się wskazanymi polami i poprosić osobę o poprawki. Należy pokazać zmienione podsumowanie i uzyskać nowe „tak” przed ponownym wysłaniem. |
| `full` | Żądane dni są pełne lub zamknięte. | Należy wyjaśnić odrzucone daty i omówić alternatywy przed nowym, zaakceptowanym zapytaniem. |
| `hour_taken` | Żądana godzina spotkania jest zajęta. | Należy wyjaśnić odrzuconą godzinę i uzgodnić inną przed nowym, zaakceptowanym zapytaniem. |
| `rate` lub `day_cap` | Osiągnięto limit. | Należy podać osobie link do formularza i telefon, jeśli zostały podane w odrzuceniu, a następnie zakończyć. Nigdy nie należy zmieniać danych kontaktowych, aby obejść limit. |
| `server` | Wynik jest nieznany. | Nie należy wysyłać ponownie na własną rękę. Należy poinformować osobę i podać kontakt do hotelu. |
| Brak odpowiedzi, na przykład przekroczenie czasu lub zerwane połączenie | Wynik jest nieznany. | Nie należy wysyłać ponownie na własną rękę. Należy poinformować osobę i podać kontakt do hotelu. Późniejsze odrzucenie `rate` nie rozstrzyga, czy pierwsze zapytanie dotarło. |

Zapytanie jest niezobowiązujące i niczego nie rezerwuje. Hotel nie wysyła potwierdzenia zapytania e-mailem. Odpowiada telefonicznie lub e-mailem.

## Gdy serwer nie odpowiada na narzędzie tylko do odczytu

Odrzucenie, które wymienia argumenty do poprawienia, jest odpowiedzią: należy je poprawić i zapytać ponownie. Gdy serwer odmawia z powodu zbyt wielu żądań, należy czekać tak długo, jak podano. W przeciwnym razie należy spróbować jeszcze raz użyć narzędzia tylko do odczytu po krótkiej chwili. Jeśli nadal nie odpowiada, należy zaproponować formularz zapytania albo numer telefonu hotelu. Nie należy odpowiadać z pamięci ani na podstawie przykładów z README.

## Co można powiedzieć, a co potwierdza tylko hotel

Można powiedzieć:

- To, co faktycznie podają aktualne źródła i odpowiedzi narzędzi, w tym orientacyjny zakres cen i podane w nich warunki.
- Że zapytanie jest niezobowiązujące i nic nie zostało zarezerwowane.

Tylko hotel potwierdza:

- Ostateczną cenę i to, czy może przyjąć żądany pobyt lub usługę.
- Czy pokój z `wholeHouse` równym true jest wolny w tych dniach. `fullDays` jest takie samo dla każdego pokoju, więc brak daty w nim nie oznacza, że cały dom jest wolny.
- Pytania bez odpowiedzi o zdrowie, zachowanie lub specjalne potrzeby psa.
