# Änderungsprotokoll des Live-Servers

[English](../en/server-changelog.md) · [Česky](../cs/server-changelog.md) · [Slovenčina](../sk/server-changelog.md) · [Polski](../pl/server-changelog.md) · **Deutsch** · [Українська](../uk/server-changelog.md)

[Startseite](README.md) · [Verbindung und Beispiele](connection.md) · [Leitfaden für KI-Agenten](agent-guide.md) · [Werkzeuge](tools.md) · **Änderungen am Live-Server** · [Versionshistorie](release-changelog.md) · [Sicherheit](security.md)



Änderungen des Live-MCP-Servers des Hotels unter `https://psihotelchyne.cz/mcp`, die ein MCP-Client oder ein KI-Assistent bemerken kann. Seit 2.13.2 folgen der Beispielserver und die Dokumentation der Version der MCP Registry. Die Versionshinweise stehen in [CHANGELOG.de.md](release-changelog.md).

Der Live-Server teilt seine Versionsnummer mit der Website des Hotels; hier fehlende Nummern sind daher Releases ohne bemerkenswerte Änderung des MCP-Servers. Die laufende Version steht in `serverInfo.version` der `initialize`-Antwort. Preise und Verfügbarkeit ändern sich ohne neue Version. Datumsangaben beziehen sich auf tschechische Zeit.

## 2.47.0 (2026-12-31)

- `prepare_inquiry_form` verlinkt jetzt auf das Formular in der mit `language` angegebenen Sprache. Bisher öffnete der Link immer das tschechische Formular, und `language` stand in `omitted`.
- `get_price_quote` antwortet für ein Kennenlerntreffen ohne Hund (`dogs` 0) jetzt mit einem Preis von 0 CZK statt mit leerem `quotes`.
- Die Beschreibung von `czkMax` sagt, dass der obere Preis einen Zuschlag für einen unkastrierten Rüden oder einen Welpen enthalten kann. Das ist die einzige Änderung in `tools/list`.

## 2.45.7 (2026-12-31)

- `tools/list` gibt bei ganzen Zahlen `minimum` und `maximum` an und schreibt wiederholte Teile einer Antwort aus, statt `$ref` zu verwenden. Es werden dieselben Fragen angenommen, die Antworten bleiben gleich.

## 2.45.0 (2026-12-29)

- `get_hotel_info` hat zwei neue Felder, `intactMaleSurchargeCzkPerDogPerDay` und `puppySurchargeCzkPerDogPerDay`. Diese Beträge standen bisher nur im Text der Antwort.

## 2.43.0 (2026-12-29)

- `send_inquiry` und `prepare_inquiry_form` nehmen für jeden Rüden eine optionale Antwort `neutered` (`yes` oder `no`) an, sodass das Formular die Person nicht mehr nach der Kastration fragt. In `tools/list` ist das ein neues Feld, sonst hat sich dort nichts geändert.
- Ein Formularlink mit einem weiteren Aufenthalt (`term2_date_from` usw.), dessen Datum fehlt oder nicht angenommen wird, verliert diesen Aufenthalt nicht mehr; das Formular fragt nach dem Datum.

## 2.42.0 (2026-12-28)

- Bei `check_availability` und `get_price_quote` enthält der Link `inquiry` jetzt auch die gesendete Antwort zur Aggression, bei `get_price_quote` außerdem die Antworten zur Läufigkeit `now`, `soon` und `male`. Das Formular fragt nicht mehr danach. `tools/list` bleibt unverändert.
- Ein Formularlink mit `via=ai` öffnet jetzt eine Übersicht der Anfrage mit dem Preis. Die Person prüft sie dort und ergänzt danach nur, was fehlt.

## 2.37.3 (2026-12-27)

- In `send_inquiry` werden jetzt `newsletterOptOut` als Text `"true"` oder `"false"` und `dogs` als JSON-Text der Liste angenommen; vorher wurde der Aufruf mit `bad_value` abgelehnt. Anderer Text wird weiterhin abgelehnt, und eine als Text gesendete Liste hat dieselben Grenzen wie eine direkt gesendete. Dasselbe gilt für `dogs` in `prepare_inquiry_form`. `tools/list` ist unverändert.

## 2.34.2 (2026-12-27)

- Eine als Text gesendete Ganzzahl (`"1"`) wird jetzt als Zahl angenommen, in `dogCount` von `send_inquiry` und `prepare_inquiry_form` sowie in `dogs` von `check_availability` und `get_price_quote`; vorher wurde der Aufruf mit `bad_value` abgelehnt. Die Grenzen sind unverändert. Ein fehlendes `dogCount` oder `confirmedByUser` wird jetzt als `required` abgelehnt, nicht als `bad_value`. `tools/list` ist unverändert.

## 2.34.1 (2026-12-27)

