# MCP tools

**English** · [Česky](../cs/tools.md) · [Slovenčina](../sk/tools.md) · [Polski](../pl/tools.md) · [Deutsch](../de/tools.md) · [Українська](../uk/tools.md)

[Home](README.md) · [Connection and examples](connection.md) · [Guide for AI agents](agent-guide.md) · **Tools** · [Live server changelog](server-changelog.md) · [Release changelog](release-changelog.md) · [Security](security.md)



The meaning columns reproduce descriptions from the schemas where provided.

`check_availability`, `get_price_quote` and `prepare_inquiry_form` refuse unknown parameters by name without returning their values. Keep personal details out of these tools and all links.

Before requesting a name, phone number or e-mail address, ask for consent to use them for this inquiry. Without a clear yes, give the person the link from `prepare_inquiry_form` so they can enter their own contact details. With consent, ask for approval of the completed summary separately before calling `send_inquiry`. The server cannot check whether consent was requested. `confirmedByUser` only signals approval of the inquiry.

## `get_hotel_info`

**Hotel information**

Returns the hotel's services, its rooms with their prices per 24 hours in CZK, the dog size classes, the season rule and surcharges, contact details and links to the inquiry form, price list and terms. Read only; nothing is reserved.

Annotations are `readOnlyHint: true`, `destructiveHint: false`, and `openWorldHint: false`.

### Parameters

This tool accepts an empty object.

### Output

| Field | Type | Meaning |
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
| `lengthDiscounts` | array of objects | Long-stay discount tiers, empty when inactive. Does not apply to VIP or season days, and never stacks with a promo code. |
| `season` | object | The season runs from fromMonthDay to toMonthDay inclusive, across the turn of the year. |
| `heatSurchargeCzkPerDogPerDay` | number | |
| `intactMaleSurchargeCzkPerDogPerDay` | number | Surcharge for an intact male dog per day of a stay, in CZK; it never applies to a female. VIP includes it and day care does not charge it. 0 means no such surcharge. |
| `puppySurchargeCzkPerDogPerDay` | number | Surcharge for a puppy up to 12 months per day of a stay, in CZK, on top of the size surcharge and never together with the intact male one. VIP includes it and day care does not charge it. 0 means no such surcharge. |
| `padCzk` | number | Price of one pad for a bitch in heat, in CZK. |
| `padsPerDayMin` | number | Fewest pads a bitch in heat needs per day. |
| `padsPerDayMax` | number | Most pads a bitch in heat needs per day. |
| `links` | object | |

### Fields in each `services[]` item

| Field | Type | Meaning |
| --- | --- | --- |
| `key` | string (`stay`, `daycare`, `meeting`) | |
| `free` | boolean | |
| `hasRoomTiers` | boolean | True when the stay is booked in a room tier; the prices are in rooms. |
| `multiDay` | boolean | |
| `bookedByTheHour` | boolean | |
| `priceCzkPerDog` | number or null | Price per dog of a service without room tiers; null for a stay and for a free service. |
| `soldInSeason` | boolean | False when the form refuses this service in the season; for a stay see rooms[].soldInSeason. |
| `passes` | array of objects | Prepaid passes for one named dog, ordered on the hotel's website, by phone or in person, not through these tools; valid from the day of payment. |

### Fields in each `services[].passes[]` item

| Field | Type | Meaning |
| --- | --- | --- |
| `entries` | number | |
| `priceCzk` | number | |
| `validMonths` | number | |

### Fields in each `rooms[]` item

