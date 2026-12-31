# Änderungsprotokoll

[English](../en/release-changelog.md) · [Česky](../cs/release-changelog.md) · [Slovenčina](../sk/release-changelog.md) · [Polski](../pl/release-changelog.md) · **Deutsch** · [Українська](../uk/release-changelog.md)

[Startseite](README.md) · [Verbindung und Beispiele](connection.md) · [Leitfaden für KI-Agenten](agent-guide.md) · [Werkzeuge](tools.md) · [Änderungen am Live-Server](server-changelog.md) · **Versionshistorie** · [Sicherheit](security.md)



Ab 2.13.2 verwenden die GitHub-Releases, die Dokumentation und der Beispielserver die im [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest) veröffentlichte Version. Frühere Releases verwendeten eine eigene Nummerierung. Änderungen an den gehosteten Werkzeugen finden Sie im [Änderungsprotokoll des Live-Servers](server-changelog.md).

## 2.47.0 (2026-12-31)

- Die Werkzeugreferenz beschreibt die Sprache des Formularlinks und was `czkMax` enthalten kann. Der Beispielserver verhält sich unverändert.

## 2.45.7 (2026-12-31)

- Der Beispielserver nutzt Version 1.32.3 des MCP SDK und verhält sich unverändert.
- Die Werkzeugreferenz sagt nicht mehr, dass die Kastration außerhalb des Eingabeschemas liegt; das Feld `neutered` gibt es seit 2.43.0. Der Eintrag 2.42.0 im Änderungsprotokoll des Servers sagt, dass von `check_availability` und `get_price_quote` nur das zweite Werkzeug die Antworten zur Läufigkeit annimmt.

## 2.45.0 (2026-12-29)

- Die Werkzeugübersicht führt die zwei neuen Zuschlagsfelder von `get_hotel_info` auf. Der Beispielserver verhält sich unverändert.

## 2.43.0 (2026-12-29)

- Der Beispielserver akzeptiert für jeden Hund die optionale Antwort `neutered`, wie der Live-Server.

## 2.42.0 (2026-12-28)

- Der Beispielserver ist unverändert; das Server-Changelog beschreibt die Übersicht mit dem Preis, die ein Formularlink mit `via=ai` öffnet.

## 2.37.3 (2026-12-27)

- Der Beispielserver ist unverändert; das Server-Changelog beschreibt, dass der Live-Server `newsletterOptOut` als Text `"true"` oder `"false"` und die Hundeliste als JSON-Text annimmt.

## 2.36.0 (2026-12-27)

- Der Beispielserver ist unverändert; die Startseite der Dokumentation nennt Psí hotel Chýně als Autor.

## 2.35.0 (2026-12-27)

- Der Beispielserver ist unverändert; das Server-Changelog beschreibt, dass der Live-Server eine als Text gesendete Ganzzahl annimmt.

## 2.34.1 (2026-12-27)

- Der Beispielserver ist unverändert; die Dokumentation beschreibt die Anzahlung, über die die vereinbarte Ankunftszeit entscheidet.

## 2.29.0 (2026-12-26)

- Der Beispielserver ist unverändert; die Dokumentation beschreibt den Treuerabatt, den `get_hotel_info` nennt.

## 2.28.0 (2026-12-26)

- Der Beispielserver ist unverändert; die Dokumentation sagt, dass Bestellungen während des Aufenthalts auch ohne Konto im Anfrageformular gesendet werden können.

## 2.27.0 (2026-12-26)

- Der Beispielserver bleibt unverändert; die Dokumentation beschreibt die neuen Sätze von `get_hotel_info` über Zusatzleistungen und Bestellungen während des Aufenthalts.

## 2.25.0 (2026-12-25)

- Der Beispielserver bleibt unverändert; laut Dokumentation kann eine Mehrfachkarte für die Tagesbetreuung auch auf der Website des Hotels bestellt werden.

## 2.24.0 (2026-12-25)

- Der Beispielserver bleibt unverändert; die Dokumentation beschreibt die Mehrfachkarten für die Tagesbetreuung in `get_hotel_info`.

## 2.22.0 (2026-12-25)

- Der Beispielserver akzeptiert die Zimmer `deluxe` und `suite_premium` und für jeden Hund die optionale Antwort `bath`, wie der Live-Server.

## 2.14.0 (2026-12-22)

- Der Beispielserver lehnt ein `dogCount` außerhalb von 0 bis 4 oder `more` ab, bevor etwas gesendet wird, wie der Live-Server.

## 2.13.2 (2026-12-20)

- GitHub verwendet jetzt die Version der MCP Registry. Der Sprung von 1.3.1 auf 2.13.2 ändert nur die Nummerierung der Releases. Alle fünf Werkzeugschemas und die Simulation der Anfrage bleiben unverändert.
- Der Beispielserver und sein Client lesen ihre Version aus dem Paketmanifest. Die Release-Prüfung vergleicht das Tag und die Paketversion mit dem Registry-Eintrag, bevor veröffentlicht wird.
- Das Registry-Badge in beiden READMEs verlinkt auf den öffentlichen Eintrag. Der gehostete Server und der Registry-Eintrag sind von diesem Release unverändert.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.

## 1.3.1 (2026-12-19)

- [docs/agent-guide.md](agent-guide.md) und seine tschechische Fassung sagen, dass das obere Ende einer Preisauskunft einen Zuschlag für einen Welpen bis 12 Monate sowie für einen unkastrierten Rüden enthalten kann.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.

## 1.3.0 (2026-12-19)

