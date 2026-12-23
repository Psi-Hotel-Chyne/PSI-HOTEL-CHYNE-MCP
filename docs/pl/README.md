# Serwer MCP Psiego hotelu Chýně

[English](../en/README.md) · [Česky](../cs/README.md) · [Slovenčina](../sk/README.md) · **Polski** · [Deutsch](../de/README.md) · [Українська](../uk/README.md)

**Strona główna** · [Połączenie i przykłady](connection.md) · [Poradnik dla agentów AI](agent-guide.md) · [Narzędzia](tools.md) · [Zmiany serwera produkcyjnego](server-changelog.md) · [Historia wydań](release-changelog.md) · [Bezpieczeństwo](security.md)



[![MCP Observatory risk grade](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/risk-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![Better Stack Badge](https://incidents.betterstack.com/status-badges/v1/monitor/37bc9.svg)](https://incidents.betterstack.com/?utm_source=status_badge)
[![MCP Observatory: known vulnerabilities](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/vulns-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fcz.psihotelchyne%252Fdog-hotel%2Fversions%2Flatest&query=%24.server.version&label=MCP+Registry&color=2ea44f&prefix=v)](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest)
[![Toolpulse seal](https://toolpulse.avanciq.com/seal/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/api/seal/cz-psihotelchyne-dog-hotel-7b9efa)

[![MCP latest supported revision](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/mcp-latest.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![MCP revisions](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/mcp-revisions.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![MCP compatibility range](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/mcp-compatibility.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![Backward compatibility](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/backward-compatibility.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![MCP compatibility live smoke tests (6 revisions)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/mcp-compatibility.yml/badge.svg?branch=main)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/mcp-compatibility.yml)

[![MCP: Streamable HTTP](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/transport.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)
[![JSON-RPC: 2.0](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/json-rpc.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)
[![Authentication: not required](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/authentication.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)

[![Tools: 5](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/tools.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/tools.md)
[![API: public](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/api.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)
[![Licence: AGPL-3.0-only](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/licence.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/LICENSE)

[![Example Node.js: 20 / 22 / 24](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/node.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/test.yml)
[![Example MCP SDK: 1.32.2](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/sdk.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/example-server/package.json)
[![Hosting: self-hosted](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/hosting.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)

[![Languages: 6](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/languages.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/README.md)
[![Human consent: required](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/consent.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/agent-guide.md)
[![HTTPS: enabled](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/https.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)




Psí hotel Chýně to psi hotel w Chýně pod Pragą w Czechach. Jego publiczny serwer Model Context Protocol (MCP) udostępnia informacje o hotelu, sprawdza dostępność, szacuje ceny i wysyła niezobowiązujące zapytania. Może również przygotować link do formularza zapytania.

## Adres i transport

- Strona internetowa: [psihotelchyne.cz](https://psihotelchyne.cz)
- Punkt końcowy MCP: `https://psihotelchyne.cz/mcp`
- Transport: MCP Streamable HTTP, z użyciem JSON-RPC 2.0 przez HTTP POST
- Dostęp: nie jest wymagane uwierzytelnianie ani klucz API.
- Nagłówki żądania: `Content-Type: application/json` i `Accept: application/json, text/event-stream`
- Typ zawartości odpowiedzi: `application/json`

## Narzędzia

| Narzędzie | Tytuł | Tylko odczyt | Opis |
| --- | --- | --- | --- |
| `get_hotel_info` | Informacje o hotelu | Tak | Zwraca usługi hotelu, jego pokoje z cenami za 24 godziny w CZK, klasy wielkości psów, regułę sezonu i dopłaty, dane kontaktowe oraz linki do formularza zapytania, cennika i regulaminu. |
| `check_availability` | Sprawdzanie dostępności | Tak | Informuje, które dni zakresu dat są pełne lub zamknięte dla danej usługi. |
| `get_price_quote` | Pobieranie orientacyjnej wyceny | Tak | Podaje orientacyjną cenę (zakres od czk do czkMax) za każdy oferowany pokój lub dla usługi bez pokoi, na podane daty, dla liczby psów oraz, gdy są znane, wielkości, odpowiedzi o cieczce i odpowiedzi o agresji wobec psów każdego psa, wraz z dostępnością tych samych dat. |
| `prepare_inquiry_form` | Przygotowanie formularza zapytania | Tak | Tworzy link do formularza hotelu wyłącznie z danych pobytu. |
| `send_inquiry` | Wysyłanie niezobowiązującego zapytania | Nie | Wysyła niezobowiązujące zapytanie do hotelu w imieniu osoby, którą reprezentujesz. |

Aktualne ceny należy sprawdzać w `get_hotel_info`.

**Nie należy wywoływać `send_inquiry` w celach testowych. Wysyła prawdziwe zapytanie do hotelu.**

Zapytanie zawiera dane osobowe, a sposób ich przetwarzania przez hotel opisuje [polityka prywatności](https://psihotelchyne.cz/pl/soukromi).

Prywatność: narzędzia `check_availability`, `get_price_quote` i `prepare_inquiry_form` przyjmują wyłącznie parametry pobytu (usługę, pokój, daty, liczbę psów i odpowiedzi o każdym psie; `prepare_inquiry_form` także imię i rasę psa, godziny przekazania i kod promocyjny); serwer odrzuca każdy inny parametr. Link do formularza zapytania zwracany przez te narzędzia zawiera tylko te informacje i pozostawia pola kontaktowe formularza puste. Tylko narzędzie `send_inquiry` przyjmuje imię i nazwisko, numer telefonu i adres e-mail. Instrukcje serwera wymagają od asystenta uzyskania zgody użytkownika przed ich zażądaniem. Jeśli użytkownik nie wyrazi zgody, asystent nie prosi o dane kontaktowe, lecz przekazuje link do formularza, w którym użytkownik wpisuje je osobiście.

## Zasady dla agentów AI

- Należy korzystać z serwera tylko wtedy, gdy osoba prosi o sprawdzenie usług hotelu dla jej psa lub o zapytanie hotelu o jedną z tych usług.
- Należy pokazać osobie podsumowanie zapytania i uzyskać wyraźne „tak” przed wywołaniem `send_inquiry`. Należy ustawić `confirmedByUser` na `true` dopiero po tej akceptacji.
- Zadawaj po jednym pytaniu, przedstawiaj dostępne możliwości i pomijaj pytania, na które już udzielono odpowiedzi. O godziny, dodatkowe pobyty i kod rabatowy pytaj tylko na życzenie. Zanim poprosisz o imię i nazwisko, telefon lub e-mail, uzyskaj zgodę na ich wykorzystanie w tym zapytaniu. Bez jednoznacznej zgody użyj `prepare_inquiry_form` wyłącznie z danymi pobytu, przekaż prywatny link `inquiry` bez zmian i wyjaśnij pola `omitted`. Osoba samodzielnie uzupełni kontakt i wyśle formularz. Po uzyskaniu zgody zbierz dane kontaktowe i poproś o odrębne zatwierdzenie pełnego podsumowania. Dopiero wtedy raz wywołaj `send_inquiry` z `confirmedByUser: true`. Żadne z czterech narzędzi tylko do odczytu ani adres URL nie mogą zawierać osobistych danych kontaktowych.
- Należy korzystać wyłącznie z informacji o psie podanych przez osobę, w tym o usposobieniu, gryzieniu, cieczce i szczepieniach. `send_inquiry` nie ma pola na szczepienia; należy je umieścić w `message`. Pole należy wypełniać tylko tym, co powiedziała osoba.
- Należy zapytać, czy osoba chce otrzymywać e-maile z nowościami hotelu. Należy ustawić `newsletterOptOut` na `true`, jeśli odmówi.
- Zapytanie należy wysłać raz. Po odrzuceniu z powodu walidacji należy pokazać poprawione podsumowanie i uzyskać nową akceptację. Przy limicie żądań należy zakończyć. Jeśli wynik jest niejasny, należy podać osobie kontakt do hotelu i nie wysyłać ponownie automatycznie.
- Zakresy cen należy przedstawiać jako szacunki. Ostateczną cenę potwierdza hotel.
- Sprawdzenia dostępności, wyceny, przygotowane linki do formularza i zapytania niczego nie rezerwują. Zapytanie jest niezobowiązujące, a hotel odpowiada telefonicznie lub e-mailem.

Opis rozmowy krok po kroku znajduje się w [przewodniku dla agentów AI](agent-guide.md).

## Dokumentacja

- [Bezpieczeństwo](security.md)

- [Przewodnik dla agentów AI](agent-guide.md)
- [Parametry i odpowiedzi narzędzi](tools.md)
- [Wydanie na GitHubie i serwer przykładowy](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Od wersji 2.13.2 wydania na GitHubie używają wersji z MCP Registry.
- [Zmiany działającego serwera według wersji](server-changelog.md)
- [Dokument OpenAPI tych samych usług jako API REST](https://psihotelchyne.cz/api/ai/openapi.json)
- [Ta dokumentacja w wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/PL-Strona-g%C5%82%C3%B3wna)
- [Wpis w MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest) (`cz.psihotelchyne/dog-hotel`)

## Opinie i wkład

- [Proszę zgłosić błąd, zaproponować zmianę lub zadać pytanie](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). Zgłoszenia są publiczne. Nie należy umieszczać w nich szczegółów zapytania.
- [Proszę zgłosić barierę dostępności](../ACCESSIBILITY.md) lub [poufnie zgłosić lukę](security.md).
- [Jak współtworzyć projekt](../CONTRIBUTING.md) wyjaśnia, jak przesłać poprawkę przez zgłoszenie i kto może otworzyć pull request.
- [Kodeks postępowania](../CODE_OF_CONDUCT.md) i [dziennik zmian](release-changelog.md).

## Licencja

Copyright © 2026 Psí hotel Chýně. Utwór jest udostępniany na licencji GNU Affero General Public License, wyłącznie w wersji 3, zob. [LICENSE](../../LICENSE): każdy, kto rozpowszechnia kopię, zmienioną lub nie, przekazuje jej odbiorcom kod źródłowy na tej samej licencji. Każdy, kto pozwala innym korzystać ze zmienionej wersji przez sieć, udostępnia tym użytkownikom kod źródłowy. Nazwa, logo i zdjęcia hotelu nie są objęte licencją. Dodatkowe warunki, warunki korzystania z działającego serwera i ograniczenia odpowiedzialności znajdują się w [NOTICE.md](../NOTICE.md).

Wykonane przez Clamier.
Za pomocą narzędzi: Claude, Codex i Google oraz mój mózg.