| Field | Type | Meaning |
| --- | --- | --- |
| `key` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) | |
| `name` | string | |
| `priceCzkPer24h` | number | |
| `dogsCovered` | number | How many dogs of one household the price covers. |
| `walksPerDay` | number | |
| `dailyPhoto` | boolean | |
| `bathFromDays` | integer | Minimum stay length in billed days from which one bath per dog is included in the room price; omitted when baths are paid separately. |
| `lengthDiscount` | boolean | Whether the long-stay discount applies to this room. |
| `takesPromo` | boolean | Whether a promotion code can discount a stay in this room. |
| `allInclusive` | boolean | True when the room includes all surcharges. Extra walks beyond walksPerDay are still billed separately. |
| `wholeHouse` | boolean | True when the booking takes the whole house for its days. |
| `soldInSeason` | boolean | |

### Fields in each `dogSizes[]` item

| Field | Type | Meaning |
| --- | --- | --- |
| `key` | string (`small`, `medium`, `large`, `giant`) | |
| `fromKg` | number | The size starts above this weight. |
| `toKg` | number or null | The size ends at this weight, inclusive; null means no upper bound. |
| `surchargeCzkPerDogPerDay` | number | Size surcharge per dog and day in CZK. |
| `heatPantiesCzkPerStay` | number | Panties for a bitch in heat of this size, charged once per stay, in CZK. |
| `bathCzkPerStay` | number | One bath for a dog of this size (shampoo, drying and brushing, no clipping), charged once per stay in CZK when not included. |

### Fields in each `lengthDiscounts[]` item

| Field | Type | Meaning |
| --- | --- | --- |
| `fromDays` | integer | Minimum uninterrupted billed days for this discount. |
| `percent` | number | Percentage discount on the whole stay. |

### Fields in `season`

| Field | Type | Meaning |
| --- | --- | --- |
| `fromMonthDay` | string | |
| `toMonthDay` | string | |
| `surchargeCzkPerDogPerDay` | number | |

### Fields in `links`

| Field | Type | Meaning |
| --- | --- | --- |
| `inquiryForm` | string | |
| `priceList` | string | |
| `terms` | string | |
| `privacy` | string | |
| `openapi` | string | |
| `llmsTxt` | string | |

## `check_availability`

**Check availability**

Tells which days of a date range are full or closed for a service. fullDays lists closed and full days: a day missing from it is open and has room, but the rules below can still rule it out. occupancy is a rough level (low, medium or high) or null. For day care and the one-hour meeting only the first day of the range is checked, so ask about one day at a time. For a meeting fullDays also lists that day when the meeting rules refuse it, and takenHours lists its start hours that are taken. A meeting needs a day that is tomorrow or later and not a Sunday, and a start hour from 10:00 to 18:00 that is not in takenHours. notOffered lists the rooms, or the whole service, that the hotel does not sell for these dates, this number of dogs or a dog aggressive to other dogs; never offer them, not even on days missing from fullDays. The answer carries a link to the prefilled non-binding inquiry form. Read only; nothing is reserved.

Annotations are `readOnlyHint: true`, `destructiveHint: false`, and `openWorldHint: false`.

### Parameters

| Parameter | Type | Required | Allowed values | Meaning |
| --- | --- | --- | --- | --- |
| `service` | string | No | `stay`, `daycare`, `meeting` | Service; omitted means stay. |
| `variant` | string | No | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Room variant. |
| `from` | string | Yes | | First day, YYYY-MM-DD. |
| `to` | string | Yes | | Last day, YYYY-MM-DD. |
| `dogs` | integer | No | | Number of dogs; omitted means one. |
| `sizes` | array of strings | No | Each item is `small`, `medium`, `large`, `giant`, or `""`. | Size of each dog, in order; an empty item means unknown. |
| `bite` | array of strings | No | Each item is `no`, `yes`, or `""`. | Whether each dog has ever been aggressive to other dogs, in order, as the person said; an empty item means unanswered. For 1 to 2 dogs, yes makes a stay VIP only. Above 2 dogs this answer is ignored; discuss details with the hotel by phone. |

### Output

