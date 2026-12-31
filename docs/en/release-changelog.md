# Changelog

**English** · [Česky](../cs/release-changelog.md) · [Slovenčina](../sk/release-changelog.md) · [Polski](../pl/release-changelog.md) · [Deutsch](../de/release-changelog.md) · [Українська](../uk/release-changelog.md)

[Home](README.md) · [Connection and examples](connection.md) · [Guide for AI agents](agent-guide.md) · [Tools](tools.md) · [Live server changelog](server-changelog.md) · **Release changelog** · [Security](security.md)



Starting with 2.13.2, GitHub releases, documentation and the example server use the version published in the [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest). Earlier releases used independent numbering. See the [live server changelog](server-changelog.md) for changes to the hosted tools.

## 2.47.0 (2026-12-31)

- The reference of tools describes the language of the form link and what `czkMax` can include. The example server behaves the same.

## 2.45.7 (2026-12-31)

- The example server uses version 1.32.3 of the MCP SDK and behaves the same.
- The reference of tools no longer says that neutering is outside the input schema; `neutered` has been a field since 2.43.0. The 2.42.0 entry of the server changelog says that of `check_availability` and `get_price_quote` only the second takes the heat answers.

## 2.45.0 (2026-12-29)

- The reference of tools lists the two new surcharge fields of `get_hotel_info`. The example server behaves the same.

## 2.43.0 (2026-12-29)

- The example server accepts the optional `neutered` answer for each dog, like the live server.

## 2.42.0 (2026-12-28)

- The example server is unchanged; the server changelog describes the overview with the price that a form link with `via=ai` opens on.

## 2.37.3 (2026-12-27)

- The example server is unchanged; the server changelog describes that the live server accepts `newsletterOptOut` sent as the text `"true"` or `"false"` and the list of dogs sent as JSON text.

## 2.36.0 (2026-12-27)

- The example server is unchanged; the home page of the documentation names Psí hotel Chýně as its author.

## 2.35.0 (2026-12-27)

- The example server is unchanged; the server changelog describes that the live server accepts a whole number sent as text.

## 2.34.1 (2026-12-27)

- The example server is unchanged; the documentation describes the deposit decided by the agreed hour of arrival.

## 2.29.0 (2026-12-26)

- The example server is unchanged; the documentation describes the loyalty discount named in `get_hotel_info`.

## 2.28.0 (2026-12-26)

- The example server is unchanged; the documentation says that orders during a stay can also be sent in the inquiry form without an account.

## 2.27.0 (2026-12-26)

- The example server is unchanged; the documentation describes the new sentences of `get_hotel_info` about extra services and orders during a stay.

## 2.25.0 (2026-12-25)

- The example server is unchanged; the documentation says that a day care pass can also be ordered on the hotel's website.

## 2.24.0 (2026-12-25)

- The example server is unchanged; the documentation describes the day care passes in `get_hotel_info`.

## 2.22.0 (2026-12-25)

- The example server accepts the rooms `deluxe` and `suite_premium` and the optional `bath` answer for each dog, like the live server.

## 2.14.0 (2026-12-22)

- The example server refuses a `dogCount` other than 0 to 4 or `more` before anything is sent, like the live server.

## 2.13.2 (2026-12-20)

- GitHub now uses the MCP Registry version. The jump from 1.3.1 to 2.13.2 changes release numbering only. All five tool schemas and the inquiry simulation remain unchanged.
- The example server and its client read their version from the package manifest. The release check compares the tag and package version with the registry entry before publishing.
- The registry badge in both READMEs links to the public entry. The hosted server and registry entry are unchanged by this release.

No known vulnerability was fixed in this version.

## 1.3.1 (2026-12-19)

- [docs/agent-guide.md](agent-guide.md) and its Czech copy say that the upper end of a quote can include a surcharge for a puppy up to 12 months as well as for an intact male dog.

No known vulnerability was fixed in this version.

