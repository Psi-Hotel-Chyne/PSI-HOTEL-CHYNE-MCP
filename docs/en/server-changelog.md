# Live server changelog

**English** · [Česky](../cs/server-changelog.md) · [Slovenčina](../sk/server-changelog.md) · [Polski](../pl/server-changelog.md) · [Deutsch](../de/server-changelog.md) · [Українська](../uk/server-changelog.md)

[Home](README.md) · [Connection and examples](connection.md) · [Guide for AI agents](agent-guide.md) · [Tools](tools.md) · **Live server changelog** · [Release changelog](release-changelog.md) · [Security](security.md)



Changes of the hotel's live MCP server at `https://psihotelchyne.cz/mcp` that an MCP client or an AI assistant can notice. Since 2.13.2, the example server and documentation follow the MCP Registry version. See the release notes in [the release changelog](release-changelog.md).

The live server shares its version number with the hotel's website, so numbers missing here are releases without a notable change of the MCP server. The running version is in `serverInfo.version` of the `initialize` answer. Prices and availability change without a new version. Dates are in Czech time.

## 2.47.0 (2026-12-31)

- `prepare_inquiry_form` now links to the form in the `language` you supply. Until now the link always opened the Czech form and `language` was listed in `omitted`.
- `get_price_quote` for a meeting without a dog (`dogs` 0) now answers with a price of 0 CZK instead of an empty `quotes`.
- The description of `czkMax` says that the upper price can include a surcharge for an intact male or a puppy. This is the only change in `tools/list`.

## 2.45.7 (2026-12-31)

- `tools/list` gives whole numbers a `minimum` and a `maximum` and writes repeated parts of an answer in full instead of `$ref`. The same questions are accepted and the answers stay the same.

## 2.45.0 (2026-12-29)

- `get_hotel_info` has two new fields, `intactMaleSurchargeCzkPerDogPerDay` and `puppySurchargeCzkPerDogPerDay`. These amounts used to stand only in the text of the answer.

## 2.43.0 (2026-12-29)

- `send_inquiry` and `prepare_inquiry_form` take an optional answer `neutered` (`yes` or `no`) for each male dog, so the form does not ask the person about it again. This is a new field in `tools/list`; nothing else in it has changed.
- A form link that names a further stay (`term2_date_from` and so on) with a date missing or not accepted no longer loses that stay; the form asks for the date.

## 2.42.0 (2026-12-28)

- In `check_availability` and `get_price_quote` the `inquiry` link now also carries the answer about aggression that you sent, in `get_price_quote` also the heat answers `now`, `soon` and `male`, so the form does not ask the person about them again. `tools/list` is unchanged.
- A form link with `via=ai` now opens on an overview of the enquiry with the price. The person checks it there and then fills in only what is missing.

## 2.37.3 (2026-12-27)

- In `send_inquiry`, `newsletterOptOut` sent as the text `"true"` or `"false"` and `dogs` sent as a JSON text of the list are now accepted; before, the call was refused with `bad_value`. Any other text is still refused, and a list sent as text has the same limits as one sent directly. The same holds for `dogs` in `prepare_inquiry_form`. `tools/list` is unchanged.

## 2.34.2 (2026-12-27)

- A whole number sent as text (`"1"`) is now accepted as that number in `dogCount` of `send_inquiry` and `prepare_inquiry_form` and in `dogs` of `check_availability` and `get_price_quote`; before, the call was refused with `bad_value`. The limits are unchanged. A missing `dogCount` or `confirmedByUser` is now refused as `required`, not as `bad_value`. `tools/list` is unchanged.

## 2.34.1 (2026-12-27)

- The deposit is now decided by the hour: a stay needs one when the agreed hour of arrival is more than 72 hours after the inquiry is sent; without an agreed hour whole days count as before. For an arrival exactly 3 days after today `get_price_quote` returns `deposit: null` and its text states the condition. The description of the field `deposit` in `tools/list` says so; names and types of the fields are unchanged.

## 2.29.0 (2026-12-26)

- The text of `get_hotel_info` now names the loyalty discount: a client's 10th stay within their year is 10 % cheaper, the 25th 20 % and the 50th 30 %. It does not apply to VIP and to the days from 23 December to 1 January, and only the highest discount holds. `get_price_quote` does not count it, because the tools do not know the client. The tool schemas are unchanged.

## 2.28.0 (2026-12-26)

