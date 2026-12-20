# Contributing / Jak přispět

[English](#english) | [Česky](#česky)

## English

You can write in English or Czech. Please follow the [code of conduct](CODE_OF_CONDUCT.md).

### Where to send a change

- **Anyone** can [search existing issues](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues) or [open an issue](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). Describe one problem per issue. For a documentation fix, link to the section and suggest replacement text. For code, you can include a patch and the test results.
- **Only repository collaborators** can open pull requests. Use the [pull request template](.github/PULL_REQUEST_TEMPLATE.md), link any related issue and describe what changes for the user.
- For [accessibility feedback](ACCESSIBILITY.md), a description of the barrier is enough. For a suspected vulnerability, follow [SECURITY.md](SECURITY.md) privately.

Issues and pull requests are public. Remove contact details, credentials and real inquiry data from examples, logs and screenshots. Direct hotel inquiries to [the hotel](https://psihotelchyne.cz/en).

### Before submitting

Keep all six language versions of affected documents in sync. Edit the canonical files in `docs/<language>/`. The old paths are compatibility links. Check links and examples against the [tool reference](docs/en/tools.md).

The [example server](example-server) uses plain JavaScript modules on Node.js 20 or later, with no build step. Explain any new dependency. Include an automated test for every new or changed behaviour. Run these commands from the repository root before submitting code.

```sh
cd example-server
npm ci --ignore-scripts
npm test
```

The [Tests workflow](.github/workflows/test.yml) runs on Node.js 20, 22 and 24. It also checks local documentation links, issue templates and release metadata. To run these checks without publishing, choose **Actions → Tests → Run workflow** if you have write access.

The example reads live hotel data but must always simulate `send_inquiry`. Never test that tool on the live server. It sends a real inquiry.

By submitting a change, you confirm that you have the right to license it and do so under [AGPL-3.0-only](LICENSE) with the terms in [NOTICE.md](NOTICE.md).

### Publishing a version

Use the exact version in the [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest). Update the example package, both root version fields in its lockfile and the matching release notes in all six `docs/<language>/release-changelog.md` files together. Add the matching version link to the root `CHANGELOG.md`. Keep the live changelog for changes visible to MCP clients. Documentation-only fixes can go to `main` between releases.

Run `python3 .github/scripts/release_notes.py vX.Y.Z` with the published number before tagging. Push `main` first. After Tests passes, push the matching tag separately. The Release workflow checks the registry again. If the registry is unavailable, retry the workflow once it recovers. Never reuse an existing tag. Verify the GitHub release and regenerate all 42 Wiki pages from canonical documentation using `python3 .github/scripts/wiki_generator.py OUT_DIR`. The Tests workflow also builds the Wiki offline. Publish the generated pages through the separate Wiki repository when authorized.

## Česky

Pište česky nebo anglicky. Řiďte se prosím [kodexem chování](CODE_OF_CONDUCT.md#česky).

### Kam poslat změnu

- **Každý** může [projít existující hlášení](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues) nebo [založit issue](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). V jednom hlášení řešte jeden problém. U opravy dokumentace přidejte odkaz na odstavec a navrhněte nové znění. U kódu můžete přiložit patch a výsledky testů.
- **Pull request mohou otevřít jen spolupracovníci repozitáře.** Vyplňte [šablonu](.github/PULL_REQUEST_TEMPLATE.md), odkažte na případné související issue a popište, co se pro uživatele změní.
- U [přístupnosti](ACCESSIBILITY.md#česky) stačí popsat překážku. Podezření na zranitelnost oznamte soukromě podle [SECURITY.md](SECURITY.md#česky).

Issues i pull requesty jsou veřejné. Z ukázek, výpisů a snímků obrazovky odstraňte kontaktní údaje, přístupové klíče a údaje ze skutečných poptávek. Poptávky pobytu posílejte [přímo hotelu](https://psihotelchyne.cz).

### Před odesláním

Promítněte změny dokumentace do všech šesti jazykových verzí. Upravujte zdrojové soubory v `docs/<jazyk>/`, původní cesty slouží jako kompatibilní odkazy. Ověřte odkazy a porovnejte příklady s [popisem nástrojů](docs/en/tools.md).

[Ukázkový server](example-server) používá moduly JavaScriptu bez sestavování a vyžaduje Node.js 20 nebo novější. U nové závislosti vysvětlete, proč je potřeba. Každé nové nebo změněné chování pokryjte automatickým testem. Před odesláním kódu spusťte z kořene repozitáře tyto příkazy.

```sh
cd example-server
npm ci --ignore-scripts
npm test
```

[Workflow Tests](.github/workflows/test.yml) spouští testy na Node.js 20, 22 a 24. Kontroluje také místní odkazy v dokumentaci, šablony issues a údaje pro vydání. Pokud máte právo zápisu, můžete kontroly spustit bez vydání verze přes **Actions → Tests → Run workflow**.

Ukázkový server čte aktuální údaje hotelu, ale odeslání přes `send_inquiry` musí vždy jen simulovat. Na živém serveru tento nástroj nikdy netestujte. Odesílá skutečnou poptávku.

Odesláním změny potvrzujete, že ji smíte poskytnout pod licencí [AGPL-3.0-only](LICENSE) a že ji pod touto licencí poskytujete za podmínek v [NOTICE.md](NOTICE.md#česky).

### Vydání verze

Použijte přesné číslo z [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest). Společně aktualizujte verzi ukázkového balíčku, obě verze kořenového balíčku v `package-lock.json` a poznámky ve všech šesti souborech `docs/<jazyk>/release-changelog.md`. Do kořenového `CHANGELOG.md` přidejte odkaz na danou verzi. Do přehledu změn živého serveru patří změny viditelné pro klienty MCP. Opravy dokumentace mohou na `main` i mezi vydáními.

Před vytvořením tagu spusťte `python3 .github/scripts/release_notes.py vX.Y.Z` s publikovaným číslem. Nejprve odešlete `main`. Po úspěchu Tests odešlete odpovídající tag samostatně. Release znovu ověří registr. Pokud je nedostupný, po obnovení služby spusťte workflow znovu. Existující tag nikdy nepřepisujte. Ověřte vydání na GitHubu a vygenerujte všech 42 stránek Wiki ze zdrojové dokumentace příkazem `python3 .github/scripts/wiki_generator.py OUT_DIR`. Workflow Tests sestavuje Wiki také offline. Vygenerované stránky publikujte přes samostatný repozitář Wiki po schválení.
