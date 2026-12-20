[English](README.md) · [Česky](README.cs.md) · [Slovenčina](README.sk.md) · **Polski** · [Deutsch](README.de.md) · [Українська](README.uk.md) · [AGPL-3.0](LICENSE)

[![MCP Observatory risk grade](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/risk-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![Better Stack Badge](https://incidents.betterstack.com/status-badges/v1/monitor/37bc9.svg)](https://incidents.betterstack.com/?utm_source=status_badge)
[![MCP Observatory: known vulnerabilities](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/vulns-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)

[![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fcz.psihotelchyne%252Fdog-hotel%2Fversions%2Flatest&query=%24.server.version&label=MCP+Registry&color=2ea44f&prefix=v)](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest)
[![Toolpulse](https://toolpulse.avanciq.com/badge/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/s/cz-psihotelchyne-dog-hotel-7b9efa/)
[![Toolpulse seal](https://toolpulse.avanciq.com/seal/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/api/seal/cz-psihotelchyne-dog-hotel-7b9efa)


[![Pokoje Classic, Premium, Suite i VIP, ceny za 24 godziny, dopłaty wagowe i zasady rozliczeń (grafika po angielsku)](assets/rooms.en.webp)](https://psihotelchyne.cz/pl/cenik)

# Serwer MCP Psiego hotelu Chýně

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

## Jak wyglądają odpowiedzi

To przykładowe odpowiedzi z 16 grudnia 2026 r. Serwer zawsze zwraca aktualne wartości.

**`get_hotel_info`**, pokoje:

| Pokój | Cena za 24 godziny | Psy objęte | Spacery dziennie | Codzienne zdjęcie |
| --- | --- | --- | --- | --- |
| Classic | 550 CZK | 1 | 0 | Nie |
| Premium | 650 CZK | 1 | 1 | Tak |
| Suite | 1,100 CZK | 2 | 0 | Nie |
| VIP (cały dom, wszystko w cenie) | 2,200 CZK | 2 | 2 | Tak |

Dodatkowy spacer ponad liczbę wliczoną w pokój kosztuje 200 CZK za psa w każdym pokoju, także w VIP.

**`check_availability`**, od 14 do 16 lutego 2027 (serwer odpowiada po angielsku):

> No full or closed day in this range. Occupancy: low. [...] Nothing is reserved.

**`get_price_quote`**, jeden pies, od 14 do 16 lutego 2027 (serwer odpowiada po angielsku):

> Indicative price for 1 dog(s), 2027-02-14 to 2027-02-16: Classic 1 100 to 2 510 Kč; Premium 1 300 to 2 710 Kč; VIP 4 400 Kč. [...] The price is indicative and nothing is reserved.

Cena jest zakresem, ponieważ nie podano wielkości psa ani odpowiedzi o cieczce.

## Bezpieczne próby z serwerem przykładowym

Folder [example-server](example-server) zawiera mały serwer MCP działający na komputerze użytkownika. Pyta działający serwer o pokoje, ceny i dostępność, dzięki czemu użytkownik widzi prawdziwe dane. `send_inquiry` jest tam tylko symulowane: nic nie jest wysyłane do hotelu i nic nie jest przechowywane.

Wymagany jest Node.js w wersji 20 lub nowszej.

```sh
cd example-server
npm ci --ignore-scripts
```

Następnie należy dodać go do klienta MCP jako serwer lokalny (stdio), podając pełną ścieżkę do pliku:

```json
{
  "command": "node",
  "args": ["/path/to/example-server/server.mjs"]
}
```

## Dodawanie serwera do klienta MCP

Należy dodać zdalny serwer w kliencie MCP, wybrać Streamable HTTP i ustawić jego adres URL tak, jak pokazano w tym przykładowym wpisie serwera.

```json
{
  "url": "https://psihotelchyne.cz/mcp"
}
```

## Przykłady HTTP

Biblioteka klienta MCP wykonuje te kroki sama.

### Inicjalizacja

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"example-client","version":"1.0.0"}}}'
```

### Potwierdzenie inicjalizacji

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

Serwer odpowiada kodem 202 z pustym ciałem.

### Lista narzędzi

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

### Pobranie orientacyjnej wyceny

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_price_quote","arguments":{"from":"2027-02-14","to":"2027-02-16","dogs":1}}}'
```


### Przygotowanie formularza bez wysyłania zapytania

Przykład wykorzystuje fikcyjne dane pobytu. Przekaż link `inquiry` bez zmian i wyjaśnij pola `omitted`. Link niczego nie rezerwuje.

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "prepare_inquiry_form",
    "arguments": {
      "service": "stay",
      "from": "2027-02-14",
      "to": "2027-02-16",
      "variant": "classic",
      "dogCount": 1,
      "dogs": [
        {
          "name": "Rex",
          "breed": "mix",
          "size": "medium",
          "sex": "male",
          "bite": "no"
        }
      ],
      "language": "pl"
    }
  }
}
```

## Zasady dla agentów AI

- Należy korzystać z serwera tylko wtedy, gdy osoba prosi o sprawdzenie usług hotelu dla jej psa lub o zapytanie hotelu o jedną z tych usług.
- Należy pokazać osobie podsumowanie zapytania i uzyskać wyraźne „tak” przed wywołaniem `send_inquiry`. Należy ustawić `confirmedByUser` na `true` dopiero po tej akceptacji.
- Zadawaj po jednym pytaniu, przedstawiaj dostępne możliwości i pomijaj pytania, na które już udzielono odpowiedzi. O godziny, dodatkowe pobyty i kod rabatowy pytaj tylko na życzenie. Zanim poprosisz o imię i nazwisko, telefon lub e-mail, uzyskaj zgodę na ich wykorzystanie w tym zapytaniu. Bez jednoznacznej zgody użyj `prepare_inquiry_form` wyłącznie z danymi pobytu, przekaż prywatny link `inquiry` bez zmian i wyjaśnij pola `omitted`. Osoba samodzielnie uzupełni kontakt i wyśle formularz. Po uzyskaniu zgody zbierz dane kontaktowe i poproś o odrębne zatwierdzenie pełnego podsumowania. Dopiero wtedy raz wywołaj `send_inquiry` z `confirmedByUser: true`. Żadne z czterech narzędzi tylko do odczytu ani adres URL nie mogą zawierać osobistych danych kontaktowych.
- Należy korzystać wyłącznie z informacji o psie podanych przez osobę, w tym o usposobieniu, gryzieniu, cieczce i szczepieniach. `send_inquiry` nie ma pola na szczepienia; należy je umieścić w `message`. Pole należy wypełniać tylko tym, co powiedziała osoba.
- Należy zapytać, czy osoba chce otrzymywać e-maile z nowościami hotelu. Należy ustawić `newsletterOptOut` na `true`, jeśli odmówi.
- Zapytanie należy wysłać raz. Po odrzuceniu z powodu walidacji należy pokazać poprawione podsumowanie i uzyskać nową akceptację. Przy limicie żądań należy zakończyć. Jeśli wynik jest niejasny, należy podać osobie kontakt do hotelu i nie wysyłać ponownie automatycznie.
- Zakresy cen należy przedstawiać jako szacunki. Ostateczną cenę potwierdza hotel.
- Sprawdzenia dostępności, wyceny, przygotowane linki do formularza i zapytania niczego nie rezerwują. Zapytanie jest niezobowiązujące, a hotel odpowiada telefonicznie lub e-mailem.

Opis rozmowy krok po kroku znajduje się w [przewodniku dla agentów AI](docs/agent-guide.pl.md).

## Dokumentacja

- [Bezpieczeństwo](SECURITY.md#polski)

- [Przewodnik dla agentów AI](docs/agent-guide.pl.md)
- [Parametry i odpowiedzi narzędzi](docs/tools.pl.md)
- [Wydanie na GitHubie i serwer przykładowy](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Od wersji 2.13.2 wydania na GitHubie używają wersji z MCP Registry.
- [Zmiany działającego serwera według wersji](docs/server-changelog.pl.md)
- [Dokument OpenAPI tych samych usług jako API REST](https://psihotelchyne.cz/api/ai/openapi.json)
- [Ta dokumentacja w wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/PL-Strona-g%C5%82%C3%B3wna)
- [Wpis w MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest) (`cz.psihotelchyne/dog-hotel`)

## Opinie i wkład

- [Proszę zgłosić błąd, zaproponować zmianę lub zadać pytanie](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). Zgłoszenia są publiczne. Nie należy umieszczać w nich szczegółów zapytania.
- [Proszę zgłosić barierę dostępności](ACCESSIBILITY.md) lub [poufnie zgłosić lukę](SECURITY.md#polski).
- [Jak współtworzyć projekt](CONTRIBUTING.md) wyjaśnia, jak przesłać poprawkę przez zgłoszenie i kto może otworzyć pull request.
- [Kodeks postępowania](CODE_OF_CONDUCT.md) i [dziennik zmian](CHANGELOG.pl.md).

## Licencja

Copyright © 2026 Psí hotel Chýně. Utwór jest udostępniany na licencji GNU Affero General Public License, wyłącznie w wersji 3, zob. [LICENSE](LICENSE): każdy, kto rozpowszechnia kopię, zmienioną lub nie, przekazuje jej odbiorcom kod źródłowy na tej samej licencji. Każdy, kto pozwala innym korzystać ze zmienionej wersji przez sieć, udostępnia tym użytkownikom kod źródłowy. Nazwa, logo i zdjęcia hotelu nie są objęte licencją. Dodatkowe warunki, warunki korzystania z działającego serwera i ograniczenia odpowiedzialności znajdują się w [NOTICE.md](NOTICE.md).

Wykonane przez Clamier.
Za pomocą narzędzi: Claude, Codex i Google oraz mój mózg.
