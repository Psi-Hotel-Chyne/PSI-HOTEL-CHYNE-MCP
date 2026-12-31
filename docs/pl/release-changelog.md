# Dziennik zmian

[English](../en/release-changelog.md) · [Česky](../cs/release-changelog.md) · [Slovenčina](../sk/release-changelog.md) · **Polski** · [Deutsch](../de/release-changelog.md) · [Українська](../uk/release-changelog.md)

[Strona główna](README.md) · [Połączenie i przykłady](connection.md) · [Poradnik dla agentów AI](agent-guide.md) · [Narzędzia](tools.md) · [Zmiany serwera produkcyjnego](server-changelog.md) · **Historia wydań** · [Bezpieczeństwo](security.md)



Od wersji 2.13.2 wydania na GitHubie, dokumentacja i serwer przykładowy używają wersji opublikowanej w [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest). Wcześniejsze wydania miały niezależną numerację. Zmiany w hostowanych narzędziach opisuje [dziennik zmian działającego serwera](server-changelog.md).

## 2.47.0 (2026-12-31)

- Opis narzędzi wyjaśnia język linku do formularza i to, co może obejmować `czkMax`. Serwer przykładowy działa tak samo.

## 2.45.7 (2026-12-31)

- Serwer przykładowy używa wersji 1.32.3 biblioteki MCP SDK i działa tak samo.
- Opis narzędzi nie podaje już, że kastracja jest poza schematem wejściowym; pole `neutered` istnieje od wersji 2.43.0. Wpis 2.42.0 na liście zmian serwera podaje, że z narzędzi `check_availability` i `get_price_quote` odpowiedzi o cieczce przyjmuje tylko drugie.

## 2.45.0 (2026-12-29)

- Opis narzędzi podaje dwa nowe pola dopłat w `get_hotel_info`. Serwer przykładowy działa tak samo.

## 2.43.0 (2026-12-29)

- Serwer przykładowy przyjmuje opcjonalną odpowiedź `neutered` dla każdego psa, tak jak działający serwer.

## 2.42.0 (2026-12-28)

- Serwer przykładowy pozostaje bez zmian; changelog serwera opisuje podsumowanie z ceną, które otwiera link do formularza z `via=ai`.

## 2.37.3 (2026-12-27)

- Serwer przykładowy pozostaje bez zmian; changelog serwera opisuje, że działający serwer przyjmuje `newsletterOptOut` wysłane jako tekst `"true"` lub `"false"` oraz listę psów wysłaną jako tekst JSON.

## 2.36.0 (2026-12-27)

- Serwer przykładowy pozostaje bez zmian; strona główna dokumentacji podaje jako autora Psí hotel Chýně.

## 2.35.0 (2026-12-27)

- Serwer przykładowy pozostaje bez zmian; changelog serwera opisuje, że działający serwer przyjmuje liczbę całkowitą wysłaną jako tekst.

## 2.34.1 (2026-12-27)

- Serwer przykładowy pozostaje bez zmian; dokumentacja opisuje zaliczkę, o której decyduje uzgodniona godzina przyjazdu.

## 2.29.0 (2026-12-26)

- Serwer przykładowy pozostaje bez zmian; dokumentacja opisuje rabat lojalnościowy podawany przez `get_hotel_info`.

## 2.28.0 (2026-12-26)

- Serwer przykładowy pozostaje bez zmian; dokumentacja informuje, że zamówienia w trakcie pobytu można wysłać także w formularzu zapytania bez konta.

## 2.27.0 (2026-12-26)

- Serwer przykładowy pozostaje bez zmian; dokumentacja opisuje nowe zdania narzędzia `get_hotel_info` o usługach dodatkowych i zamówieniach podczas pobytu.

## 2.25.0 (2026-12-25)

- Serwer przykładowy pozostaje bez zmian; dokumentacja informuje, że karnet na opiekę dzienną można zamówić także na stronie internetowej hotelu.

## 2.24.0 (2026-12-25)

- Serwer przykładowy pozostaje bez zmian; dokumentacja opisuje karnety na opiekę dzienną w `get_hotel_info`.

## 2.22.0 (2026-12-25)

- Serwer przykładowy przyjmuje pokoje `deluxe` i `suite_premium` oraz opcjonalną odpowiedź `bath` dla każdego psa, tak jak działający serwer.

## 2.14.0 (2026-12-22)

- Serwer przykładowy odrzuca `dogCount` inne niż od 0 do 4 lub `more`, zanim cokolwiek wyśle, tak jak działający serwer.

## 2.13.2 (2026-12-20)

- GitHub używa teraz wersji z MCP Registry. Skok z 1.3.1 do 2.13.2 zmienia wyłącznie numerację wydań. Wszystkie pięć schematów narzędzi i symulacja zapytania pozostają bez zmian.
- Serwer przykładowy i jego klient odczytują swoją wersję z manifestu pakietu. Kontrola wydania porównuje tag i wersję pakietu z wpisem w rejestrze przed publikacją.
- Odznaka rejestru w obu plikach README prowadzi do publicznego wpisu. To wydanie nie zmienia hostowanego serwera ani wpisu w rejestrze.

W tej wersji nie naprawiono żadnej znanej luki.

## 1.3.1 (2026-12-19)

- [docs/agent-guide.md](agent-guide.md) i jego czeska kopia mówią, że górny koniec wyceny może obejmować dopłatę za szczenię do 12 miesięcy oraz za niewykastrowanego psa.

W tej wersji nie naprawiono żadnej znanej luki.

## 1.3.0 (2026-12-19)