## 1.3.0 (2026-12-19)

- Added the read-only tool `prepare_inquiry_form` to [docs/tools.md](tools.md), to the tool tables of both READMEs and to the example server, which forwards it to the hotel. It returns a link to the inquiry form that carries no contact details of the person.
- The example server refuses an unknown parameter by its name, also inside `dogs`, and rejects an e-mail address or a phone number in the free text of a form link before anything is forwarded. Its instructions ask for consent before contact details are requested.
- [AGENTS.md](../../AGENTS.md) says how an agent uses the hotel tools.
- Both READMEs say which details the read tools accept and that only `send_inquiry` takes contact details.

No known vulnerability was fixed in this version.

## 1.2.2 (2026-12-18)

- The repository is now called `PSI-HOTEL-CHYNE-MCP`; every link points to the new name. GitHub redirects the old address.

## 1.2.1 (2026-12-16)

- The example server now rejects malformed dates, types and unrecognised values before forwarding read requests. This keeps accidental contact details in those fields local.
- Corrected the deposit and extra walk descriptions and clarified how agents should handle failed inquiries.

## 1.2.0 (2026-12-16)

- Added a start page in English and Czech to the `docs` folder.
- Published the documentation in the [GitHub wiki](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki) too, generated from the files of this repository, and linked it from both READMEs.
- Fixed the sample offer in both guides for AI agents: GitHub hid placeholders written in angle brackets.
- Corrected the description of `get_price_quote` in both READMEs: it also gives a price for a service without rooms.

No known vulnerability was fixed in this version.

## 1.1.1 (2026-12-16)

- README: the sample price answer shows the price list in force since 16 December 2026.

No known vulnerability was fixed in this version.

## 1.1.0 (2026-12-16)

- Added a guide for AI agents in English and Czech, covering room selection, prices, availability and inquiries.
- Linked the guides from both READMEs and excluded the Czech guide from the Context7 index.

No known vulnerability was fixed in this version.

## 1.0.5 (2026-12-16)

- Changes are proposed through issues because pull requests are switched off in this repository. See [CONTRIBUTING.md](../CONTRIBUTING.md).
- The Dependabot configuration was removed.

No known vulnerability was fixed in this version.

## 1.0.4 (2026-12-16)

- Example server: a call of a read-only tool with a parameter the tool does not know is refused before anything is sent to the hotel. Until now the extra parameter was passed on, so personal data an assistant added by mistake could leave the computer.
- README: the HTTP examples confirm the initialization and send the `MCP-Protocol-Version` header. Added links to the privacy policy, the OpenAPI document and the MCP Registry, the price of an extra walk and where to write the vaccination.
- Licence summary in README and NOTICE: the source code goes to the recipients and network users, as the licence says. The licence itself is the same.
- NOTICE: the additional permission for the documentation names embeddings and RAG.
- Tests run in GitHub Actions, Dependabot watches the dependencies and each version from this one on gets a GitHub release.

## 1.0.3 (2026-12-16)

- [Tool parameters and responses](tools.md): added the nested output fields of `get_hotel_info`, `check_availability` and `get_price_quote`.

No known vulnerability was fixed in this version.

## 1.0.2 (2026-12-15)

- Added the [changelog of the live server](server-changelog.md) from its first public version 2.6.10 on.

No known vulnerability was fixed in this version.

## 1.0.1 (2026-12-15)

- Licence changed from PolyForm Strict 1.0.0 to AGPL-3.0-only, so that documentation services recognise it. The example server works as before.

No known vulnerability was fixed in this version.

## 1.0.0 (2026-12-15)

- New example server: reads live rooms, prices and availability, only simulates an inquiry.
- README: sample answers and instructions for the example server.
- Licence changed from Apache-2.0 to the PolyForm Strict License 1.0.0, with a notice on the name of the hotel and on the use of the live server.
- Added the contribution guide and the security policy.

No known vulnerability was fixed in this version.
