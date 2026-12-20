# Commit attribution

When Codex contributes to a change in this repository, include the following trailer exactly once at the end of the commit message, separated from the body by a blank line. Preserve any other co-author trailers.

```text
Co-authored-by: Codex <noreply@openai.com>
```

## Using the hotel tools

- Ask for stay details one question at a time. Offer the available choices and skip answers already given. Ask about times, additional stays or a promo code only on request.
- Keep personal details out of read tools and URLs. Use only the fields listed in [the tool reference](docs/en/tools.md). Unknown fields are refused by name.
- Ask whether the person agrees to share their name, phone number and e-mail address for this inquiry before requesting any of them. If consent is absent or unclear, call `prepare_inquiry_form`. Share its `inquiry` link unchanged with the person and explain `omitted`. The person supplies their contact details in the form.
- With consent, obtain separate approval of the summary before sending one non-binding inquiry. Never call the live `send_inquiry` for a test. Keep that tool local to the simulation in the example server.