| Field | Type | Meaning |
| --- | --- | --- |
| `fullDays` | array of strings | Dates that are full or closed, YYYY-MM-DD; for day care and a meeting only the first day of the question is checked, and a meeting day its rules refuse is listed too. |
| `occupancy` | string (`low`, `medium`, `high`) or null | Approximate occupancy level, or null when unavailable. |
| `takenHours` | array of strings | Taken meeting start hours, HH:MM. |
| `notOffered` | array of objects | Rooms, or the whole service, that the hotel does not sell for these dates, this number of dogs or a dog aggressive to other dogs, each with the reason. |
| `inquiry` | string | Link to the prefilled inquiry form, when available. |

### Fields in each `notOffered[]` item

| Field | Type | Meaning |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Refused room key, or null when the whole service is unavailable. |
| `reason` | string (`season_variant`, `variant_dogs`, `season_service`, `vip_only`) | Code explaining why the offer is unavailable. |
| `term` | integer | Position of the refused term in the terms list, 1 = the first; only for a terms question. |

## `get_price_quote`

**Get an indicative price quote**

Gives an indicative price per offered room or for a service without rooms (a range from czk to czkMax) for dates, a number of dogs and, when known, the size, heat answer and aggression-to-dogs answer of each dog, together with the availability of the same dates. Ask the person for sizes and heat answers; the missing list says what is still unanswered. The price is indicative and the hotel confirms the final price. Read only; nothing is reserved. Heat means a female dog in season (oestrus, Czech: hárání), never the weather.

Annotations are `readOnlyHint: true`, `destructiveHint: false`, and `openWorldHint: false`.

### Parameters

| Parameter | Type | Required | Allowed values | Meaning |
| --- | --- | --- | --- | --- |
| `service` | string | No | `stay`, `daycare`, `meeting` | Service; omitted means stay. |
| `variant` | string | No | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Room variant. |
| `from` | string | Yes | | First day, YYYY-MM-DD. |
| `to` | string | Yes | | Last day, YYYY-MM-DD. |
| `dogs` | integer | No | | Number of dogs; omitted means one. |
| `sizes` | array of strings | No | Each item is `small`, `medium`, `large`, `giant`, or `""`. | Size of each dog, in order; an empty item means unknown. |
| `bite` | array of strings | No | Each item is `no`, `yes`, or `""`. | Whether each dog has ever been aggressive to other dogs, in order, as the person said; an empty item means unanswered. For 1 to 2 dogs, yes makes a stay VIP only. Above 2 dogs this answer is ignored; discuss details with the hotel by phone. |
| `heat` | array of strings | No | Each item is `now`, `soon`, `no`, `male`, `unknown`, or `""`. | Heat answer of each dog, in order; an empty item means unanswered. Heat means a female dog in season (oestrus, Czech: hárání), never the weather. |

### Output

| Field | Type | Meaning |
| --- | --- | --- |
| `service` | string (`stay`, `daycare`, `meeting`) | Requested service. |
| `from` | string | First date, YYYY-MM-DD. |
| `to` | string | Last date, YYYY-MM-DD. |
| `dogs` | number | Number of dogs in the question. |
| `currency` | string (`CZK`) | Currency of prices. |
| `indicative` | boolean (`true`) | The quote is indicative and reserves nothing. |
| `quotes` | array of objects | Indicative prices for offered rooms or the service. |
| `notOffered` | array of objects | Rooms, or the whole service, that the hotel does not sell for these dates, this number of dogs or a dog aggressive to other dogs, each with the reason. Each item carries why, the reason in words; reason is its code. |
| `missing` | array of objects | Dogs whose size or heat answer was not given. Their unanswered answers count as the cheapest in czk and as the most expensive in czkMax; ask the person and ask again for a firmer range. Each item carries ask, the question to put to the person. |
| `deposit` | object or null | Deposit for a stay if the inquiry is sent and confirmed today. If at least one room has a price, null means that no deposit is asked for, except for an arrival exactly 3 days after today, where one is asked for if the agreed hour of arrival is more than 72 hours after the inquiry is sent. If no room has a price, null tells you nothing about the deposit. Follow deposit.rule and the hotel's current terms of stay. |
| `availability` | object | Availability for the same dates. |
| `inquiry` | string or null | Prefilled inquiry form link, or null if unavailable. |