- The text of `get_hotel_info` now also says that a customer without an account can request the same extras during a stay in the inquiry form at `https://psihotelchyne.cz/poptavka`. The tools cannot send that request. The tool schemas are unchanged.

## 2.27.0 (2026-12-26)

- The text of `get_hotel_info` now names the price of an extra walk outside the garden (200 Kč per walk and dog) and of a WhatsApp video call (50 Kč per call; one per stay is included in Deluxe, all in VIP).
- The same text says that a customer with an account can request a later departure (up to 7 days), a video call, an extra walk or a bath during a stay at `https://psihotelchyne.cz/ucet`; the hotel confirms it by e-mail. The tools cannot send that request. The tool schemas are unchanged.

## 2.25.0 (2026-12-25)

- A day care pass can now also be ordered on the hotel's website, on the page `/permanentka`; the description of `get_hotel_info` says so. The tools still do not sell passes.

## 2.24.0 (2026-12-25)

- `get_hotel_info` adds `passes` to the service `daycare`: the prepaid passes for one named dog, each with `entries`, `priceCzk` and `validMonths`. They are sold by phone or in person, not through these tools; `get_price_quote` still gives the price of single days.

## 2.22.0 (2026-12-25)

- Price list 6 applies to inquiries sent since this release. New room keys `deluxe` and `suite_premium`; `suite` is now called Suite Classic. Every `variant` accepts them.
- `get_hotel_info` adds `lengthDiscounts` (the discount for a longer stay), `bathCzkPerStay` in `dogSizes`, and `bathFromDays`, `lengthDiscount` and `takesPromo` in `rooms`.
- `get_price_quote` adds `lengthDiscountPercent`, `lengthDiscountCzk` and `bathIncluded`. The discount is already taken off `czk` and `czkMax`; a paid bath is not in the quote.
- `send_inquiry` and `prepare_inquiry_form` take an optional `bath` answer for each dog.
- `surchargeCzkPerDogPerDay` is 50 for a `medium` dog (it was 100), 100 for a `large` dog (it was 150) and 150 for a `giant` dog (it was 200).

## 2.21.0 (2026-12-25)

- `get_price_quote` returns 10 as `deposit.percent`, it was 30. When a deposit is asked for and when it is due stays the same. A late cancellation or not arriving now costs the normal cancellation fee and a paid deposit is credited towards it; `deposit.rule` states the whole rule.
- `surchargeCzkPerDogPerDay` in `get_hotel_info` is 150 for a `large` dog (it was 200) and 200 for a `giant` dog (it was 400). The ranges of `get_price_quote` follow it.
- Both apply to inquiries sent since 25 December 2026. The tool schemas are unchanged.

## 2.14.0 (2026-12-22)

- `dogCount` of `send_inquiry` and `prepare_inquiry_form` accepts only 0 to 4 or `more`, and `message` of `send_inquiry` at most 2000 characters. The input schemas now state the limits the hotel's form always had, so a value outside them is refused as `bad_value`.
- `fullDays` is described as it works since 2.13.1: for day care and a meeting only the first day of the question is checked, and a meeting day its rules refuse is listed too. Ask about one day at a time. When the question covers more days, the text of the answer names the only day that was checked.
- The descriptions of `deposit`, `depositCzk`, `depositCzkMax`, `dueDays` and `allInclusive` match the current deposit rule and the extra walks. `notOffered` no longer mentions a question with several terms, which these tools do not take. `bite` says that it is ignored above 2 dogs.

## 2.13.2 (2026-12-19)

- `prepare_inquiry_form` also leaves a promotion code that looks like a phone number or an e-mail address (it contains `@` or at least six digits) out of the `inquiry` link and names `promoCode` in `omitted`.
- The check of the dog name, the breed and the promotion code also counts fullwidth characters and digits of any script, so `+４２０ １２３ ４５６ ７８９` or `jana＠example.com` stays out of the link too. The tool schemas are unchanged.

## 2.13.1 (2026-12-19)

- `prepare_inquiry_form` leaves a dog name or breed that looks like a phone number or an e-mail address (it contains `@` or at least six digits) out of the `inquiry` link and names its path in `omitted`, so such a value never travels in the link.
- The upper end of a `get_price_quote` range also considers the surcharge for a puppy up to 12 months when the heat answer is not given, `no` or `male`; the answer text names an intact male dog or a puppy.
- For the meeting service, `fullDays` of `check_availability`, of the `availability` part of `get_price_quote` and of the REST availability endpoint also lists the asked days the meeting rules refuse: Sundays and days sooner than the earliest meeting date. The tool schemas are unchanged.

