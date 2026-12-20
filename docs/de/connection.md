# Verbindung und Beispiele

[English](../en/connection.md) · [Česky](../cs/connection.md) · [Slovenčina](../sk/connection.md) · [Polski](../pl/connection.md) · **Deutsch** · [Українська](../uk/connection.md)

[Startseite](README.md) · **Verbindung und Beispiele** · [Leitfaden für KI-Agenten](agent-guide.md) · [Werkzeuge](tools.md) · [Änderungen am Live-Server](server-changelog.md) · [Versionshistorie](release-changelog.md) · [Sicherheit](security.md)


## Endpunkt und Transport

- Website: [psihotelchyne.cz](https://psihotelchyne.cz)
- MCP-Endpunkt: `https://psihotelchyne.cz/mcp`
- Transport: MCP Streamable HTTP, mit JSON-RPC 2.0 über HTTP POST
- Zugriff: Es ist keine Authentifizierung und kein API-Schlüssel erforderlich.
- Anfrage-Header: `Content-Type: application/json` und `Accept: application/json, text/event-stream`
- Inhaltstyp der Antwort: `application/json`

## Den Server zu einem MCP-Client hinzufügen

Fügen Sie in Ihrem MCP-Client einen Remote-Server hinzu, wählen Sie Streamable HTTP und setzen Sie seine URL wie in diesem Beispielserver-Eintrag gezeigt.

```json
{
  "url": "https://psihotelchyne.cz/mcp"
}
```

## Sicher ausprobieren mit dem Beispielserver

Der Ordner [example-server](../../example-server) enthält einen kleinen MCP-Server, der auf Ihrem Computer läuft. Er fragt den Live-Server nach Zimmern, Preisen und Verfügbarkeit, sodass Sie echte Daten sehen. `send_inquiry` wird dort nur simuliert: Es wird nichts an das Hotel gesendet und nichts gespeichert.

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