- Über die Anzahlung entscheidet jetzt die Uhrzeit: Ein Aufenthalt braucht eine, wenn die vereinbarte Ankunftszeit mehr als 72 Stunden nach dem Absenden der Anfrage liegt; ohne vereinbarte Uhrzeit zählen weiterhin ganze Tage. Bei einer Ankunft genau 3 Tage nach heute liefert `get_price_quote` `deposit: null`, und der Antworttext nennt die Bedingung. Das sagt auch die Beschreibung des Feldes `deposit` in `tools/list`; Namen und Typen der Felder sind unverändert.

## 2.29.0 (2026-12-26)

- Der Text von `get_hotel_info` nennt jetzt den Treuerabatt: Der 10. Aufenthalt eines Kunden innerhalb seines Jahres ist um 10 % günstiger, der 25. um 20 % und der 50. um 30 %. Er gilt nicht für VIP und nicht für die Tage vom 23.12. bis 1.1.; von mehreren Rabatten gilt nur der höchste. `get_price_quote` berücksichtigt ihn nicht, weil die Tools den Kunden nicht kennen. Die Schemas der Tools sind unverändert.

## 2.28.0 (2026-12-26)

- Der Text von `get_hotel_info` sagt jetzt auch, dass Kunden ohne Konto dasselbe während des Aufenthalts im Anfrageformular unter `https://psihotelchyne.cz/poptavka` anfragen können. Die Tools können diese Anfrage nicht senden. Die Schemas der Tools sind unverändert.

## 2.27.0 (2026-12-26)

- Der Text von `get_hotel_info` nennt jetzt den Preis für einen zusätzlichen Spaziergang außerhalb des Gartens (200 Kč pro Spaziergang und Hund) und für einen Videoanruf über WhatsApp (50 Kč pro Anruf; bei Deluxe ist einer pro Aufenthalt im Preis enthalten, bei VIP alle).
- Derselbe Text sagt, dass Kunden mit einem Konto während des Aufenthalts unter `https://psihotelchyne.cz/ucet` eine spätere Abreise (höchstens 7 Tage), einen Videoanruf, einen zusätzlichen Spaziergang oder ein Bad anfragen können; das Hotel bestätigt es per E-Mail. Die Tools können diese Anfrage nicht senden. Die Schemas der Tools sind unverändert.

## 2.25.0 (2026-12-25)

- Eine Mehrfachkarte für die Tagesbetreuung kann jetzt auch auf der Website des Hotels bestellt werden, auf der Seite `/permanentka`; das steht auch in der Beschreibung von `get_hotel_info`. Die Werkzeuge selbst verkaufen weiterhin keine Mehrfachkarten.

## 2.24.0 (2026-12-25)

- `get_hotel_info` liefert bei der Leistung `daycare` zusätzlich `passes`: vorausbezahlte Mehrfachkarten für einen bestimmten Hund, jeweils mit `entries` (Anzahl der Eintritte), `priceCzk` und `validMonths`. Sie werden telefonisch oder vor Ort verkauft, nicht über diese Werkzeuge; `get_price_quote` nennt weiterhin den Preis einzelner Tage.

## 2.22.0 (2026-12-25)

- Für Anfragen, die seit dieser Version gesendet werden, gilt Preisliste 6. Neue Zimmerschlüssel `deluxe` und `suite_premium`; `suite` heißt jetzt Suite Classic. Jedes Feld `variant` akzeptiert sie.
- `get_hotel_info` liefert zusätzlich `lengthDiscounts` (Rabatt für längere Aufenthalte), `bathCzkPerStay` in `dogSizes` sowie `bathFromDays`, `lengthDiscount` und `takesPromo` in `rooms`.
- `get_price_quote` liefert zusätzlich `lengthDiscountPercent`, `lengthDiscountCzk` und `bathIncluded`. Der Rabatt ist von `czk` und `czkMax` bereits abgezogen; ein bezahltes Bad ist im Angebot nicht enthalten.
- `send_inquiry` und `prepare_inquiry_form` nehmen für jeden Hund eine optionale Antwort `bath` an.
- `surchargeCzkPerDogPerDay` beträgt 50 für einen Hund der Größe `medium` (vorher 100), 100 für einen Hund der Größe `large` (vorher 150) und 150 für einen Hund der Größe `giant` (vorher 200).

## 2.21.0 (2026-12-25)

- `get_price_quote` liefert in `deposit.percent` den Wert 10, vorher 30. Wann eine Anzahlung verlangt wird und wann sie fällig ist, bleibt gleich. Eine späte Stornierung oder ein Nichterscheinen kostet jetzt die normale Stornogebühr, und eine gezahlte Anzahlung wird darauf angerechnet; die ganze Regel steht in `deposit.rule`.
- `surchargeCzkPerDogPerDay` in `get_hotel_info` beträgt 150 für einen Hund der Größe `large` (vorher 200) und 200 für einen Hund der Größe `giant` (vorher 400). Die Preisspannen von `get_price_quote` richten sich danach.
- Beides gilt für Anfragen, die seit dem 25. Dezember 2026 gesendet werden. Die Werkzeugschemas sind unverändert.

