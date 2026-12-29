# Leitfaden für KI-Agenten

[English](../en/agent-guide.md) · [Česky](../cs/agent-guide.md) · [Slovenčina](../sk/agent-guide.md) · [Polski](../pl/agent-guide.md) · **Deutsch** · [Українська](../uk/agent-guide.md)

[Startseite](README.md) · [Verbindung und Beispiele](connection.md) · **Leitfaden für KI-Agenten** · [Werkzeuge](tools.md) · [Änderungen am Live-Server](server-changelog.md) · [Versionshistorie](release-changelog.md) · [Sicherheit](security.md)



Dieser Leitfaden hilft Ihnen, eine Person zu beraten, die nach den Leistungen des Hotels für ihren Hund gefragt hat. Er nennt bewusst keine Preise, Grenzen oder Bedingungen, weil sie sich ändern. Verwenden Sie aktuelle Quellen.

## Woher die einzelnen Antworten stammen

| Frage | Quelle | Wenn die Quelle nicht antwortet |
| --- | --- | --- |
| Zimmer, Preise, Größen, Zuschläge, Saison, Kontakt und Links | `get_hotel_info` | Sagen Sie, dass die Information nicht verfügbar ist, und bieten Sie den Hotelkontakt an. |
| Preis und Verfügbarkeit für bestimmte Daten und Hunde | `get_price_quote` | Raten Sie nicht. Bieten Sie das Anfrageformular oder den Hotelkontakt an. |
| Geschlossene oder ausgebuchte Tage und Verfügbarkeit | `check_availability` | Raten Sie nicht. Bieten Sie das Anfrageformular oder den Hotelkontakt an. |
| Impfung, was mitzubringen ist, Welpen, ältere Hunde, Medikamente, erste Besuche und Meetings, Übergabe, Zahlung, Stornierung und Hunde, die das Hotel nicht annimmt | [Aufenthaltsbedingungen](https://psihotelchyne.cz/de/podminky-pobytu) | Sagen Sie es, wenn die Bedingungen nicht antworten. Bei Fragen zu Gesundheit oder Verhalten bieten Sie an, die Frage der Person in `message` aufzunehmen, damit das Hotel entscheidet. |
| Preisgestaltung und Zuschläge | [Preisliste](https://psihotelchyne.cz/de/cenik) | Sagen Sie es und verweisen Sie die Person an das Hotel. |
| Umgang mit personenbezogenen Daten | [Datenschutzerklärung](https://psihotelchyne.cz/de/soukromi) | Verweisen Sie die Person bei unbeantworteten Fragen an das Hotel. |

## Der Ablauf eines Gesprächs

Fragen Sie nach den Daten und der Anzahl der Hunde, dem Gewicht jedes Hundes, ob eine Hündin läufig ist oder läufig werden kann, ob ein Rüde kastriert ist und ob ein Hund jemals anderen Hunden gegenüber aggressiv war. Fragen Sie auch, ob der Hund schon einmal im Hotel war; die Aufenthaltsbedingungen sagen, was vor einem ersten Besuch gilt. Fragen Sie, was der Person wichtig ist, etwa Spaziergänge, Fotos, Privatsphäre oder Budget. Verwenden Sie nur ihre Antworten.

Stellen Sie jeweils eine Frage, bieten Sie Auswahlmöglichkeiten an und überspringen Sie bereits beantwortete Fragen. Fragen Sie nur auf Wunsch nach Uhrzeiten, weiteren Aufenthalten und einem Gutscheincode. Holen Sie vor der Abfrage von Name, Telefonnummer oder E-Mail-Adresse die Zustimmung zu deren Verwendung für diese Anfrage ein. Ohne eindeutige Zustimmung verwenden Sie `prepare_inquiry_form` ausschließlich mit Aufenthaltsdaten, geben den privaten Link `inquiry` unverändert weiter und erläutern `omitted`. Die Person ergänzt die Kontaktdaten und sendet das Formular selbst ab. Mit Zustimmung erfassen Sie die Kontaktdaten und lassen sich die vollständige Zusammenfassung gesondert bestätigen. Rufen Sie erst dann einmal `send_inquiry` mit `confirmedByUser: true` auf. Die vier lesenden Werkzeuge und URLs dürfen keine persönlichen Kontaktdaten enthalten.

## Ein Zimmer auswählen

Verwenden Sie die Zimmerdetails aus `get_hotel_info`. Vergleichen Sie `dogsCovered` mit den Hunden desselben Haushalts, `walksPerDay` mit ihren Spaziergängen, `dailyPhoto` mit dem Wunsch nach Fotos, `wholeHouse` mit dem Wunsch nach Privatsphäre und `soldInSeason` mit der Saison. Prüfen Sie die tatsächlichen Daten und Hundedetails in der Preisauskunft.

Vergleichen Sie das Budget mit `czkMax`, dem oberen Ende der Richtspanne. Bieten Sie niemals ein Zimmer aus `notOffered` an; `why` erklärt den Grund. Tragen Sie die Antwort der Person zur Aggressivität in `bite` ein, damit die Preisauskunft Zimmer ausschließen kann, die nicht angeboten werden können. Nehmen Sie die Antwort niemals an. `allInclusive` enthält keinen zusätzlichen Spaziergang über die bereits enthaltenen Spaziergänge hinaus.

## Den Preis lesen

Nennen Sie `czk` bis `czkMax` als Richtspanne, nicht `czk` allein als Preis. Das Hotel bestätigt den endgültigen Preis. `missing` umfasst nur Größe und Läufigkeit. Ein leeres `missing` bedeutet nicht, dass jede Antwort bekannt ist, und es listet niemals die Antwort zur Aggressivität auf. Fragen Sie die Person nach fehlenden Angaben und raten Sie niemals.

Das obere Ende kann einen Zuschlag für einen unkastrierten Rüden oder einen Welpen bis 12 Monate enthalten, wenn der Antworttext es angibt. Zeigen Sie `depositCzk` und `depositCzkMax` so, wie sie zurückgegeben werden, zusammen mit der Regel in `deposit.rule`. Berechnen Sie die Anzahlung niemals aus `czkMax`. Hat ein Zimmer einen Preis, bedeutet ein null-Wert bei `deposit`, dass zum heutigen Stand für diese Daten keine Anzahlung verlangt würde. Ausnahme ist eine Ankunft genau 3 Tage nach heute: Dann entscheidet die vereinbarte Ankunftszeit, und der Antworttext sagt es. Hat kein Zimmer einen Preis, lässt ein null-Wert bei `deposit` nicht erkennen, ob eine Anzahlung nötig wäre. Die Antwort kann sich von einem Tag auf den anderen ändern; die Aufenthaltsbedingungen sagen, wann das Hotel eine Anzahlung verlangt.

Die Werkzeuge haben für einige Angaben kein Feld, die den Preis oder die Bedingungen ändern können: das Alter eines Welpen, eine Läufigkeit, die kurz vor dem Aufenthalt endete, und die Impfung. Fragen Sie nach denen, die zutreffen, und schreiben Sie sie in `message` der Anfrage. Für die Kastration eines Rüden gibt es das eigene Feld `neutered` in `prepare_inquiry_form` und `send_inquiry`; `get_price_quote` nimmt es nicht an. Passen Sie die Spanne nicht selbst an; sagen Sie, dass das Hotel diese Angaben berücksichtigt. Das Anfrageformular auf der Website stellt einige dieser Fragen selbst. Sie können einer Person, die sie lieber dort beantwortet, seinen Link anbieten, `inquiry` in der Antwort.

## Wenn die Daten ausgebucht sind

`fullDays` listet Daten, die ausgebucht oder geschlossen sind. Bei der Tagesbetreuung und einem Meeting wird nur der erste Tag der Anfrage geprüft, und ein Meetingtag wird auch dann genannt, wenn dessen Regeln ihn nicht zulassen. `notOffered` listet Zimmer oder eine Leistung, die für die angefragten Umstände nicht verkauft werden. Prüfen Sie, bevor Sie ein Zimmer anbieten, dass keiner der gewünschten Tage in `fullDays` erscheint und dass das Zimmer oder die Leistung nicht in `notOffered` steht.

Es gibt kein Werkzeug für die Suche nach dem nächstgelegenen Datum. Fragen Sie für einen Aufenthalt `check_availability` einmal für einen weiteren Zeitraum um die gewünschten Daten, mit derselben Anzahl Hunde, denselben Größen und denselben `bite`-Antworten. Wählen Sie Zeitfenster gleicher Länge, die kein Datum aus `fullDays` enthalten, zuerst die den gewünschten Daten am nächsten liegenden. Ignorieren Sie `notOffered` und `occupancy` aus dem weiten Zeitraum, wenn Sie mögliche Zeitfenster auswählen. Bestätigen Sie jedes Zeitfenster, das Sie anbieten möchten, mit `get_price_quote` für seine genauen Daten, und prüfen Sie dann seine `fullDays` und `notOffered`. Bieten Sie höchstens drei bestätigte Zeitfenster an. Fragen Sie nicht Tag für Tag ab. Wird der weitere Zeitraum als `too_long`, `too_far` oder `in_past` abgelehnt, verkürzen Sie ihn oder verschieben Sie ihn in den akzeptierten Bereich. Die lesenden Werkzeuge antworten auch für ein Zeitfenster, das heute oder früher beginnt, die Anfrage lehnt es aber ab; bieten Sie daher nur Zeitfenster an, die nach heute beginnen. Bei einem Zimmer mit `wholeHouse` true ist ein Zeitfenster ohne ausgebuchte Tage noch nicht bestätigt; sagen Sie, dass das Hotel bestätigt, ob das ganze Haus frei ist. Die Person entscheidet, ob sie die Daten ändert.

Fragen Sie für ein Meeting `check_availability` jeweils für einen Tag ab, weil `takenHours` nur zum ersten Tag des Zeitraums gehört. Bieten Sie eine Startstunde an, die die Werkzeugbeschreibung erlaubt und die nicht in `takenHours` steht. Steht der Tag eines Meetings oder der Tagesbetreuung in `fullDays`, fragen Sie die Person nach einem anderen Tag und prüfen Sie ihn auf dieselbe Weise.

## Das Angebot in der Sprache der Person

Verwenden Sie die Sprache der Person. Nennen Sie die Daten, das Zimmer und die Richtspanne in CZK, erklären Sie, was den endgültigen Preis bestimmt und was noch unbekannt ist, und sagen Sie, dass nichts reserviert wird. Zum Beispiel:

> Für [Daten] hat [Zimmer] einen Richtpreis von [Preisspanne] CZK. Das Hotel bestätigt den endgültigen Preis nach [fehlenden Angaben]. [Unbekanntes] muss noch beantwortet werden. Es wird nichts reserviert.

## Vor der Anfrage

Erfragen Sie die Kontaktdaten erst nach Zustimmung zu ihrer Weitergabe. Erfassen Sie die Leistung, die Daten, gegebenenfalls das Zimmer, die Details der Hunde, bei Bedarf die Uhrzeiten sowie Fragen oder besondere Bedürfnisse. Ist die Antwort in `bite` yes, stellen Sie auch die Frage von `biteDog`. Bei mehr Hunden, als das Werkzeug Datensätze liest, klärt das Hotel die Details telefonisch; siehe [Werkzeugparameter](tools.md). Verwenden Sie nur Angaben, die die Person gemacht hat. Fragen Sie nach den Newsletter-E-Mails. Lehnt die Person ab, setzen Sie `newsletterOptOut` auf true. False oder Weglassen zeichnet keine neue Wahl auf und behält eine frühere Einstellung bei.

Schreiben Sie Impfung, besondere Bedürfnisse und die übrigen Angaben ohne eigenes Feld in `message` und beachten Sie dabei die in [Werkzeugparameter](tools.md) beschriebene Länge. Setzen Sie `language` auf die Sprache der Person, wenn sie unterstützt wird. Nehmen Sie `promoCode` nur auf, wenn die Person ihn angegeben hat. Zeigen Sie eine Zusammenfassung mit Kontaktdaten, Leistung, Daten, Zimmer, Hunden, Uhrzeiten, Nachricht, Aktion und Newsletter-Wahl, soweit zutreffend. Holen Sie ein klares Ja ein, bevor Sie `send_inquiry` aufrufen, und setzen Sie `confirmedByUser` erst dann auf true. Ändert sich zwischen diesem Ja und dem Aufruf etwas, zeigen Sie die aktualisierte Zusammenfassung und holen Sie ein neues Ja ein. Korrigieren oder ergänzen Sie eine bereits gesendete Anfrage nicht durch eine weitere; geben Sie der Person den Hotelkontakt.

## Nach der Anfrage

| Was zurückkam | Was es bedeutet | Was zu tun ist |
| --- | --- | --- |
| Angenommen mit `inquiryNumber` | Die Anfrage wurde mit einer Nummer gesendet. | Nennen Sie der Person die Nummer und sagen Sie, dass das Hotel antworten wird. |
| Angenommen mit `inquiryNumber` null | Die Anfrage wurde ohne Nummer gespeichert. | Senden Sie sie nicht erneut. Sagen Sie der Person, dass das Hotel antworten wird. |
| `repeated` true | Die Anfrage stimmte mit einer früheren Anfrage derselben Person überein. Geänderte Antworten zu den Hunden wurden ihr nicht hinzugefügt und der Aktionscode wurde nicht verarbeitet. | Senden Sie sie nicht erneut. Sagen Sie der Person, dass das Hotel die Anfrage bereits hat. Sollte diese etwas korrigieren oder ergänzen, geben Sie der Person den Hotelkontakt, damit sie es dem Hotel selbst mitteilen kann. |
| `promo` ist `not_applied` | Die Anfrage wurde gesendet, aber der Aktionscode wurde nicht verwendet. | Sagen Sie es der Person. Senden Sie die Anfrage wegen des Codes nicht erneut. |
| `validation` | Der Server lehnte die Anfrage ab, weil Angaben korrigiert werden müssen. | Folgen Sie den genannten Feldern und bitten Sie die Person um Korrekturen. Zeigen Sie die geänderte Zusammenfassung und holen Sie ein neues Ja ein, bevor Sie erneut senden. |
| `full` | Die gewünschten Tage sind ausgebucht oder geschlossen. | Erklären Sie die abgelehnten Daten und besprechen Sie Alternativen vor einer neuen, genehmigten Anfrage. |
| `hour_taken` | Die gewünschte Meeting-Zeit ist belegt. | Erklären Sie die abgelehnte Zeit und vereinbaren Sie eine andere vor einer neuen, genehmigten Anfrage. |
| `rate` oder `day_cap` | Ein Limit wurde erreicht. | Geben Sie der Person den Formularlink und die Telefonnummer, wenn sie in der Ablehnung genannt sind, und hören Sie dann auf. Ändern Sie niemals Kontaktdaten, um ein Limit zu umgehen. |
| `server` | Das Ergebnis ist unbekannt. | Senden Sie nicht von sich aus erneut. Sagen Sie es der Person und geben Sie den Hotelkontakt. |
| Keine Antwort, etwa eine Zeitüberschreitung oder eine unterbrochene Verbindung | Das Ergebnis ist unbekannt. | Senden Sie nicht von sich aus erneut. Sagen Sie es der Person und geben Sie den Hotelkontakt. Eine spätere Ablehnung mit `rate` beweist nicht, ob die erste Anfrage angekommen ist. |

Eine Anfrage ist unverbindlich und reserviert nichts. Das Hotel sendet keine Bestätigungs-E-Mail für die Anfrage. Es antwortet per Telefon oder E-Mail.

## Wenn der Server ein lesendes Werkzeug nicht beantwortet

Eine Ablehnung, die zu korrigierende Argumente nennt, ist eine Antwort: Korrigieren Sie sie und fragen Sie erneut. Lehnt der Server wegen zu vieler Anfragen ab, warten Sie so lange, wie er angibt. Versuchen Sie sonst das lesende Werkzeug nach kurzer Wartezeit noch einmal. Antwortet es weiterhin nicht, bieten Sie das Anfrageformular oder die Telefonnummer des Hotels an. Antworten Sie nicht aus dem Gedächtnis oder aus den Beispielen in der README.

## Was Sie sagen dürfen und was nur das Hotel bestätigt

Sie dürfen sagen:

- Was aktuelle Quellen und Werkzeugantworten tatsächlich berichten, einschließlich einer Richtpreisspanne und der Bedingungen, die sie nennen.
- Dass eine Anfrage unverbindlich ist und nichts reserviert wird.

Nur das Hotel bestätigt:

- Den endgültigen Preis und ob es den gewünschten Aufenthalt oder die gewünschte Leistung annehmen kann.
- Ob ein Zimmer mit `wholeHouse` true an diesen Daten frei ist. `fullDays` ist für jedes Zimmer gleich, ein darin fehlendes Datum bedeutet daher nicht, dass das ganze Haus frei ist.
- Unbeantwortete Fragen zur Gesundheit, zum Verhalten oder zu besonderen Bedürfnissen des Hundes.