## 2.13.0 (2026-12-19)

- The new read-only tool `prepare_inquiry_form` returns an `inquiry` link and the paths of `omitted` fields. The person can finish the form without giving the assistant their contact details.
- Assistants must ask for consent before requesting contact details. Without clear consent, they give the person the form link. Sending through `send_inquiry` still requires separate approval of the inquiry summary. Its schema is unchanged.
- Form links can carry dog details, handover times, additional stays and a promo code. The form ignores contact details in the URL. Existing links still work.
- `check_availability`, `get_price_quote` and `prepare_inquiry_form` refuse unknown keys by name without returning their values. The availability and quote REST endpoints return HTTP 400 with `unknown_parameter` and the parameter name.

## 2.12.0 (2026-12-18)

- `/mcp` also serves MCP protocol revision 2026-07-28 beside the revisions it served before (2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05 and 2024-10-07). A client that asks for 2026-07-28 is no longer refused with 400 and needs no fallback to the older `initialize`; an older client gets the same answers as before.
- On 2026-07-28 the server offers the same four tools with the same schemas, the same server info and the same instructions. The tool entries carry no `execution`, and every `tools/call` result adds `resultType: "complete"`.
- `subscriptions/listen` is answered with 404 and `-32601 Method not found`: the tools never change while the server runs, so there is nothing to subscribe to.

## 2.11.0 (2026-12-16)

- `get_price_quote`: the deposit follows the hotel's new rule, stated in `deposit.rule`. `deposit.dueDays` is the number of days that would really be left to pay, so it can be shorter for a near arrival. The descriptions of `deposit` and `depositCzk` in `tools/list` still describe the previous rule; follow `deposit.rule`.
- `get_price_quote`: when a `heat` answer is `no`, the text can add that a heat which ended shortly before the stay is not counted in the price.
- `get_hotel_info`: the text names the surcharge for a puppy and the days after a heat that are still charged.
- The tools have no field for a puppy or for a heat that has ended. Put such facts into `message` of `send_inquiry`.

## 2.9.0 (2026-12-15)

- A refused tool call returns only the text and `isError: true`, without `structuredContent`. Clients that check `structuredContent` against the output schema no longer report error `-32602` instead of the reason.
- A refused `send_inquiry` names every full day and every taken hour in its text.

## 2.8.0 (2026-12-12)

- `check_availability`: the description explains that a day missing from `fullDays` has room, but other rules can still rule it out.
- `send_inquiry`: the field descriptions say which answers about the dog each service requires, and that omitting `newsletterOptOut` keeps the person's earlier choice.
- `get_price_quote`: more exact descriptions of `depositCzk` and `depositCzkMax`.

## 2.7.10 (2026-12-12)

- Every tool carries its title in `annotations.title`.
- `send_inquiry` has `destructiveHint: true`, because a repeated inquiry is merged into the existing one and `newsletterOptOut` can change an earlier choice.

## 2.7.9 (2026-12-12)

- `send_inquiry`: descriptions for the fields of the person and the dog, with the weight limits of the dog sizes.

## 2.7.7 (2026-12-11)

- `get_price_quote` returns the deposit: `deposit` with its rule, and `depositCzk` and `depositCzkMax` for each room.

## 2.7.5 (2026-12-11)

- `get_price_quote`: new `heatSuppliesCzkMax` for panties and pads, `why` with the reason in words for each item of `notOffered`, and `ask` with the question to put to the person for each item of `missing`.
- The texts explain that heat means a female dog in season.

## 2.7.1 (2026-12-11)

- `check_availability` returns `notOffered`, the rooms or the service the hotel does not sell for the given dates and dogs, and accepts the answer whether a dog is aggressive to other dogs.
- `get_price_quote`: `czkMax` counts an unanswered size or heat answer at its most expensive value; new `sizeCzkMax`.
- `get_hotel_info` returns the size surcharges and the prices of panties and pads for a female dog in heat.

## 2.6.10 (2026-12-11)

- First public version: `get_hotel_info`, `check_availability`, `get_price_quote` and `send_inquiry` over Streamable HTTP, without authentication. JSON-RPC batches are refused with status 400.