## 2.14.0 (2026-12-22)

- `dogCount` von `send_inquiry` und `prepare_inquiry_form` akzeptiert nur 0 bis 4 oder `more`, und `message` von `send_inquiry` höchstens 2000 Zeichen. Die Eingabeschemas nennen jetzt die Grenzen, die das Formular des Hotels schon immer hatte; ein Wert außerhalb wird als `bad_value` abgelehnt.
- `fullDays` ist so beschrieben, wie es seit 2.13.1 funktioniert: Bei der Tagesbetreuung und einem Meeting wird nur der erste Tag der Anfrage geprüft, und ein Meetingtag wird auch dann genannt, wenn dessen Regeln ihn nicht zulassen. Fragen Sie immer nach einem einzelnen Tag. Umfasst die Anfrage mehrere Tage, nennt der Antworttext den einzigen geprüften Tag.
- Die Beschreibungen von `deposit`, `depositCzk`, `depositCzkMax`, `dueDays` und `allInclusive` entsprechen der aktuellen Anzahlungsregel und den zusätzlichen Spaziergängen. `notOffered` erwähnt keine Anfrage für mehrere Zeiträume mehr, die diese Werkzeuge nicht annehmen. `bite` gibt an, dass es bei mehr als 2 Hunden ignoriert wird.

## 2.13.2 (2026-12-19)

- `prepare_inquiry_form` lässt auch einen Aktionscode, der wie eine Telefonnummer oder eine E-Mail-Adresse aussieht (er enthält `@` oder mindestens sechs Ziffern), aus dem `inquiry`-Link heraus und nennt `promoCode` in `omitted`.
- Die Prüfung des Hundenamens, der Rasse und des Aktionscodes zählt auch Vollbreitenzeichen und Ziffern jeder Schrift, sodass `+４２０ １２３ ４５６ ７８９` oder `jana＠example.com` ebenfalls aus dem Link herausbleiben. Die Werkzeugschemas sind unverändert.

## 2.13.1 (2026-12-19)

- `prepare_inquiry_form` lässt einen Hundenamen oder eine Rasse, der oder die wie eine Telefonnummer oder eine E-Mail-Adresse aussieht (enthält `@` oder mindestens sechs Ziffern), aus dem `inquiry`-Link heraus und nennt den Pfad in `omitted`, sodass ein solcher Wert niemals im Link mitreist.
- Das obere Ende einer Spanne von `get_price_quote` berücksichtigt auch den Zuschlag für einen Welpen bis 12 Monate, wenn die Läufigkeitsantwort nicht angegeben, `no` oder `male` ist; der Antworttext nennt einen unkastrierten Rüden oder einen Welpen.
- Für die Leistung Meeting listet `fullDays` von `check_availability`, des Teils `availability` von `get_price_quote` und des REST-Verfügbarkeitsendpunkts auch die angefragten Tage, die die Meeting-Regeln ablehnen: Sonntage und Tage vor dem frühesten Meeting-Datum. Die Werkzeugschemas sind unverändert.

## 2.13.0 (2026-12-19)

- Das neue schreibgeschützte Werkzeug `prepare_inquiry_form` gibt einen `inquiry`-Link und die Pfade der Felder in `omitted` zurück. Die Person kann das Formular ausfüllen, ohne dem Assistenten ihre Kontaktdaten zu geben.
- Assistenten müssen vor dem Erfragen von Kontaktdaten die Einwilligung einholen. Ohne eindeutige Einwilligung geben sie der Person den Formularlink. Das Senden über `send_inquiry` verlangt weiterhin eine gesonderte Zustimmung zur Zusammenfassung der Anfrage. Sein Schema ist unverändert.
- Formularlinks können Hundedetails, Übergabezeiten, zusätzliche Aufenthalte und einen Aktionscode enthalten. Das Formular ignoriert Kontaktdaten in der URL. Bestehende Links funktionieren weiterhin.
- `check_availability`, `get_price_quote` und `prepare_inquiry_form` lehnen unbekannte Schlüssel unter Nennung ihres Namens ab, ohne ihre Werte zurückzugeben. Die REST-Endpunkte für Verfügbarkeit und Preisauskunft geben HTTP 400 mit `unknown_parameter` und dem Parameternamen zurück.

## 2.12.0 (2026-12-18)