### Fields in each `quotes[]` item

| Field | Type | Meaning |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Room key, or null for a service without rooms. |
| `depositCzk` | number or null | Lowest indicative deposit in CZK for this room if the inquiry is sent and confirmed today. Use the returned amount and deposit.rule. Null when no deposit is requested. |
| `depositCzkMax` | number or null | Highest indicative deposit in CZK for this room if the inquiry is sent and confirmed today. Use the returned amount. Do not calculate it from czkMax. Surcharges for an intact male or a puppy are not counted in it and raise the real deposit. Null when no deposit is requested. |
| `czk` | number | Lowest indicative price of the whole stay in CZK. An unanswered size or heat answer counts as the cheapest one. The price is a range from czk to czkMax; the hotel confirms the final price. |
| `czkMax` | number | Highest indicative price of the whole stay in CZK. An unanswered size or heat answer counts as the most expensive one. It can also include a surcharge for an intact male or a puppy, which this question does not ask about, so it can exceed czk even when missing is empty. Equal to czk when range is false. |
| `range` | boolean | Whether the maximum exceeds the minimum price. |
| `days` | number | Number of charged days. |
| `unitCzk` | number | Base price in CZK per day: per charged room for a stay (a room can cover more than one dog), per dog for daycare, and zero for a free meeting. |
| `seasonCzk` | number | Season surcharge included in the minimum price in CZK. |
| `sizeCzk` | number | Size surcharge included in the minimum price in CZK. |
| `sizeCzkMax` | number | Size surcharge included in czkMax. An unanswered size counts as the most expensive one. |
| `heatCzkMax` | number | Heat surcharge included in czkMax. Heat means a female dog in season (oestrus, Czech: hárání), never the weather. Panties and pads are not part of it; they are in heatSuppliesCzkMax. |
| `heatSuppliesCzkMax` | number | Panties and pads for a female dog in season, included in czkMax and not part of heatCzkMax. |
| `lengthDiscountPercent` | number | Long-stay discount percentage already applied to the quote, or zero when no length discount applies. |
| `lengthDiscountCzk` | number | Long-stay discount in CZK already subtracted from the minimum price czk, or zero without it. |
| `bathIncluded` | boolean | Whether one bath of each dog is included in the room price for this stay length; a paid bath is not included in the quote. |
| `allInclusive` | boolean | Whether the selected room is all-inclusive. |

### Fields in each `notOffered[]` item

| Field | Type | Meaning |
| --- | --- | --- |
| `variant` | string (`classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip`) or null | Refused room key, or null when the whole service is unavailable. |
| `reason` | string (`season_variant`, `variant_dogs`, `season_service`, `vip_only`) | Code explaining why the offer is unavailable. |
| `term` | integer | Position of the refused term in the terms list, 1 = the first; only for a terms question. |
| `why` | string | The reason in words; reason is its code. |

### Fields in each `missing[]` item

| Field | Type | Meaning |
| --- | --- | --- |
| `dog` | number | Dog's position, starting at 1. |
| `field` | string (`size`, `heat`) | Unanswered field. |
| `ask` | string | The question to put to the person to get this answer. |

### Fields in `deposit`

| Field | Type | Meaning |
| --- | --- | --- |
| `percent` | number | Deposit percentage. |
| `dueDays` | number | Actual number of days left to pay after the deposit request. The payment period can be shorter when arrival is near. |
| `rule` | string | Deposit and cancellation rules. |

### Fields in `availability`

