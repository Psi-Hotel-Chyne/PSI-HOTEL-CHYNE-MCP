# MCP-Werkzeuge

[English](../en/tools.md) · [Česky](../cs/tools.md) · [Slovenčina](../sk/tools.md) · [Polski](../pl/tools.md) · **Deutsch** · [Українська](../uk/tools.md)

[Startseite](README.md) · [Verbindung und Beispiele](connection.md) · [Leitfaden für KI-Agenten](agent-guide.md) · **Werkzeuge** · [Änderungen am Live-Server](server-changelog.md) · [Versionshistorie](release-changelog.md) · [Sicherheit](security.md)



Die Spalten Bedeutung geben die Beschreibungen aus den Schemas wieder, soweit vorhanden.

`check_availability`, `get_price_quote` und `prepare_inquiry_form` lehnen unbekannte Parameter unter Nennung ihres Namens ab, ohne ihre Werte zurückzugeben. Halten Sie personenbezogene Daten aus diesen Werkzeugen und allen Links heraus.

Bevor Sie einen Namen, eine Telefonnummer oder eine E-Mail-Adresse erfragen, holen Sie die Einwilligung ein, diese für diese Anfrage zu verwenden. Ohne ein klares Ja geben Sie der Person den Link aus `prepare_inquiry_form`, damit sie ihre eigenen Kontaktdaten selbst eintragen kann. Mit Einwilligung bitten Sie vor dem Aufruf von `send_inquiry` gesondert um Zustimmung zur fertigen Zusammenfassung. Der Server kann nicht prüfen, ob eine Einwilligung eingeholt wurde. `confirmedByUser` signalisiert nur die Zustimmung zur Anfrage.

## `get_hotel_info`

**Hotelinformationen**

Gibt die Leistungen des Hotels zurück, seine Zimmer mit ihren Preisen pro 24 Stunden in CZK, die Größenklassen für Hunde, die Saisonregel und Zuschläge, Kontaktdaten sowie Links zum Anfrageformular, zur Preisliste und zu den Bedingungen. Nur lesend; es wird nichts reserviert.

Die Annotationen sind `readOnlyHint: true`, `destructiveHint: false` und `openWorldHint: false`.

### Parameter

Dieses Werkzeug akzeptiert ein leeres Objekt.

### Ausgabe

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `name` | string | |
| `address` | string | |
| `phone` | string | |
| `email` | string | |
| `whatsapp` | string | |
| `facebook` | string | |
| `instagram` | string | |
| `currency` | string (`CZK`) | |
| `services` | array of objects | |
| `rooms` | array of objects | |
| `dogSizes` | array of objects | |
| `lengthDiscounts` | array of objects | Stufen des Rabatts für längere Aufenthalte, leer, wenn er nicht gilt. Gilt nicht für VIP und nicht für Saisontage und wird nie mit einem Aktionscode kombiniert. |
| `season` | object | Die Saison reicht von fromMonthDay bis einschließlich toMonthDay, auch über den Jahreswechsel hinweg. |
| `heatSurchargeCzkPerDogPerDay` | number | |
| `intactMaleSurchargeCzkPerDogPerDay` | number | Zuschlag für einen nicht kastrierten Rüden pro Aufenthaltstag in CZK; für eine Hündin gilt er nie. Bei VIP ist er im Preis enthalten, bei der Tagesbetreuung fällt er nicht an. 0 bedeutet, dass es keinen solchen Zuschlag gibt. |
| `puppySurchargeCzkPerDogPerDay` | number | Zuschlag für einen Welpen bis 12 Monate pro Aufenthaltstag in CZK, zusätzlich zum Größenzuschlag und nie zusammen mit dem Zuschlag für einen nicht kastrierten Rüden. Bei VIP ist er im Preis enthalten, bei der Tagesbetreuung fällt er nicht an. 0 bedeutet, dass es keinen solchen Zuschlag gibt. |
| `padCzk` | number | Preis einer Binde für eine läufige Hündin in CZK. |
| `padsPerDayMin` | number | Wenigste Binden, die eine läufige Hündin pro Tag braucht. |
| `padsPerDayMax` | number | Meiste Binden, die eine läufige Hündin pro Tag braucht. |
| `links` | object | |

### Felder in jedem Eintrag von `services[]`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `key` | string (`stay`, `daycare`, `meeting`) | |
| `free` | boolean | |
| `hasRoomTiers` | boolean | True, wenn der Aufenthalt in einer Zimmerkategorie gebucht wird; die Preise stehen unter rooms. |
| `multiDay` | boolean | |
| `bookedByTheHour` | boolean | |
| `priceCzkPerDog` | number or null | Preis pro Hund für eine Leistung ohne Zimmerkategorien; null für einen Aufenthalt und für eine kostenlose Leistung. |
| `soldInSeason` | boolean | False, wenn das Formular diese Leistung in der Saison ablehnt; bei einem Aufenthalt siehe rooms[].soldInSeason. |
| `passes` | array of objects | Vorausbezahlte Mehrfachkarten für einen bestimmten Hund, auf der Website des Hotels, telefonisch oder vor Ort bestellt, nicht über diese Werkzeuge; gültig ab dem Tag der Zahlung. |