- Dodano narzędzie tylko do odczytu `prepare_inquiry_form` do [docs/tools.md](tools.md), do tabel narzędzi w obu plikach README i do serwera przykładowego, który przekazuje je do hotelu. Zwraca ono link do formularza zapytania, który nie zawiera danych kontaktowych osoby.
- Serwer przykładowy odrzuca nieznany parametr, podając jego nazwę, także wewnątrz `dogs`, i odrzuca adres e-mail lub numer telefonu w dowolnym tekście linku do formularza, zanim cokolwiek zostanie przekazane dalej. Jego instrukcje wymagają zgody, zanim zostaną zażądane dane kontaktowe.
- [AGENTS.md](../../AGENTS.md) opisuje, jak agent korzysta z narzędzi hotelu.
- Oba pliki README mówią, jakie dane przyjmują narzędzia tylko do odczytu i że tylko `send_inquiry` przyjmuje dane kontaktowe.

W tej wersji nie naprawiono żadnej znanej luki.

## 1.2.2 (2026-12-18)

- Repozytorium nosi teraz nazwę `PSI-HOTEL-CHYNE-MCP`; każdy link wskazuje nową nazwę. GitHub przekierowuje stary adres.

## 1.2.1 (2026-12-16)

- Serwer przykładowy odrzuca teraz nieprawidłowe daty, typy i nierozpoznane wartości przed przekazaniem żądań odczytu. Dzięki temu przypadkowe dane kontaktowe w tych polach pozostają lokalnie.
- Poprawiono opisy zaliczki i dodatkowego spaceru oraz wyjaśniono, jak agenci mają postępować z nieudanymi zapytaniami.

## 1.2.0 (2026-12-16)

- Dodano stronę startową w języku angielskim i czeskim do folderu `docs`.
- Opublikowano dokumentację także w [wiki GitHuba](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki), wygenerowaną z plików tego repozytorium, i podlinkowano ją z obu plików README.
- Poprawiono przykładową ofertę w obu przewodnikach dla agentów AI: GitHub ukrywał symbole zastępcze zapisane w nawiasach kątowych.
- Poprawiono opis `get_price_quote` w obu plikach README: podaje on również cenę dla usługi bez pokoi.

W tej wersji nie naprawiono żadnej znanej luki.

## 1.1.1 (2026-12-16)

- README: przykładowa odpowiedź z ceną pokazuje cennik obowiązujący od 16 grudnia 2026 r.

W tej wersji nie naprawiono żadnej znanej luki.

## 1.1.0 (2026-12-16)

- Dodano przewodnik dla agentów AI w języku angielskim i czeskim, obejmujący wybór pokoju, ceny, dostępność i zapytania.
- Podlinkowano przewodniki z obu plików README i wykluczono czeski przewodnik z indeksu Context7.

W tej wersji nie naprawiono żadnej znanej luki.

## 1.0.5 (2026-12-16)

- Zmiany są proponowane przez zgłoszenia, ponieważ pull requesty są wyłączone w tym repozytorium. Zob. [CONTRIBUTING.md](../CONTRIBUTING.md).
- Usunięto konfigurację Dependabota.

W tej wersji nie naprawiono żadnej znanej luki.

## 1.0.4 (2026-12-16)

- Serwer przykładowy: wywołanie narzędzia tylko do odczytu z parametrem, którego narzędzie nie zna, jest odrzucane, zanim cokolwiek zostanie wysłane do hotelu. Dotąd dodatkowy parametr był przekazywany dalej, więc dane osobowe dodane omyłkowo przez asystenta mogły opuścić komputer.
- README: przykłady HTTP potwierdzają inicjalizację i wysyłają nagłówek `MCP-Protocol-Version`. Dodano linki do polityki prywatności, dokumentu OpenAPI i MCP Registry, cenę dodatkowego spaceru oraz miejsce na wpisanie szczepień.
- Podsumowanie licencji w README i NOTICE: kod źródłowy trafia do odbiorców i użytkowników sieci, zgodnie z treścią licencji. Sama licencja pozostaje ta sama.
- NOTICE: dodatkowe pozwolenie dla dokumentacji wymienia osadzenia (embeddings) i RAG.
- Testy działają w GitHub Actions, Dependabot obserwuje zależności, a każda wersja od tej począwszy otrzymuje wydanie na GitHubie.

## 1.0.3 (2026-12-16)

- [Parametry i odpowiedzi narzędzi](../en/tools.md): dodano zagnieżdżone pola wyjściowe `get_hotel_info`, `check_availability` i `get_price_quote`.

W tej wersji nie naprawiono żadnej znanej luki.

## 1.0.2 (2026-12-15)

- Dodano [dziennik zmian działającego serwera](server-changelog.md) od jego pierwszej publicznej wersji 2.6.10.

W tej wersji nie naprawiono żadnej znanej luki.

## 1.0.1 (2026-12-15)

- Zmieniono licencję z PolyForm Strict 1.0.0 na AGPL-3.0-only, aby usługi dokumentacyjne ją rozpoznawały. Serwer przykładowy działa jak wcześniej.

W tej wersji nie naprawiono żadnej znanej luki.

## 1.0.0 (2026-12-15)

- Nowy serwer przykładowy: odczytuje bieżące dane o pokojach, cenach i dostępności, a jedynie symuluje zapytanie.
- README: przykładowe odpowiedzi i instrukcje dla serwera przykładowego.
- Zmieniono licencję z Apache-2.0 na PolyForm Strict License 1.0.0, z zastrzeżeniem dotyczącym nazwy hotelu i korzystania z działającego serwera.
- Dodano przewodnik współtworzenia i politykę bezpieczeństwa.

W tej wersji nie naprawiono żadnej znanej luki.