| Field | Type | Meaning |
| --- | --- | --- |
| `fullDays` | array of strings | Dates that are full or closed, YYYY-MM-DD; for day care and a meeting only the first day of the question is checked, and a meeting day its rules refuse is listed too. |
| `occupancy` | string (`low`, `medium`, `high`) or null | Approximate occupancy level, or null when unavailable. |
| `takenHours` | array of strings | Taken meeting start hours, HH:MM. |
| `notOffered` | array of objects | Rooms, or the whole service, that the hotel does not sell for these dates, this number of dogs or a dog aggressive to other dogs, each with the reason. |

## `prepare_inquiry_form`

**Prepare an inquiry form**

Builds a link to the hotel form from stay details only. Never include the person's contact details. Give the person the returned link unchanged and point out any omitted fields. They add their contact details and submit the form themselves. Read only. Nothing is sent or reserved.

Annotations are `readOnlyHint: true`, `destructiveHint: false`, and `openWorldHint: false`.

Use this tool if the person wants to submit the inquiry themselves or has not clearly agreed to share contact details. Ask one question at a time and offer the available choices. Skip anything already answered. Only ask about times, additional stays and a promo code if requested.

The link contains the supplied dog details and promo code in its URL. Keep it private. The person can add further dates and the end date of a season directly in the form. These fields are outside the tool's input schema. The form checks availability when opened. The hotel checks the promotion when the inquiry is sent.

### Parameters

| Parameter | Type | Required | Allowed values | Meaning |
| --- | --- | --- | --- | --- |
| `service` | string | No | `stay`, `daycare`, `meeting` | Omitted means a stay, for which variant is required. |
| `from` | string | Yes | Up to 4000 characters | First day, YYYY-MM-DD. |
| `to` | string | No | Up to 4000 characters | Last day, YYYY-MM-DD. Omitted for a single day. |
| `variant` | string | No | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Required room key for a stay; choose vip when any dog is aggressive to other dogs for 1 to 2 dogs. Omit for other services. |
| `dogCount` | integer or string | Yes | Integer from 0 to 4 or the string `more`. | Integer from 0 to 4, subject to the service rules; 0 is for a meeting. "more" means more than 2 dogs. Above 2, dog records are ignored and details are settled with the hotel by phone. |
| `dogs` | array of objects | Yes | Up to 4 items | Dog records in order, from zero to 4. Records are read only for 1 to 2 dogs; above 2, including "more", they are ignored and details are settled with the hotel by phone. |
| `arrivalTime` | string | No | Up to 4000 characters | Drop-off as a whole hour from 08:00 to 20:00, or empty if agreed later. Required for daycare; for a meeting use a start hour from 10:00 to 18:00. |
| `departureTime` | string | No | Up to 4000 characters | Pick-up as a whole hour from 08:00 to 20:00, or empty if agreed later. Required for daycare and strictly after arrival; for a meeting leave empty. |
| `language` | string | No | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | Language of the inquiry; defaults to the site's default language. |
| `promoCode` | string | No | Up to 80 characters | Optional promotion code supplied by the person. |

### Fields in each `dogs[]` item