### Felder in jedem Eintrag von `services[].passes[]`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `entries` | number | |
| `priceCzk` | number | |
| `validMonths` | number | |

### Felder in jedem Eintrag von `rooms[]`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `key` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) | |
| `name` | string | |
| `priceCzkPer24h` | number | |
| `dogsCovered` | number | Wie viele Hunde eines Haushalts der Preis abdeckt. |
| `walksPerDay` | number | |
| `dailyPhoto` | boolean | |
| `bathFromDays` | integer | Kürzeste Aufenthaltsdauer in berechneten Tagen, ab der ein Bad pro Hund im Zimmerpreis enthalten ist; fehlt, wenn Bäder separat bezahlt werden. |
| `lengthDiscount` | boolean | Ob der Rabatt für längere Aufenthalte für dieses Zimmer gilt. |
| `takesPromo` | boolean | Ob ein Aktionscode einen Aufenthalt in diesem Zimmer vergünstigen kann. |
| `allInclusive` | boolean | True, wenn das Zimmer alle Zuschläge enthält. Zusätzliche Spaziergänge über walksPerDay hinaus werden weiterhin separat berechnet. |
| `wholeHouse` | boolean | True, wenn die Buchung das ganze Haus für ihre Tage belegt. |
| `soldInSeason` | boolean | |

### Felder in jedem Eintrag von `dogSizes[]`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `key` | string (`small`, `medium`, `large`, `giant`) | |
| `fromKg` | number | Die Größe beginnt oberhalb dieses Gewichts. |
| `toKg` | number or null | Die Größe endet bei diesem Gewicht, einschließlich; null bedeutet keine Obergrenze. |
| `surchargeCzkPerDogPerDay` | number | Größenzuschlag pro Hund und Tag in CZK. |
| `heatPantiesCzkPerStay` | number | Höschen für eine läufige Hündin dieser Größe, einmal pro Aufenthalt berechnet, in CZK. |
| `bathCzkPerStay` | number | Ein Bad für einen Hund dieser Größe (Shampoo, Trocknen und Bürsten, kein Scheren), einmal pro Aufenthalt in CZK berechnet, wenn es nicht enthalten ist. |

### Felder in jedem Eintrag von `lengthDiscounts[]`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `fromDays` | integer | Mindestzahl ununterbrochener berechneter Tage für diesen Rabatt. |
| `percent` | number | Prozentualer Rabatt auf den ganzen Aufenthalt. |

### Felder in `season`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `fromMonthDay` | string | |
| `toMonthDay` | string | |
| `surchargeCzkPerDogPerDay` | number | |

### Felder in `links`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `inquiryForm` | string | |
| `priceList` | string | |
| `terms` | string | |
| `privacy` | string | |
| `openapi` | string | |
| `llmsTxt` | string | |

## `check_availability`

**Verfügbarkeit prüfen**

Gibt an, welche Tage eines Zeitraums für eine Leistung ausgebucht oder geschlossen sind. fullDays listet geschlossene und ausgebuchte Tage: ein Tag, der darin fehlt, ist offen und hat Platz, doch die Regeln unten können ihn dennoch ausschließen. occupancy ist eine grobe Stufe (low, medium oder high) oder null. Bei der Tagesbetreuung und beim einstündigen Meeting wird nur der erste Tag des Zeitraums geprüft, fragen Sie daher immer nach einem einzelnen Tag. Bei einem Meeting nennt fullDays ihn auch dann, wenn die Regeln des Meetings ihn nicht zulassen, und takenHours listet seine belegten Startstunden. Ein Meeting braucht einen Tag, der morgen oder später liegt und kein Sonntag ist, sowie eine Startstunde von 10:00 bis 18:00, die nicht in takenHours steht. notOffered listet die Zimmer oder die ganze Leistung, die das Hotel für diese Daten, diese Anzahl Hunde oder einen anderen Hunden gegenüber aggressiven Hund nicht verkauft; bieten Sie diese niemals an, auch nicht an Tagen, die in fullDays fehlen. Die Antwort enthält einen Link zum vorausgefüllten unverbindlichen Anfrageformular. Nur lesend; es wird nichts reserviert.

Die Annotationen sind `readOnlyHint: true`, `destructiveHint: false` und `openWorldHint: false`.

### Parameter

