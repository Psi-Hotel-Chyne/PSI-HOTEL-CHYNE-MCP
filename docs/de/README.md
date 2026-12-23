# MCP-Server des Psí hotel Chýně

[English](../en/README.md) · [Česky](../cs/README.md) · [Slovenčina](../sk/README.md) · [Polski](../pl/README.md) · **Deutsch** · [Українська](../uk/README.md)

**Startseite** · [Verbindung und Beispiele](connection.md) · [Leitfaden für KI-Agenten](agent-guide.md) · [Werkzeuge](tools.md) · [Änderungen am Live-Server](server-changelog.md) · [Versionshistorie](release-changelog.md) · [Sicherheit](security.md)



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

## Regeln für KI-Agenten

- Verwenden Sie den Server nur, wenn eine Person Sie bittet, die Leistungen des Hotels für ihren Hund zu prüfen oder das Hotel nach einer dieser Leistungen zu fragen.
- Zeigen Sie der Person eine Zusammenfassung der Anfrage und holen Sie ein klares Ja ein, bevor Sie `send_inquiry` aufrufen. Setzen Sie `confirmedByUser` erst nach dieser Zustimmung auf `true`.
- Stellen Sie jeweils eine Frage, bieten Sie Auswahlmöglichkeiten an und überspringen Sie bereits beantwortete Fragen. Fragen Sie nur auf Wunsch nach Uhrzeiten, weiteren Aufenthalten und einem Gutscheincode. Holen Sie vor der Abfrage von Name, Telefonnummer oder E-Mail-Adresse die Zustimmung zu deren Verwendung für diese Anfrage ein. Ohne eindeutige Zustimmung verwenden Sie `prepare_inquiry_form` ausschließlich mit Aufenthaltsdaten, geben den privaten Link `inquiry` unverändert weiter und erläutern `omitted`. Die Person ergänzt die Kontaktdaten und sendet das Formular selbst ab. Mit Zustimmung erfassen Sie die Kontaktdaten und lassen sich die vollständige Zusammenfassung gesondert bestätigen. Rufen Sie erst dann einmal `send_inquiry` mit `confirmedByUser: true` auf. Die vier lesenden Werkzeuge und URLs dürfen keine persönlichen Kontaktdaten enthalten.
- Verwenden Sie nur Angaben, die die Person Ihnen über den Hund macht, einschließlich Temperament, Beißen, Läufigkeit und Impfung. `send_inquiry` hat kein Feld für die Impfung; schreiben Sie sie in `message`. Füllen Sie ein Feld nur mit dem, was die Person Ihnen gesagt hat.
- Fragen Sie, ob die Person die Newsletter-E-Mails des Hotels wünscht. Setzen Sie `newsletterOptOut` auf `true`, wenn sie ablehnt.
- Senden Sie die Anfrage einmal. Nach einer Ablehnung wegen Validierung zeigen Sie die korrigierte Zusammenfassung und holen Sie eine neue Zustimmung ein. Bei einer Ratenbegrenzung halten Sie an. Ist das Ergebnis unklar, geben Sie der Person den Hotelkontakt und senden Sie nicht automatisch erneut.
- Stellen Sie Preisspannen als Schätzungen dar. Das Hotel bestätigt den endgültigen Preis.
- Verfügbarkeitsprüfungen, Preisauskünfte, vorbereitete Formularlinks und Anfragen reservieren nichts. Die Anfrage ist unverbindlich, und das Hotel antwortet per Telefon oder E-Mail.

Einen schrittweisen Gesprächsablauf finden Sie im [Leitfaden für KI-Agenten](agent-guide.md).

## Referenz

- [Sicherheit](security.md)

- [Leitfaden für KI-Agenten](agent-guide.md)
- [Werkzeugparameter und Antworten](tools.md)
- [GitHub-Release und Beispielserver](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Ab 2.13.2 verwenden die GitHub-Releases die Version der MCP Registry.
- [Änderungen des Live-Servers nach Version](server-changelog.md)
- [OpenAPI-Dokument derselben Leistungen als REST-API](https://psihotelchyne.cz/api/ai/openapi.json)
- [Diese Dokumentation im Wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/DE-Startseite)
- [Eintrag in der MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest) (`cz.psihotelchyne/dog-hotel`)

## Feedback und Beiträge

- [Einen Fehler melden, eine Änderung vorschlagen oder eine Frage stellen](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). Issues sind öffentlich. Lassen Sie Anfragedetails weg.
- [Eine Barriere bei der Barrierefreiheit melden](../ACCESSIBILITY.md) oder [eine Sicherheitslücke vertraulich offenlegen](security.md).
- [Wie man beiträgt](../CONTRIBUTING.md) erklärt, wie man einen Patch über ein Issue einreicht und wer einen Pull-Request öffnen kann.
- [Verhaltenskodex](../CODE_OF_CONDUCT.md) und [Änderungsprotokoll](release-changelog.md).

## Lizenz

Copyright © 2026 Psí hotel Chýně. Lizenziert unter der GNU Affero General Public License, ausschließlich Version 3, siehe [LICENSE](../../LICENSE): Wer eine Kopie weitergibt, verändert oder nicht, gibt den Empfängern den Quellcode unter derselben Lizenz. Wer andere eine veränderte Version über ein Netzwerk nutzen lässt, bietet diesen Nutzern den Quellcode an. Name, Logo und Fotos des Hotels sind nicht lizenziert. Zusätzliche Bedingungen, die Bedingungen für die Nutzung des Live-Servers und die Haftungsgrenzen stehen in [NOTICE.md](../NOTICE.md).

Erstellt von Clamier.
Mit Werkzeugen: Claude, Codex und Google sowie mein Gehirn.
