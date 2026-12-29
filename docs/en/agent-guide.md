# Guide for AI agents

**English** · [Česky](../cs/agent-guide.md) · [Slovenčina](../sk/agent-guide.md) · [Polski](../pl/agent-guide.md) · [Deutsch](../de/agent-guide.md) · [Українська](../uk/agent-guide.md)

[Home](README.md) · [Connection and examples](connection.md) · **Guide for AI agents** · [Tools](tools.md) · [Live server changelog](server-changelog.md) · [Release changelog](release-changelog.md) · [Security](security.md)



This guide helps you advise a person who has asked about the hotel's services for their dog. It deliberately gives no prices, limits or conditions because they change. Use current sources.

## Where each answer comes from

| Question | Source | If the source does not answer |
| --- | --- | --- |
| Rooms, prices, sizes, surcharges, season, contact and links | `get_hotel_info` | Say the information is unavailable and offer the hotel contact. |
| Price and availability for particular dates and dogs | `get_price_quote` | Do not guess. Offer the inquiry form or hotel contact. |
| Closed or full days and availability | `check_availability` | Do not guess. Offer the inquiry form or hotel contact. |
| Vaccination, what to bring, puppies, senior dogs, medication, first visits and meetings, handover, payment, cancellation and dogs the hotel does not accept | [Terms of stay](https://psihotelchyne.cz/en/podminky-pobytu) | Say when the terms do not answer. For health or behaviour questions, offer to include the person's question in `message` for the hotel to decide. |
| Pricing and surcharges | [Price list](https://psihotelchyne.cz/en/cenik) | Say so and refer the person to the hotel. |
| Handling personal data | [Privacy policy](https://psihotelchyne.cz/en/soukromi) | Refer the person to the hotel for unanswered questions. |

## The order of a conversation

Ask for the dates and number of dogs, each dog's weight, whether a female dog is or may come in heat, whether a male dog is neutered, and whether any dog has ever been aggressive to other dogs. Ask too whether the dog has already been to the hotel; the terms of stay say what applies before a first visit. Ask what matters to the person, such as walks, photos, privacy or budget. Use only their answers.

Ask one question at a time, offer choices and skip answers already given. Ask about times, additional stays and a promo code only on request. Before requesting a name, phone number or e-mail address, obtain consent to use them for this inquiry. Without clear consent, use `prepare_inquiry_form` with stay details only, share its private `inquiry` link unchanged and explain `omitted`. The person supplies their contact details and submits the form. With consent, collect the contact details and obtain separate approval of the completed summary before calling `send_inquiry` once with `confirmedByUser: true`. All four read-only tools and URLs must remain free of personal contact details.

## Choosing a room

Use the room details from `get_hotel_info`. Compare `dogsCovered` with the dogs in the same household, `walksPerDay` with their walks, `dailyPhoto` with the wish for photos, `wholeHouse` with the wish for privacy, and `soldInSeason` with the season. Check the actual dates and dog details in the quote.

Compare the budget with `czkMax`, the upper end of the indicative range. Never offer a room in `notOffered`; `why` explains the reason. Put the person's aggression answer into `bite`, so the quote can exclude rooms that cannot be offered. Never assume the answer. `allInclusive` does not include an extra walk beyond the walks already included.

## Reading the price

Present `czk` to `czkMax` as the indicative range, not `czk` alone as the price. The hotel confirms the final price. `missing` covers size and heat only. An empty `missing` does not mean every answer is known, and it never lists the aggression answer. Ask the person for missing facts and never guess.

The upper end can include a surcharge for an intact male dog or a puppy up to 12 months when the answer text says so. Show `depositCzk` and `depositCzkMax` as returned, together with the rule in `deposit.rule`. Never calculate the deposit from `czkMax`. When a room has a price, a null `deposit` means that, as of today, no deposit would be asked for these dates. An arrival exactly 3 days after today is the exception: there the agreed hour of arrival decides, and the answer text says so. If no room has a price, a null `deposit` does not establish whether a deposit would be needed. The answer can change from one day to the next; the terms of stay say when the hotel asks for a deposit.

The tools have no field for some facts that can change the price or the conditions: the age of a puppy, a heat that ended shortly before the stay, and vaccination. Ask about those that apply and put them into `message` of the inquiry. Whether a male dog is neutered has a field of its own, `neutered`, in `prepare_inquiry_form` and `send_inquiry`; `get_price_quote` does not take it. Do not adjust the range yourself; say that the hotel takes these facts into account. The inquiry form on the website asks some of these questions itself. You can offer its link, `inquiry` in the answer, to a person who prefers to answer them there.

## When the dates are full

`fullDays` lists dates that are full or closed. For day care and a meeting only the first day of the question is checked, and a meeting day its rules refuse is listed too. `notOffered` lists rooms or a service that are not sold for the requested circumstances. Before offering a room, check that none of the wanted days appears in `fullDays` and that the room or service is not in `notOffered`.

There is no nearest-date search tool. For a stay, ask `check_availability` once for a wider range around the wanted dates, using the same number of dogs, sizes and `bite` answers. Select windows of the same length that contain no date in `fullDays`, nearest to the wanted dates first. Ignore `notOffered` and `occupancy` from the wide range when choosing candidate windows. Confirm each candidate you intend to offer with `get_price_quote` for its exact dates, then check its `fullDays` and `notOffered`. Offer at most three confirmed candidates. Do not query day by day. If the wider range is refused as `too_long`, `too_far` or `in_past`, shorten it or move it within the accepted range. The read tools also answer for a window that starts today or earlier, but the inquiry refuses it, so offer only windows that start after today. For a room with `wholeHouse` true, a window without full days is still not confirmed; say that the hotel confirms whether the whole house is free. The person decides whether to change dates.

For a meeting, ask `check_availability` for one day at a time, because `takenHours` belongs only to the first day of the range. Offer a start hour that the tool description allows and that is not in `takenHours`. If the day of a meeting or of day care is in `fullDays`, ask the person for another day and check it the same way.

## The offer in the person's language

Use the person's language. Give the dates, room and indicative range in CZK, explain what determines the final price and what is still unknown, and say that nothing is reserved. For example:

> For [dates], [room] has an indicative price of [price range] CZK. The hotel confirms the final price after [remaining details]. [unknowns] still need an answer. Nothing is reserved.

## Before the inquiry

After consent to share contact details, ask for them. Collect the service, dates, room where applicable, dogs' details, times where needed, and any questions or special needs. When the answer in `bite` is yes, ask the question of `biteDog` too. For more dogs than the tool reads records for, the hotel settles the details by phone; see [tool parameters](tools.md). Use only details the person supplied. Ask about news e-mails. If the person declines, set `newsletterOptOut` to true. False or omission records no new choice and keeps any earlier preference.

Put vaccination, special needs and the other facts without a field of their own into `message`, observing the length described in [tool parameters](tools.md). Set `language` to the person's language when supported. Include `promoCode` only when the person supplied it. Show a summary including contact details, service, dates, room, dogs, times, message, promotion and newsletter choice as applicable. Get a clear yes before calling `send_inquiry`, and set `confirmedByUser` to true only then. If anything changes after that yes and before the call, show the updated summary and obtain a new yes. Do not correct or extend an inquiry already sent by sending another one; give the person the hotel contact.

## After the inquiry

| What came back | What it means | What to do |
| --- | --- | --- |
| Accepted with `inquiryNumber` | The inquiry was sent with a number. | Tell the person the number and that the hotel will answer. |
| Accepted with `inquiryNumber` null | The inquiry was saved without a number. | Do not send it again. Tell the person the hotel will answer. |
| `repeated` true | The inquiry matched an earlier inquiry from the same person. Changed answers about the dogs were not added to it and the promotion code was not processed. | Do not send it again. Tell the person that the hotel already has the inquiry. If this one was meant to correct or add something, give the person the hotel contact so that they can tell the hotel themselves. |
| `promo` is `not_applied` | The inquiry was sent, but the promotion code was not used. | Tell the person. Do not send the inquiry again because of the code. |
| `validation` | The server refused the inquiry because information needs correction. | Follow the named fields and ask the person for corrections. Show the changed summary and obtain a new yes before resending. |
| `full` | The requested days are full or closed. | Explain the refused dates and discuss alternatives before a new, approved inquiry. |
| `hour_taken` | The requested meeting time is taken. | Explain the refused time and agree on another before a new, approved inquiry. |
| `rate` or `day_cap` | A limit was reached. | Give the person the form link and phone if supplied in the refusal, then stop. Never change contact details to get around a limit. |
| `server` | The outcome is unknown. | Do not resend on your own. Tell the person and give the hotel contact. |
| No answer, such as a timeout or broken connection | The outcome is unknown. | Do not resend on your own. Tell the person and give the hotel contact. A later `rate` refusal does not establish whether the first inquiry arrived. |

An inquiry is non-binding and reserves nothing. The hotel sends no confirmation e-mail for the inquiry. It answers by phone or e-mail.

## When the server does not answer a read tool

A refusal that names arguments to fix is an answer: correct them and ask again. When the server refuses because of too many requests, wait as long as it says. Otherwise try the read tool once more after a short wait. If it still does not answer, offer the inquiry form or the hotel's phone number. Do not answer from memory or from the samples in the README.

## What you may say and what only the hotel confirms

You may say:

- What current sources and tool answers actually report, including an indicative price range and the conditions they state.
- That an inquiry is non-binding and nothing is reserved.

Only the hotel confirms:

- The final price and whether it can accept the requested stay or service.
- Whether a room with `wholeHouse` true is free on those dates. `fullDays` is the same for every room, so a date missing from it does not mean that the whole house is free.
- Unanswered questions about the dog's health, behaviour or special needs.