| Parameter | Type | Required | Allowed values | Meaning |
| --- | --- | --- | --- | --- |
| `name` | string | Yes | Up to 60 characters | Dog's name. |
| `breed` | string | Yes | Up to 80 characters | Dog's breed as reported by the person. |
| `size` | string | No | `small`, `medium`, `large`, `giant` | Size by weight, not breed: small: up to 10 kg inclusive; medium: over 10 kg and up to 20 kg inclusive; large: over 20 kg and up to 30 kg inclusive; giant: over 30 kg. Required for a stay with 1 to 2 dogs unless the breed sets the size; a crossbreed or a breed whose standard spans a size limit does not, so when in doubt ask for the weight and send the size. A size below the breed's standard counts as missing. Not required for daycare or a meeting. |
| `sex` | string | No | `male`, `female` | Dog's sex. A male is treated as heat: male for pricing. |
| `neutered` | string | No | `no`, `yes` | Is this male dog neutered (castrated)? Read only with sex male; the form asks it for a stay only. An intact male can cost more per day of a stay, so ask the person and never guess it. |
| `heat` | string | No | `now`, `soon`, `no`, `male`, `unknown` | Female's season: now means in heat now, soon means possibly during the stay, no means not in heat, male means a male dog, unknown means the person does not know. |
| `bite` | string | No | `no`, `yes` | Has the dog ever been aggressive to other dogs? Required for a stay and for daycare with 1 to 2 dogs; optional for a meeting. For 1 to 2 dogs, yes makes a stay VIP only. Above 2 dogs this answer is ignored; discuss details with the hotel by phone. |
| `biteDog` | string | No | `no`, `yes` | Has the dog ever bitten another person's dog? Asked only after bite is yes; then required for a stay and for daycare with 1 to 2 dogs. |
| `bath` | string | No | `no`, `yes` | Optional bath for this dog during a stay (shampoo, drying and brushing, no clipping; once per stay, free in tiers and stay lengths that include it, otherwise charged by size). Only for a stay with 1 to 2 dogs; with daycare it is agreed by phone and this answer is ignored. Never guess it; ask the person. |

### Output

| Field | Type | Meaning |
| --- | --- | --- |
| `inquiry` | string | Link to the hotel form with the accepted stay details. Nothing has been sent. |
| `omitted` | array of strings | Paths of supplied fields the form link could not carry. Check these in the form. |

The link opens the form in the `language` you supply, otherwise in Czech. Dog paths use zero-based indices, such as `dogs[0].biteDog`.

## `send_inquiry`

**Send a non-binding inquiry**

Sends a non-binding inquiry to the hotel for the person you act for. It is not a booking and reserves nothing; the hotel answers by phone or e-mail. Call it only after the person approved a summary of the inquiry, and set confirmedByUser to true only then. The person's phone and e-mail are required. The field descriptions say which dog answers each service requires; a refusal names any that are still missing. Temperament, biting and heat answers must come from the person. Ask whether they want the hotel's news e-mails and set newsletterOptOut to true when they do not. A refusal is an error that names the fields to fix or how long to wait.

**Do not call `send_inquiry` to test. It sends a real inquiry to the hotel.**

Annotations are `readOnlyHint: false`, `destructiveHint: true`, and `openWorldHint: false`. The tool is marked destructive because a repeated inquiry is merged into the hotel's existing one and `newsletterOptOut` changes the news preference of an existing client.

### Parameters

| Parameter | Type | Required | Allowed values | Meaning |
| --- | --- | --- | --- | --- |
| `confirmedByUser` | boolean | Yes | `true` | Must be true: the person asked for this inquiry to be sent and approved its content. |
| `name` | string | Yes | Up to 120 characters | Name of the person making the inquiry. |
| `phone` | string | Yes | Up to 40 characters | The person's phone number for the hotel's reply. |
| `email` | string | Yes | Up to 160 characters | The person's email address for the hotel's reply: a valid address of at most 160 characters. |
| `service` | string | No | `stay`, `daycare`, `meeting` | Omitted means a stay, for which variant is required. |
| `from` | string | Yes | Up to 4000 characters | First day, YYYY-MM-DD. |
| `to` | string | No | Up to 4000 characters | Last day, YYYY-MM-DD. Omitted for a single day. |
| `variant` | string | No | `classic`, `premium`, `deluxe`, `suite`, `suite_premium`, `vip` | Required room key for a stay; choose vip when any dog is aggressive to other dogs for 1 to 2 dogs. Omit for other services. |
| `dogCount` | integer or string | Yes | Integer from 0 to 4 or the string `more`. | Integer from 0 to 4, subject to the service rules; 0 is for a meeting. "more" means more than 2 dogs. Above 2, dog records are ignored and details are settled with the hotel by phone. |
| `dogs` | array of objects | Yes | Up to 4 items | Dog records in order, from zero to 4. Records are read only for 1 to 2 dogs; above 2, including "more", they are ignored and details are settled with the hotel by phone. |
| `arrivalTime` | string | No | Up to 4000 characters | Drop-off as a whole hour from 08:00 to 20:00, or empty if agreed later. Required for daycare; for a meeting use a start hour from 10:00 to 18:00. |
| `departureTime` | string | No | Up to 4000 characters | Pick-up as a whole hour from 08:00 to 20:00, or empty if agreed later. Required for daycare and strictly after arrival; for a meeting leave empty. |
| `message` | string | No | Up to 2000 characters | Optional message for the hotel, up to 2000 characters. |
| `language` | string | No | `cs`, `en`, `de`, `es`, `fr`, `it`, `pl`, `sk`, `ru`, `uk`, `zh` | Language of the inquiry; defaults to the site's default language. |
| `promoCode` | string | No | Up to 80 characters | Optional promotion code supplied by the person. |
| `newsletterOptOut` | boolean | No | `true`, `false` | True unsubscribes the person from the hotel's news e-mails. False or omitted sends no choice, so the person's earlier choice stays: a person who unsubscribed before stays unsubscribed. |