- `/mcp` bedient neben den bisher bedienten Revisionen (2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05 und 2024-10-07) auch die MCP-Protokollrevision 2026-07-28. Ein Client, der 2026-07-28 anfragt, wird nicht mehr mit 400 abgelehnt und braucht keinen Rückfall auf das ältere `initialize`; ein älterer Client erhält dieselben Antworten wie zuvor.
- Bei 2026-07-28 bietet der Server dieselben vier Werkzeuge mit denselben Schemas, denselben Serverinformationen und denselben Anweisungen an. Die Werkzeugeinträge enthalten kein `execution`, und jedes Ergebnis von `tools/call` ergänzt `resultType: "complete"`.
- `subscriptions/listen` wird mit 404 und `-32601 Method not found` beantwortet: Die Werkzeuge ändern sich während des Serverbetriebs nie, es gibt also nichts zu abonnieren.

## 2.11.0 (2026-12-16)

- `get_price_quote`: Die Anzahlung folgt der neuen Regel des Hotels, die in `deposit.rule` angegeben ist. `deposit.dueDays` ist die Anzahl der Tage, die tatsächlich noch zum Bezahlen blieben, bei einer nahen Anreise kann sie daher kürzer sein. Die Beschreibungen von `deposit` und `depositCzk` in `tools/list` beschreiben noch die vorherige Regel; folgen Sie `deposit.rule`.
- `get_price_quote`: Ist eine `heat`-Antwort `no`, kann der Text ergänzen, dass eine Läufigkeit, die kurz vor dem Aufenthalt endete, nicht im Preis berücksichtigt wird.
- `get_hotel_info`: Der Text nennt den Zuschlag für einen Welpen und die Tage nach einer Läufigkeit, die noch berechnet werden.
- Die Werkzeuge haben kein Feld für einen Welpen oder für eine beendete Läufigkeit. Schreiben Sie solche Angaben in `message` von `send_inquiry`.

## 2.9.0 (2026-12-15)

- Ein abgelehnter Werkzeugaufruf gibt nur den Text und `isError: true` zurück, ohne `structuredContent`. Clients, die `structuredContent` gegen das Ausgabeschema prüfen, melden nicht mehr den Fehler `-32602` statt des Grundes.
- Eine abgelehnte `send_inquiry` nennt im Text jeden ausgebuchten Tag und jede belegte Stunde.

## 2.8.0 (2026-12-12)

- `check_availability`: Die Beschreibung erklärt, dass ein in `fullDays` fehlender Tag Platz hat, andere Regeln ihn aber dennoch ausschließen können.
- `send_inquiry`: Die Feldbeschreibungen sagen, welche Antworten zum Hund jede Leistung benötigt, und dass das Weglassen von `newsletterOptOut` die frühere Wahl der Person beibehält.
- `get_price_quote`: genauere Beschreibungen von `depositCzk` und `depositCzkMax`.

## 2.7.10 (2026-12-12)

- Jedes Werkzeug trägt seinen Titel in `annotations.title`.
- `send_inquiry` hat `destructiveHint: true`, weil eine wiederholte Anfrage in die bestehende zusammengeführt wird und `newsletterOptOut` eine frühere Wahl ändern kann.

## 2.7.9 (2026-12-12)

- `send_inquiry`: Beschreibungen für die Felder der Person und des Hundes, mit den Gewichtsgrenzen der Hundegrößen.

## 2.7.7 (2026-12-11)

- `get_price_quote` gibt die Anzahlung zurück: `deposit` mit seiner Regel sowie `depositCzk` und `depositCzkMax` für jedes Zimmer.

## 2.7.5 (2026-12-11)

- `get_price_quote`: neues `heatSuppliesCzkMax` für Höschen und Binden, `why` mit dem Grund in Worten für jeden Eintrag von `notOffered` und `ask` mit der Frage an die Person für jeden Eintrag von `missing`.
- Die Texte erklären, dass heat (Läufigkeit) eine läufige Hündin bedeutet.

## 2.7.1 (2026-12-11)

- `check_availability` gibt `notOffered` zurück, die Zimmer oder die Leistung, die das Hotel für die angegebenen Daten und Hunde nicht verkauft, und nimmt die Antwort an, ob ein Hund anderen Hunden gegenüber aggressiv ist.
- `get_price_quote`: `czkMax` rechnet eine unbeantwortete Größen- oder Läufigkeitsantwort mit ihrem teuersten Wert; neu `sizeCzkMax`.
- `get_hotel_info` gibt die Größenzuschläge und die Preise für Höschen und Binden für eine läufige Hündin zurück.

## 2.6.10 (2026-12-11)

- Erste öffentliche Version: `get_hotel_info`, `check_availability`, `get_price_quote` und `send_inquiry` über Streamable HTTP, ohne Authentifizierung. JSON-RPC-Batches werden mit Status 400 abgelehnt.