- Das schreibgeschützte Werkzeug `prepare_inquiry_form` wurde zu [docs/tools.md](tools.md), zu den Werkzeugtabellen beider READMEs und zum Beispielserver hinzugefügt, der es an das Hotel weiterleitet. Es gibt einen Link zum Anfrageformular zurück, der keine Kontaktdaten der Person enthält.
- Der Beispielserver lehnt einen unbekannten Parameter unter Nennung seines Namens ab, auch innerhalb von `dogs`, und weist eine E-Mail-Adresse oder eine Telefonnummer im Freitext eines Formularlinks zurück, bevor etwas weitergeleitet wird. Seine Anweisungen verlangen die Einwilligung, bevor Kontaktdaten erfragt werden.
- [AGENTS.md](../../AGENTS.md) beschreibt, wie ein Agent die Hotelwerkzeuge verwendet.
- Beide READMEs sagen, welche Angaben die lesenden Werkzeuge akzeptieren und dass nur `send_inquiry` Kontaktdaten aufnimmt.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.

## 1.2.2 (2026-12-18)

- Das Repository heißt jetzt `PSI-HOTEL-CHYNE-MCP`; jeder Link zeigt auf den neuen Namen. GitHub leitet die alte Adresse weiter.

## 1.2.1 (2026-12-16)

- Der Beispielserver weist jetzt fehlerhafte Daten, Typen und unbekannte Werte zurück, bevor er Leseanfragen weiterleitet. So bleiben versehentliche Kontaktdaten in diesen Feldern lokal.
- Die Beschreibungen der Anzahlung und des zusätzlichen Spaziergangs wurden korrigiert und geklärt, wie Agenten mit fehlgeschlagenen Anfragen umgehen sollen.

## 1.2.0 (2026-12-16)

- Eine Startseite auf Englisch und Tschechisch wurde dem Ordner `docs` hinzugefügt.
- Die Dokumentation wurde außerdem im [GitHub-Wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki) veröffentlicht, aus den Dateien dieses Repositorys erzeugt, und aus beiden READMEs verlinkt.
- Das Beispielangebot in beiden Leitfäden für KI-Agenten wurde korrigiert: GitHub blendete in spitzen Klammern geschriebene Platzhalter aus.
- Die Beschreibung von `get_price_quote` in beiden READMEs wurde korrigiert: Es gibt auch einen Preis für eine Leistung ohne Zimmer an.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.

## 1.1.1 (2026-12-16)

- README: Die Beispielantwort zum Preis zeigt die seit 16. Dezember 2026 gültige Preisliste.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.

## 1.1.0 (2026-12-16)

- Ein Leitfaden für KI-Agenten auf Englisch und Tschechisch wurde hinzugefügt, der Zimmerauswahl, Preise, Verfügbarkeit und Anfragen behandelt.
- Die Leitfäden wurden aus beiden READMEs verlinkt und der tschechische Leitfaden aus dem Context7-Index ausgeschlossen.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.

## 1.0.5 (2026-12-16)

- Änderungen werden über Issues vorgeschlagen, weil Pull-Requests in diesem Repository deaktiviert sind. Siehe [CONTRIBUTING.md](../CONTRIBUTING.md).
- Die Dependabot-Konfiguration wurde entfernt.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.

## 1.0.4 (2026-12-16)

- Beispielserver: Ein Aufruf eines schreibgeschützten Werkzeugs mit einem Parameter, den das Werkzeug nicht kennt, wird abgelehnt, bevor etwas an das Hotel gesendet wird. Bisher wurde der zusätzliche Parameter weitergegeben, sodass personenbezogene Daten, die ein Assistent versehentlich hinzufügte, den Computer verlassen konnten.
- README: Die HTTP-Beispiele bestätigen die Initialisierung und senden den Header `MCP-Protocol-Version`. Hinzugefügt wurden Links zur Datenschutzerklärung, zum OpenAPI-Dokument und zur MCP Registry, der Preis eines zusätzlichen Spaziergangs und wo die Impfung einzutragen ist.
- Lizenzübersicht in README und NOTICE: Der Quellcode geht an die Empfänger und Netzwerknutzer, wie die Lizenz es vorsieht. Die Lizenz selbst bleibt gleich.
- NOTICE: Die zusätzliche Erlaubnis für die Dokumentation nennt Embeddings und RAG.
- Tests laufen in GitHub Actions, Dependabot überwacht die Abhängigkeiten und jede Version ab dieser erhält ein GitHub-Release.

## 1.0.3 (2026-12-16)

- [Werkzeugparameter und Antworten](../en/tools.md): Die verschachtelten Ausgabefelder von `get_hotel_info`, `check_availability` und `get_price_quote` wurden hinzugefügt.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.

## 1.0.2 (2026-12-15)

- Das [Änderungsprotokoll des Live-Servers](server-changelog.md) wurde ab seiner ersten öffentlichen Version 2.6.10 hinzugefügt.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.

## 1.0.1 (2026-12-15)

- Die Lizenz wurde von PolyForm Strict 1.0.0 auf AGPL-3.0-only geändert, damit Dokumentationsdienste sie erkennen. Der Beispielserver funktioniert wie zuvor.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.

## 1.0.0 (2026-12-15)

- Neuer Beispielserver: liest Zimmer, Preise und Verfügbarkeit live und simuliert nur eine Anfrage.
- README: Beispielantworten und Anleitungen für den Beispielserver.
- Die Lizenz wurde von Apache-2.0 auf die PolyForm Strict License 1.0.0 geändert, mit einem Hinweis auf den Namen des Hotels und die Nutzung des Live-Servers.
- Der Beitragsleitfaden und die Sicherheitsrichtlinie wurden hinzugefügt.

In dieser Version wurde keine bekannte Sicherheitslücke behoben.