### Fields in each `dogs[]` item

| Parameter | Type | Required | Allowed values | Meaning |
| --- | --- | --- | --- | --- |
| `name` | string | Yes | Up to 60 characters | Dog's name. |
| `breed` | string | Yes | Up to 80 characters | Dog's breed as reported by the person. |
| `size` | string | No | `small`, `medium`, `large`, `giant` | Size by weight, not breed: small: up to 10 kg inclusive; medium: over 10 kg and up to 20 kg inclusive; large: over 20 kg and up to 30 kg inclusive; giant: over 30 kg. Required for a stay with 1 to 2 dogs unless the breed sets the size; a crossbreed or a breed whose standard spans a size limit does not, so when in doubt ask for the weight and send the size. A size below the breed's standard counts as missing. Not required for daycare or a meeting. |
| `sex` | string | No | `male`, `female` | Dog's sex. A male is treated as heat: male for pricing. |
| `neutered` | string | No | `no`, `yes` | Is this male dog neutered (castrated)? Read only with sex male; the form asks it for a stay only. An intact male can cost more per day of a stay, so ask the person and never guess it. |
| `heat` | string | No | `now`, `soon`, `no`, `male`, `unknown` | Female's season: now means in heat now, soon means possibly during the stay, no means not in heat, male means a male dog, unknown means the person does not know. |
| `bite` | string | No | `no`, `yes` | Has the dog ever been aggressive to other dogs? Required for a stay and for daycare with 1 to 2 dogs; optional for a meeting. For 1 to 2 dogs, yes makes a stay VIP only. Above 2 dogs this answer is ignored; discuss details with the hotel by phone. |
| `biteDog` | string | No | `no`, `yes` | Has the dog ever bitten another person's dog? Asked only after bite is yes; then required for a stay and for daycare with 1 to 2 dogs. |
| `bath` | string | No | `no`, `yes` | Optional bath for this dog during a stay (shampoo, drying and brushing, no clipping; once per stay, free in tiers and stay lengths that include it, otherwise charged by size). Only for a stay with 1 to 2 dogs; with daycare it is agreed by phone and this answer is ignored. Never guess it; ask the person. |

### Output

| Field | Type | Meaning |
| --- | --- | --- |
| `inquiryNumber` | number or null | New inquiry number; for a repeat, the earlier inquiry number; null if saved to the fallback store. |
| `repeated` | boolean | True if the inquiry was recognised as a repeat. |
| `promo` | string (`applied`, `not_applied`, `not_requested`) | Promotion result: applied, not_applied, or not_requested when no code was processed, including repeated inquiries. |