| Parameter | Typ | Erforderlich | Zulässige Werte | Bedeutung |
| --- | --- | --- | --- | --- |
| `service` | string | Nein | `stay`, `daycare`, `meeting` | Leistung; fehlt sie, gilt stay. |
| `variant` | string | Nein | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Zimmervariante. |
| `from` | string | Ja | | Erster Tag, YYYY-MM-DD. |
| `to` | string | Ja | | Letzter Tag, YYYY-MM-DD. |
| `dogs` | integer | Nein | | Anzahl der Hunde; fehlt sie, gilt einer. |
| `sizes` | array of strings | Nein | Jeder Eintrag ist `small`, `medium`, `large`, `giant` oder `""`. | Größe jedes Hundes, in der Reihenfolge; ein leerer Eintrag bedeutet unbekannt. |
| `bite` | array of strings | Nein | Jeder Eintrag ist `no`, `yes` oder `""`. | Ob jeder Hund jemals anderen Hunden gegenüber aggressiv war, in der Reihenfolge, wie die Person es angegeben hat; ein leerer Eintrag bedeutet unbeantwortet. Bei 1 bis 2 Hunden macht yes einen Aufenthalt nur als VIP möglich. Bei mehr als 2 Hunden wird diese Antwort ignoriert; besprechen Sie die Details telefonisch mit dem Hotel. |

### Ausgabe

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `fullDays` | array of strings | Daten, die ausgebucht oder geschlossen sind, YYYY-MM-DD; bei der Tagesbetreuung und einem Meeting wird nur der erste Tag der Anfrage geprüft, und ein Meetingtag wird auch dann genannt, wenn dessen Regeln ihn nicht zulassen. |
| `occupancy` | string (`low`, `medium`, `high`) or null | Ungefähre Auslastungsstufe oder null, wenn nicht verfügbar. |
| `takenHours` | array of strings | Belegte Meeting-Startstunden, HH:MM. |
| `notOffered` | array of objects | Zimmer oder die ganze Leistung, die das Hotel für diese Daten, diese Anzahl Hunde oder einen anderen Hunden gegenüber aggressiven Hund nicht verkauft, jeweils mit dem Grund. |
| `inquiry` | string | Link zum vorausgefüllten Anfrageformular, wenn verfügbar. |

### Felder in jedem Eintrag von `notOffered[]`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Abgelehnter Zimmer-Schlüssel oder null, wenn die ganze Leistung nicht verfügbar ist. |
| `reason` | string (`season_variant`, `variant_dogs`, `season_service`, `vip_only`) | Code, der erklärt, warum das Angebot nicht verfügbar ist. |
| `term` | integer | Position des abgelehnten Zeitraums in der Liste der Zeiträume, 1 = der erste; nur bei einer Anfrage für mehrere Zeiträume. |

## `get_price_quote`

**Unverbindliche Preisauskunft einholen**

Gibt einen Richtpreis je angebotenem Zimmer oder für eine Leistung ohne Zimmer (eine Spanne von czk bis czkMax) für Daten, eine Anzahl Hunde und, wenn bekannt, die Größe, die Läufigkeitsantwort und die Antwort zur Aggressivität gegenüber Hunden jedes Hundes, zusammen mit der Verfügbarkeit derselben Daten. Fragen Sie die Person nach Größen und Läufigkeitsantworten; die Liste missing sagt, was noch unbeantwortet ist. Der Preis ist ein Richtwert, und das Hotel bestätigt den endgültigen Preis. Nur lesend; es wird nichts reserviert. heat (Läufigkeit) bedeutet eine läufige Hündin (Östrus, tschechisch: hárání), niemals das Wetter.

Die Annotationen sind `readOnlyHint: true`, `destructiveHint: false` und `openWorldHint: false`.

### Parameter

| Parameter | Typ | Erforderlich | Zulässige Werte | Bedeutung |
| --- | --- | --- | --- | --- |
| `service` | string | Nein | `stay`, `daycare`, `meeting` | Leistung; fehlt sie, gilt stay. |
| `variant` | string | Nein | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Zimmervariante. |
| `from` | string | Ja | | Erster Tag, YYYY-MM-DD. |
| `to` | string | Ja | | Letzter Tag, YYYY-MM-DD. |
| `dogs` | integer | Nein | | Anzahl der Hunde; fehlt sie, gilt einer. |
| `sizes` | array of strings | Nein | Jeder Eintrag ist `small`, `medium`, `large`, `giant` oder `""`. | Größe jedes Hundes, in der Reihenfolge; ein leerer Eintrag bedeutet unbekannt. |
| `bite` | array of strings | Nein | Jeder Eintrag ist `no`, `yes` oder `""`. | Ob jeder Hund jemals anderen Hunden gegenüber aggressiv war, in der Reihenfolge, wie die Person es angegeben hat; ein leerer Eintrag bedeutet unbeantwortet. Bei 1 bis 2 Hunden macht yes einen Aufenthalt nur als VIP möglich. Bei mehr als 2 Hunden wird diese Antwort ignoriert; besprechen Sie die Details telefonisch mit dem Hotel. |
| `heat` | array of strings | Nein | Jeder Eintrag ist `now`, `soon`, `no`, `male`, `unknown` oder `""`. | Läufigkeitsantwort jedes Hundes, in der Reihenfolge; ein leerer Eintrag bedeutet unbeantwortet. heat (Läufigkeit) bedeutet eine läufige Hündin (Östrus, tschechisch: hárání), niemals das Wetter. |

