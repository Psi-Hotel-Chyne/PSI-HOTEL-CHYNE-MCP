[English](README.md) · [Česky](README.cs.md) · [Slovenčina](README.sk.md) · [Polski](README.pl.md) · **Deutsch** · [Українська](README.uk.md) · [AGPL-3.0](LICENSE)

[![MCP Observatory risk grade](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/risk-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![Better Stack Badge](https://incidents.betterstack.com/status-badges/v1/monitor/37bc9.svg)](https://incidents.betterstack.com/?utm_source=status_badge)
[![MCP Observatory: known vulnerabilities](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/vulns-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)

[![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fcz.psihotelchyne%252Fdog-hotel%2Fversions%2Flatest&query=%24.server.version&label=MCP+Registry&color=2ea44f&prefix=v)](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest)
[![Toolpulse](https://toolpulse.avanciq.com/badge/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/s/cz-psihotelchyne-dog-hotel-7b9efa/)
[![Toolpulse seal](https://toolpulse.avanciq.com/seal/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/api/seal/cz-psihotelchyne-dog-hotel-7b9efa)


[![Zimmer Classic, Premium, Suite und VIP, Preise pro 24 Stunden, Gewichtszuschläge und Abrechnungsregeln (Grafik auf Englisch)](assets/rooms.en.webp)](https://psihotelchyne.cz/de/cenik)

# MCP-Server des Psí hotel Chýně

Psí hotel Chýně ist ein Hundehotel in Chýně bei Prag in Tschechien. Sein öffentlicher Model Context Protocol (MCP)-Server liefert Hotelinformationen, prüft die Verfügbarkeit, schätzt Preise und sendet unverbindliche Anfragen. Er kann auch einen Link zum Anfrageformular vorbereiten.

## Endpunkt und Transport

- Website: [psihotelchyne.cz](https://psihotelchyne.cz)
- MCP-Endpunkt: `https://psihotelchyne.cz/mcp`
- Transport: MCP Streamable HTTP, mit JSON-RPC 2.0 über HTTP POST
- Zugriff: Es ist keine Authentifizierung und kein API-Schlüssel erforderlich.
- Anfrage-Header: `Content-Type: application/json` und `Accept: application/json, text/event-stream`
- Inhaltstyp der Antwort: `application/json`

## Werkzeuge

| Werkzeug | Titel | Nur lesend | Beschreibung |
| --- | --- | --- | --- |
| `get_hotel_info` | Hotelinformationen | Ja | Gibt die Leistungen des Hotels zurück, seine Zimmer mit ihren Preisen pro 24 Stunden in CZK, die Größenklassen für Hunde, die Saisonregel und Zuschläge, Kontaktdaten sowie Links zum Anfrageformular, zur Preisliste und zu den Bedingungen. |
| `check_availability` | Verfügbarkeit prüfen | Ja | Gibt an, welche Tage eines Zeitraums für eine Leistung ausgebucht oder geschlossen sind. |
| `get_price_quote` | Unverbindliche Preisauskunft einholen | Ja | Gibt einen Richtpreis (eine Spanne von czk bis czkMax) je angebotenem Zimmer oder für eine Leistung ohne Zimmer für Daten, eine Anzahl Hunde und, wenn bekannt, die Größe, die Läufigkeitsantwort und die Antwort zur Aggressivität gegenüber Hunden jedes Hundes, zusammen mit der Verfügbarkeit derselben Daten. |
| `prepare_inquiry_form` | Ein Anfrageformular vorbereiten | Ja | Erstellt einen Link zum Hotelformular nur aus Aufenthaltsdetails. |
| `send_inquiry` | Eine unverbindliche Anfrage senden | Nein | Sendet eine unverbindliche Anfrage an das Hotel für die Person, für die Sie handeln. |

Verwenden Sie `get_hotel_info` für aktuelle Preise.

**Rufen Sie `send_inquiry` nicht zum Testen auf. Es sendet eine echte Anfrage an das Hotel.**

Eine Anfrage enthält personenbezogene Daten; wie das Hotel damit umgeht, steht in der [Datenschutzerklärung](https://psihotelchyne.cz/de/soukromi).

Datenschutz: Die Werkzeuge `check_availability`, `get_price_quote` und `prepare_inquiry_form` akzeptieren nur Aufenthaltsparameter (Leistung, Zimmer, Daten, Anzahl der Hunde und die Antworten zu jedem Hund; `prepare_inquiry_form` außerdem Name und Rasse des Hundes, Übergabezeiten und einen Aktionscode); jeder andere Parameter wird vom Server abgelehnt. Der Link zum Anfrageformular, den diese Werkzeuge zurückgeben, enthält nur diese Informationen und lässt die Kontaktfelder des Formulars leer. Nur das Werkzeug `send_inquiry` akzeptiert einen Namen, eine Telefonnummer und eine E-Mail-Adresse. Die Anweisungen des Servers verlangen, dass der Assistent vor dem Erfragen die Einwilligung des Nutzers einholt. Wenn der Nutzer nicht einwilligt, erfragt der Assistent keine Kontaktdaten, sondern stellt den Formularlink bereit, in den der Nutzer sie selbst einträgt.

## Wie die Antworten aussehen

Dies sind Beispielantworten vom 16. Dezember 2026. Der Server gibt immer die aktuellen Werte zurück.

**`get_hotel_info`**, Zimmer:

| Zimmer | Preis pro 24 Stunden | Abgedeckte Hunde | Spaziergänge pro Tag | Tägliches Foto |
| --- | --- | --- | --- | --- |
| Classic | 550 CZK | 1 | 0 | Nein |
| Premium | 650 CZK | 1 | 1 | Ja |
| Suite | 1,100 CZK | 2 | 0 | Nein |
| VIP (das ganze Haus, all-inclusive) | 2,200 CZK | 2 | 2 | Ja |

Ein zusätzlicher Spaziergang über die im Zimmer enthaltene Anzahl hinaus kostet 200 CZK pro Hund in jedem Zimmer, auch in VIP.

**`check_availability`**, 14. bis 16. Februar 2027 (der Server antwortet auf Englisch):

> No full or closed day in this range. Occupancy: low. [...] Nothing is reserved.

**`get_price_quote`**, ein Hund, 14. bis 16. Februar 2027 (der Server antwortet auf Englisch):

> Indicative price for 1 dog(s), 2027-02-14 to 2027-02-16: Classic 1 100 to 2 510 Kč; Premium 1 300 to 2 710 Kč; VIP 4 400 Kč. [...] The price is indicative and nothing is reserved.

Der Preis ist eine Spanne, weil die Größe des Hundes und seine Läufigkeitsantwort nicht angegeben wurden.

## Sicher ausprobieren mit dem Beispielserver

Der Ordner [example-server](example-server) enthält einen kleinen MCP-Server, der auf Ihrem Computer läuft. Er fragt den Live-Server nach Zimmern, Preisen und Verfügbarkeit, sodass Sie echte Daten sehen. `send_inquiry` wird dort nur simuliert: Es wird nichts an das Hotel gesendet und nichts gespeichert.

Sie benötigen Node.js 20 oder neuer.

```sh
cd example-server
npm ci --ignore-scripts
```

Fügen Sie ihn dann in Ihrem MCP-Client als lokalen (stdio) Server mit dem vollständigen Pfad zur Datei hinzu:

```json
{
  "command": "node",
  "args": ["/path/to/example-server/server.mjs"]
}
```

## Den Server zu einem MCP-Client hinzufügen

Fügen Sie in Ihrem MCP-Client einen Remote-Server hinzu, wählen Sie Streamable HTTP und setzen Sie seine URL wie in diesem Beispielserver-Eintrag gezeigt.

```json
{
  "url": "https://psihotelchyne.cz/mcp"
}
```

## HTTP-Beispiele

Eine MCP-Client-Bibliothek erledigt diese Schritte selbst.

### Initialisieren

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"example-client","version":"1.0.0"}}}'
```

### Die Initialisierung bestätigen

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

Der Server antwortet mit 202 und einem leeren Body.

### Werkzeuge auflisten

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

### Eine unverbindliche Preisauskunft einholen

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_price_quote","arguments":{"from":"2027-02-14","to":"2027-02-16","dogs":1}}}'
```


### Formular vorbereiten, ohne eine Anfrage zu senden

Das Beispiel verwendet fiktive Aufenthaltsdaten. Geben Sie den Link `inquiry` unverändert weiter und erläutern Sie `omitted`. Der Link reserviert nichts.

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
      "language": "de"
    }
  }
}
```

## Regeln für KI-Agenten

- Verwenden Sie den Server nur, wenn eine Person Sie bittet, die Leistungen des Hotels für ihren Hund zu prüfen oder das Hotel nach einer dieser Leistungen zu fragen.
- Zeigen Sie der Person eine Zusammenfassung der Anfrage und holen Sie ein klares Ja ein, bevor Sie `send_inquiry` aufrufen. Setzen Sie `confirmedByUser` erst nach dieser Zustimmung auf `true`.
- Stellen Sie jeweils eine Frage, bieten Sie Auswahlmöglichkeiten an und überspringen Sie bereits beantwortete Fragen. Fragen Sie nur auf Wunsch nach Uhrzeiten, weiteren Aufenthalten und einem Gutscheincode. Holen Sie vor der Abfrage von Name, Telefonnummer oder E-Mail-Adresse die Zustimmung zu deren Verwendung für diese Anfrage ein. Ohne eindeutige Zustimmung verwenden Sie `prepare_inquiry_form` ausschließlich mit Aufenthaltsdaten, geben den privaten Link `inquiry` unverändert weiter und erläutern `omitted`. Die Person ergänzt die Kontaktdaten und sendet das Formular selbst ab. Mit Zustimmung erfassen Sie die Kontaktdaten und lassen sich die vollständige Zusammenfassung gesondert bestätigen. Rufen Sie erst dann einmal `send_inquiry` mit `confirmedByUser: true` auf. Die vier lesenden Werkzeuge und URLs dürfen keine persönlichen Kontaktdaten enthalten.
- Verwenden Sie nur Angaben, die die Person Ihnen über den Hund macht, einschließlich Temperament, Beißen, Läufigkeit und Impfung. `send_inquiry` hat kein Feld für die Impfung; schreiben Sie sie in `message`. Füllen Sie ein Feld nur mit dem, was die Person Ihnen gesagt hat.
- Fragen Sie, ob die Person die Newsletter-E-Mails des Hotels wünscht. Setzen Sie `newsletterOptOut` auf `true`, wenn sie ablehnt.
- Senden Sie die Anfrage einmal. Nach einer Ablehnung wegen Validierung zeigen Sie die korrigierte Zusammenfassung und holen Sie eine neue Zustimmung ein. Bei einer Ratenbegrenzung halten Sie an. Ist das Ergebnis unklar, geben Sie der Person den Hotelkontakt und senden Sie nicht automatisch erneut.
- Stellen Sie Preisspannen als Schätzungen dar. Das Hotel bestätigt den endgültigen Preis.
- Verfügbarkeitsprüfungen, Preisauskünfte, vorbereitete Formularlinks und Anfragen reservieren nichts. Die Anfrage ist unverbindlich, und das Hotel antwortet per Telefon oder E-Mail.

Einen schrittweisen Gesprächsablauf finden Sie im [Leitfaden für KI-Agenten](docs/agent-guide.de.md).

## Referenz

- [Sicherheit](SECURITY.md#deutsch)

- [Leitfaden für KI-Agenten](docs/agent-guide.de.md)
- [Werkzeugparameter und Antworten](docs/tools.de.md)
- [GitHub-Release und Beispielserver](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Ab 2.13.2 verwenden die GitHub-Releases die Version der MCP Registry.
- [Änderungen des Live-Servers nach Version](docs/server-changelog.de.md)
- [OpenAPI-Dokument derselben Leistungen als REST-API](https://psihotelchyne.cz/api/ai/openapi.json)
- [Diese Dokumentation im Wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/DE-Startseite)
- [Eintrag in der MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest) (`cz.psihotelchyne/dog-hotel`)

## Feedback und Beiträge

- [Einen Fehler melden, eine Änderung vorschlagen oder eine Frage stellen](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). Issues sind öffentlich. Lassen Sie Anfragedetails weg.
- [Eine Barriere bei der Barrierefreiheit melden](ACCESSIBILITY.md) oder [eine Sicherheitslücke vertraulich offenlegen](SECURITY.md#deutsch).
- [Wie man beiträgt](CONTRIBUTING.md) erklärt, wie man einen Patch über ein Issue einreicht und wer einen Pull-Request öffnen kann.
- [Verhaltenskodex](CODE_OF_CONDUCT.md) und [Änderungsprotokoll](CHANGELOG.de.md).

## Lizenz

Copyright © 2026 Psí hotel Chýně. Lizenziert unter der GNU Affero General Public License, ausschließlich Version 3, siehe [LICENSE](LICENSE): Wer eine Kopie weitergibt, verändert oder nicht, gibt den Empfängern den Quellcode unter derselben Lizenz. Wer andere eine veränderte Version über ein Netzwerk nutzen lässt, bietet diesen Nutzern den Quellcode an. Name, Logo und Fotos des Hotels sind nicht lizenziert. Zusätzliche Bedingungen, die Bedingungen für die Nutzung des Live-Servers und die Haftungsgrenzen stehen in [NOTICE.md](NOTICE.md).

Erstellt von Clamier.
Mit Werkzeugen: Claude, Codex und Google sowie mein Gehirn.