### Ausgabe

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `service` | string (`stay`, `daycare`, `meeting`) | Angeforderte Leistung. |
| `from` | string | Erstes Datum, YYYY-MM-DD. |
| `to` | string | Letztes Datum, YYYY-MM-DD. |
| `dogs` | number | Anzahl der Hunde in der Anfrage. |
| `currency` | string (`CZK`) | Währung der Preise. |
| `indicative` | boolean (`true`) | Die Preisauskunft ist ein Richtwert und reserviert nichts. |
| `quotes` | array of objects | Richtpreise für angebotene Zimmer oder die Leistung. |
| `notOffered` | array of objects | Zimmer oder die ganze Leistung, die das Hotel für diese Daten, diese Anzahl Hunde oder einen anderen Hunden gegenüber aggressiven Hund nicht verkauft, jeweils mit dem Grund. Jeder Eintrag enthält why, den Grund in Worten; reason ist sein Code. |
| `missing` | array of objects | Hunde, deren Größe oder Läufigkeitsantwort nicht angegeben wurde. Ihre unbeantworteten Angaben zählen in czk als die günstigste und in czkMax als die teuerste Variante; fragen Sie die Person und fragen Sie erneut nach einer verlässlicheren Spanne. Jeder Eintrag enthält ask, die Frage, die Sie der Person stellen sollen. |
| `deposit` | object or null | Anzahlung für einen Aufenthalt, wenn die Anfrage heute gesendet und bestätigt wird. Hat mindestens ein Zimmer einen Preis, bedeutet null, dass keine Anzahlung verlangt wird. Ausnahme ist eine Ankunft genau 3 Tage nach heute: Dann wird eine Anzahlung verlangt, wenn die vereinbarte Ankunftszeit mehr als 72 Stunden nach dem Absenden der Anfrage liegt. Hat kein Zimmer einen Preis, sagt null nichts über die Anzahlung aus. Folgen Sie deposit.rule und den [aktuellen Bedingungen](https://psihotelchyne.cz/podminky-pobytu). |
| `availability` | object | Verfügbarkeit für dieselben Daten. |
| `inquiry` | string or null | Link zum vorausgefüllten Anfrageformular oder null, wenn nicht verfügbar. |

### Felder in jedem Eintrag von `quotes[]`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Zimmer-Schlüssel oder null für eine Leistung ohne Zimmer. |
| `depositCzk` | number or null | Niedrigste Richtanzahlung in CZK für dieses Zimmer, wenn die Anfrage heute gesendet und bestätigt wird. Verwenden Sie den zurückgegebenen Betrag und deposit.rule. Null, wenn keine Anzahlung verlangt wird. |
| `depositCzkMax` | number or null | Höchste Richtanzahlung in CZK für dieses Zimmer, wenn die Anfrage heute gesendet und bestätigt wird. Verwenden Sie den zurückgegebenen Betrag. Berechnen Sie sie nicht aus czkMax. Zuschläge für einen unkastrierten Rüden und für einen Welpen sind darin nicht enthalten und erhöhen die tatsächliche Anzahlung. Null, wenn keine Anzahlung verlangt wird. |
| `czk` | number | Niedrigster Richtpreis des gesamten Aufenthalts in CZK. Eine unbeantwortete Größen- oder Läufigkeitsantwort zählt als die günstigste Variante. Der Preis ist eine Spanne von czk bis czkMax; das Hotel bestätigt den endgültigen Preis. |
| `czkMax` | number | Höchster Richtpreis des gesamten Aufenthalts in CZK. Eine unbeantwortete Größen- oder Läufigkeitsantwort zählt als die teuerste Variante. Er kann auch einen Zuschlag für einen unkastrierten Rüden oder einen Welpen enthalten, nach dem diese Frage nicht fragt, und daher höher als czk sein, auch wenn missing leer ist. Gleich czk, wenn range false ist. |
| `range` | boolean | Ob der Höchstpreis den Mindestpreis übersteigt. |
| `days` | number | Anzahl der berechneten Tage. |
| `unitCzk` | number | Grundpreis in CZK pro Tag: pro berechnetem Zimmer bei einem Aufenthalt (ein Zimmer kann mehr als einen Hund abdecken), pro Hund bei der Tagesbetreuung und null bei einem kostenlosen Meeting. |
| `seasonCzk` | number | Saisonzuschlag, im Mindestpreis in CZK enthalten. |
| `sizeCzk` | number | Größenzuschlag, im Mindestpreis in CZK enthalten. |
| `sizeCzkMax` | number | Größenzuschlag, in czkMax enthalten. Eine unbeantwortete Größe zählt als die teuerste Variante. |
| `heatCzkMax` | number | Läufigkeitszuschlag, in czkMax enthalten. heat (Läufigkeit) bedeutet eine läufige Hündin (Östrus, tschechisch: hárání), niemals das Wetter. Höschen und Binden gehören nicht dazu; sie stehen in heatSuppliesCzkMax. |
| `heatSuppliesCzkMax` | number | Höschen und Binden für eine läufige Hündin, in czkMax enthalten und nicht Teil von heatCzkMax. |
| `lengthDiscountPercent` | number | Prozentsatz des Rabatts für längere Aufenthalte, der im Angebot bereits berücksichtigt ist, oder null, wenn keiner gilt. |
| `lengthDiscountCzk` | number | Rabatt für längere Aufenthalte in CZK, vom Mindestpreis czk bereits abgezogen, oder null ohne Rabatt. |
| `bathIncluded` | boolean | Ob bei dieser Aufenthaltsdauer ein Bad pro Hund im Zimmerpreis enthalten ist; ein bezahltes Bad ist im Angebot nicht enthalten. |
| `allInclusive` | boolean | Ob das gewählte Zimmer all-inclusive ist. |

### Felder in jedem Eintrag von `notOffered[]`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Abgelehnter Zimmer-Schlüssel oder null, wenn die ganze Leistung nicht verfügbar ist. |
| `reason` | string (`season_variant`, `variant_dogs`, `season_service`, `vip_only`) | Code, der erklärt, warum das Angebot nicht verfügbar ist. |
| `term` | integer | Position des abgelehnten Zeitraums in der Liste der Zeiträume, 1 = der erste; nur bei einer Anfrage für mehrere Zeiträume. |
| `why` | string | Der Grund in Worten; reason ist sein Code. |

### Felder in jedem Eintrag von `missing[]`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `dog` | number | Position des Hundes, beginnend bei 1. |
| `field` | string (`size`, `heat`) | Unbeantwortetes Feld. |
| `ask` | string | Die Frage, die Sie der Person stellen sollen, um diese Antwort zu erhalten. |

### Felder in `deposit`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `percent` | number | Prozentsatz der Anzahlung. |
| `dueDays` | number | Tatsächliche Anzahl der Tage, die nach der Anforderung der Anzahlung zum Bezahlen bleiben. Die Zahlungsfrist kann kürzer sein, wenn die Anreise nahe ist. |
| `rule` | string | Regeln für Anzahlung und Stornierung. |

### Felder in `availability`

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `fullDays` | array of strings | Daten, die ausgebucht oder geschlossen sind, YYYY-MM-DD; bei der Tagesbetreuung und einem Meeting wird nur der erste Tag der Anfrage geprüft, und ein Meetingtag wird auch dann genannt, wenn dessen Regeln ihn nicht zulassen. |
| `occupancy` | string (`low`, `medium`, `high`) or null | Ungefähre Auslastungsstufe oder null, wenn nicht verfügbar. |
| `takenHours` | array of strings | Belegte Meeting-Startstunden, HH:MM. |
| `notOffered` | array of objects | Zimmer oder die ganze Leistung, die das Hotel für diese Daten, diese Anzahl Hunde oder einen anderen Hunden gegenüber aggressiven Hund nicht verkauft, jeweils mit dem Grund. |

## `prepare_inquiry_form`

**Ein Anfrageformular vorbereiten**

Erstellt einen Link zum Hotelformular nur aus Aufenthaltsdetails. Fügen Sie niemals die Kontaktdaten der Person ein. Geben Sie der Person den zurückgegebenen Link unverändert weiter und weisen Sie auf etwaige ausgelassene Felder hin. Sie trägt ihre Kontaktdaten selbst ein und sendet das Formular selbst ab. Nur lesend. Es wird nichts gesendet oder reserviert.

Die Annotationen sind `readOnlyHint: true`, `destructiveHint: false` und `openWorldHint: false`.

Verwenden Sie dieses Werkzeug, wenn die Person die Anfrage selbst absenden möchte oder nicht eindeutig zugestimmt hat, Kontaktdaten weiterzugeben. Stellen Sie jeweils eine Frage und bieten Sie die verfügbaren Möglichkeiten an. Überspringen Sie alles, was bereits beantwortet ist. Fragen Sie nur nach Uhrzeiten, zusätzlichen Aufenthalten und einem Aktionscode, wenn dies gewünscht wird.

Der Link enthält die angegebenen Hundedetails und den Aktionscode in seiner URL. Behandeln Sie ihn vertraulich. Die Person kann weitere Daten und das Enddatum einer Läufigkeit direkt im Formular ergänzen. Diese Felder liegen außerhalb des Eingabeschemas des Werkzeugs. Das Formular prüft die Verfügbarkeit beim Öffnen. Das Hotel prüft die Aktion, wenn die Anfrage gesendet wird.

### Parameter

| Parameter | Typ | Erforderlich | Zulässige Werte | Bedeutung |
| --- | --- | --- | --- | --- |
| `service` | string | Nein | `stay`, `daycare`, `meeting` | Fehlt sie, gilt ein Aufenthalt, für den variant erforderlich ist. |
| `from` | string | Ja | Bis zu 4000 Zeichen | Erster Tag, YYYY-MM-DD. |
| `to` | string | Nein | Bis zu 4000 Zeichen | Letzter Tag, YYYY-MM-DD. Fehlt bei einem einzelnen Tag. |
| `variant` | string | Nein | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Erforderlicher Zimmer-Schlüssel für einen Aufenthalt; wählen Sie vip, wenn bei 1 bis 2 Hunden ein Hund anderen Hunden gegenüber aggressiv ist. Bei anderen Leistungen weglassen. |
| `dogCount` | integer or string | Ja | Ganzzahl von 0 bis 4 oder die Zeichenkette `more`. | Ganzzahl von 0 bis 4, abhängig von den Regeln der Leistung; 0 gilt für ein Meeting. "more" bedeutet mehr als 2 Hunde. Bei mehr als 2 Hunden werden Hundedatensätze ignoriert und die Details telefonisch mit dem Hotel geklärt. |
| `dogs` | array of objects | Ja | Bis zu 4 Einträge | Hundedatensätze in der Reihenfolge, von null bis 4. Datensätze werden nur bei 1 bis 2 Hunden gelesen; bei mehr als 2, einschließlich "more", werden sie ignoriert und die Details telefonisch mit dem Hotel geklärt. |
| `arrivalTime` | string | Nein | Bis zu 4000 Zeichen | Bringzeit als volle Stunde von 08:00 bis 20:00 oder leer, wenn später vereinbart. Erforderlich für die Tagesbetreuung; für ein Meeting verwenden Sie eine Startstunde von 10:00 bis 18:00. |
| `departureTime` | string | Nein | Bis zu 4000 Zeichen | Abholzeit als volle Stunde von 08:00 bis 20:00 oder leer, wenn später vereinbart. Erforderlich für die Tagesbetreuung und strikt nach der Ankunft; für ein Meeting leer lassen. |
| `language` | string | Nein | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | Sprache der Anfrage; standardmäßig die Standardsprache der Website. |
| `promoCode` | string | Nein | Bis zu 80 Zeichen | Optionaler Aktionscode, den die Person angegeben hat. |

### Felder in jedem Eintrag von `dogs[]`

| Parameter | Typ | Erforderlich | Zulässige Werte | Bedeutung |
| --- | --- | --- | --- | --- |
| `name` | string | Ja | Bis zu 60 Zeichen | Name des Hundes. |
| `breed` | string | Ja | Bis zu 80 Zeichen | Rasse des Hundes, wie die Person sie angegeben hat. |
| `size` | string | Nein | `small`, `medium`, `large`, `giant` | Größe nach Gewicht, nicht nach Rasse: small: bis einschließlich 10 kg; medium: über 10 kg und bis einschließlich 20 kg; large: über 20 kg und bis einschließlich 30 kg; giant: über 30 kg. Erforderlich für einen Aufenthalt mit 1 bis 2 Hunden, es sei denn, die Rasse bestimmt die Größe; ein Mischling oder eine Rasse, deren Standard eine Größenstufe überschreitet, tut das nicht, fragen Sie daher im Zweifel nach dem Gewicht und senden Sie die Größe. Eine Größe unterhalb des Rassestandards gilt als fehlend. Für die Tagesbetreuung oder ein Meeting nicht erforderlich. |
| `sex` | string | Nein | `male`, `female` | Geschlecht des Hundes. Ein Rüde wird bei der Preisberechnung wie heat: male behandelt. |
| `neutered` | string | Nein | `no`, `yes` | Ist dieser Rüde kastriert? Wird nur mit dem Geschlecht male gelesen; das Formular fragt nur bei einem Aufenthalt danach. Ein nicht kastrierter Rüde kann pro Aufenthaltstag mehr kosten, fragen Sie daher die Person und raten Sie nie. |
| `heat` | string | Nein | `now`, `soon`, `no`, `male`, `unknown` | Läufigkeit der Hündin: now bedeutet jetzt läufig, soon bedeutet möglicherweise während des Aufenthalts, no bedeutet nicht läufig, male bedeutet ein Rüde, unknown bedeutet, dass die Person es nicht weiß. |
| `bite` | string | Nein | `no`, `yes` | War der Hund jemals anderen Hunden gegenüber aggressiv? Erforderlich für einen Aufenthalt und für die Tagesbetreuung mit 1 bis 2 Hunden; optional für ein Meeting. Bei 1 bis 2 Hunden macht yes einen Aufenthalt nur als VIP möglich. Bei mehr als 2 Hunden wird diese Antwort ignoriert; besprechen Sie die Details telefonisch mit dem Hotel. |
| `biteDog` | string | Nein | `no`, `yes` | Hat der Hund jemals den Hund einer anderen Person gebissen? Wird nur gefragt, wenn bite yes ist; dann erforderlich für einen Aufenthalt und für die Tagesbetreuung mit 1 bis 2 Hunden. |
| `bath` | string | Nein | `no`, `yes` | Optionales Bad für diesen Hund während eines Aufenthalts (Shampoo, Trocknen und Bürsten, kein Scheren; einmal pro Aufenthalt, kostenlos in Varianten und Aufenthaltslängen, die es enthalten, sonst nach Größe berechnet). Nur für einen Aufenthalt mit 1 bis 2 Hunden; bei der Tagesbetreuung wird es telefonisch vereinbart und diese Antwort ignoriert. Nie raten; fragen Sie die Person. |

### Ausgabe

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `inquiry` | string | Link zum Hotelformular mit den übernommenen Aufenthaltsdetails. Es wurde nichts gesendet. |
| `omitted` | array of strings | Pfade der angegebenen Felder, die der Formularlink nicht übernehmen konnte. Prüfen Sie diese im Formular. |

Der Link öffnet das Formular in der mit `language` angegebenen Sprache, sonst auf Tschechisch. Hundepfade verwenden nullbasierte Indizes, etwa `dogs[0].biteDog`.

## `send_inquiry`

**Eine unverbindliche Anfrage senden**

Sendet eine unverbindliche Anfrage an das Hotel für die Person, für die Sie handeln. Es ist keine Buchung und reserviert nichts; das Hotel antwortet per Telefon oder E-Mail. Rufen Sie das Werkzeug erst auf, nachdem die Person eine Zusammenfassung der Anfrage genehmigt hat, und setzen Sie confirmedByUser nur dann auf true. Telefonnummer und E-Mail-Adresse der Person sind erforderlich. Die Feldbeschreibungen sagen, welche Antworten zum Hund jede Leistung benötigt; eine Ablehnung nennt alle, die noch fehlen. Antworten zu Temperament, Beißen und Läufigkeit müssen von der Person stammen. Fragen Sie, ob sie die Newsletter-E-Mails des Hotels wünscht, und setzen Sie newsletterOptOut auf true, wenn nicht. Eine Ablehnung ist ein Fehler, der die zu korrigierenden Felder oder die Wartezeit nennt.

**Rufen Sie `send_inquiry` nicht zum Testen auf. Es sendet eine echte Anfrage an das Hotel.**

Die Annotationen sind `readOnlyHint: false`, `destructiveHint: true` und `openWorldHint: false`. Das Werkzeug ist als destruktiv gekennzeichnet, weil eine wiederholte Anfrage in die bestehende Anfrage des Hotels zusammengeführt wird und `newsletterOptOut` die Newsletter-Einstellung eines bestehenden Kunden ändert.

### Parameter

| Parameter | Typ | Erforderlich | Zulässige Werte | Bedeutung |
| --- | --- | --- | --- | --- |
| `confirmedByUser` | boolean | Ja | `true` | Muss true sein: Die Person hat darum gebeten, diese Anfrage zu senden, und hat ihren Inhalt genehmigt. |
| `name` | string | Ja | Bis zu 120 Zeichen | Name der Person, die die Anfrage stellt. |
| `phone` | string | Ja | Bis zu 40 Zeichen | Telefonnummer der Person für die Antwort des Hotels. |
| `email` | string | Ja | Bis zu 160 Zeichen | E-Mail-Adresse der Person für die Antwort des Hotels: eine gültige Adresse mit höchstens 160 Zeichen. |
| `service` | string | Nein | `stay`, `daycare`, `meeting` | Fehlt sie, gilt ein Aufenthalt, für den variant erforderlich ist. |
| `from` | string | Ja | Bis zu 4000 Zeichen | Erster Tag, YYYY-MM-DD. |
| `to` | string | Nein | Bis zu 4000 Zeichen | Letzter Tag, YYYY-MM-DD. Fehlt bei einem einzelnen Tag. |
| `variant` | string | Nein | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Erforderlicher Zimmer-Schlüssel für einen Aufenthalt; wählen Sie vip, wenn bei 1 bis 2 Hunden ein Hund anderen Hunden gegenüber aggressiv ist. Bei anderen Leistungen weglassen. |
| `dogCount` | integer or string | Ja | Ganzzahl von 0 bis 4 oder die Zeichenkette `more`. | Ganzzahl von 0 bis 4, abhängig von den Regeln der Leistung; 0 gilt für ein Meeting. "more" bedeutet mehr als 2 Hunde. Bei mehr als 2 Hunden werden Hundedatensätze ignoriert und die Details telefonisch mit dem Hotel geklärt. |
| `dogs` | array of objects | Ja | Bis zu 4 Einträge | Hundedatensätze in der Reihenfolge, von null bis 4. Datensätze werden nur bei 1 bis 2 Hunden gelesen; bei mehr als 2, einschließlich "more", werden sie ignoriert und die Details telefonisch mit dem Hotel geklärt. |
| `arrivalTime` | string | Nein | Bis zu 4000 Zeichen | Bringzeit als volle Stunde von 08:00 bis 20:00 oder leer, wenn später vereinbart. Erforderlich für die Tagesbetreuung; für ein Meeting verwenden Sie eine Startstunde von 10:00 bis 18:00. |
| `departureTime` | string | Nein | Bis zu 4000 Zeichen | Abholzeit als volle Stunde von 08:00 bis 20:00 oder leer, wenn später vereinbart. Erforderlich für die Tagesbetreuung und strikt nach der Ankunft; für ein Meeting leer lassen. |
| `message` | string | Nein | Bis zu 2000 Zeichen | Optionale Nachricht an das Hotel, bis zu 2000 Zeichen. |
| `language` | string | Nein | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | Sprache der Anfrage; standardmäßig die Standardsprache der Website. |
| `promoCode` | string | Nein | Bis zu 80 Zeichen | Optionaler Aktionscode, den die Person angegeben hat. |
| `newsletterOptOut` | boolean | Nein | `true`, `false` | True meldet die Person von den Newsletter-E-Mails des Hotels ab. False oder Weglassen übermittelt keine Wahl, sodass die frühere Wahl der Person bestehen bleibt: Wer sich zuvor abgemeldet hat, bleibt abgemeldet. |

### Felder in jedem Eintrag von `dogs[]`

| Parameter | Typ | Erforderlich | Zulässige Werte | Bedeutung |
| --- | --- | --- | --- | --- |
| `name` | string | Ja | Bis zu 60 Zeichen | Name des Hundes. |
| `breed` | string | Ja | Bis zu 80 Zeichen | Rasse des Hundes, wie die Person sie angegeben hat. |
| `size` | string | Nein | `small`, `medium`, `large`, `giant` | Größe nach Gewicht, nicht nach Rasse: small: bis einschließlich 10 kg; medium: über 10 kg und bis einschließlich 20 kg; large: über 20 kg und bis einschließlich 30 kg; giant: über 30 kg. Erforderlich für einen Aufenthalt mit 1 bis 2 Hunden, es sei denn, die Rasse bestimmt die Größe; ein Mischling oder eine Rasse, deren Standard eine Größenstufe überschreitet, tut das nicht, fragen Sie daher im Zweifel nach dem Gewicht und senden Sie die Größe. Eine Größe unterhalb des Rassestandards gilt als fehlend. Für die Tagesbetreuung oder ein Meeting nicht erforderlich. |
| `sex` | string | Nein | `male`, `female` | Geschlecht des Hundes. Ein Rüde wird bei der Preisberechnung wie heat: male behandelt. |
| `neutered` | string | Nein | `no`, `yes` | Ist dieser Rüde kastriert? Wird nur mit dem Geschlecht male gelesen; das Formular fragt nur bei einem Aufenthalt danach. Ein nicht kastrierter Rüde kann pro Aufenthaltstag mehr kosten, fragen Sie daher die Person und raten Sie nie. |
| `heat` | string | Nein | `now`, `soon`, `no`, `male`, `unknown` | Läufigkeit der Hündin: now bedeutet jetzt läufig, soon bedeutet möglicherweise während des Aufenthalts, no bedeutet nicht läufig, male bedeutet ein Rüde, unknown bedeutet, dass die Person es nicht weiß. |
| `bite` | string | Nein | `no`, `yes` | War der Hund jemals anderen Hunden gegenüber aggressiv? Erforderlich für einen Aufenthalt und für die Tagesbetreuung mit 1 bis 2 Hunden; optional für ein Meeting. Bei 1 bis 2 Hunden macht yes einen Aufenthalt nur als VIP möglich. Bei mehr als 2 Hunden wird diese Antwort ignoriert; besprechen Sie die Details telefonisch mit dem Hotel. |
| `biteDog` | string | Nein | `no`, `yes` | Hat der Hund jemals den Hund einer anderen Person gebissen? Wird nur gefragt, wenn bite yes ist; dann erforderlich für einen Aufenthalt und für die Tagesbetreuung mit 1 bis 2 Hunden. |
| `bath` | string | Nein | `no`, `yes` | Optionales Bad für diesen Hund während eines Aufenthalts (Shampoo, Trocknen und Bürsten, kein Scheren; einmal pro Aufenthalt, kostenlos in Varianten und Aufenthaltslängen, die es enthalten, sonst nach Größe berechnet). Nur für einen Aufenthalt mit 1 bis 2 Hunden; bei der Tagesbetreuung wird es telefonisch vereinbart und diese Antwort ignoriert. Nie raten; fragen Sie die Person. |

### Ausgabe

| Feld | Typ | Bedeutung |
| --- | --- | --- |
| `inquiryNumber` | number or null | Neue Anfragenummer; bei einer Wiederholung die frühere Anfragenummer; null, wenn im Ausweichspeicher gespeichert. |
| `repeated` | boolean | True, wenn die Anfrage als Wiederholung erkannt wurde. |
| `promo` | string (`applied`, `not_applied`, `not_requested`) | Ergebnis der Aktion: applied, not_applied oder not_requested, wenn kein Code verarbeitet wurde, auch bei wiederholten Anfragen. |
