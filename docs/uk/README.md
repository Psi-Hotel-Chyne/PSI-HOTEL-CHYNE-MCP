# MCP-сервер Psí hotel Chýně

[English](../en/README.md) · [Česky](../cs/README.md) · [Slovenčina](../sk/README.md) · [Polski](../pl/README.md) · [Deutsch](../de/README.md) · **Українська**

**Головна** · [Підключення та приклади](connection.md) · [Посібник для AI-агентів](agent-guide.md) · [Інструменти](tools.md) · [Зміни робочого сервера](server-changelog.md) · [Історія випусків](release-changelog.md) · [Безпека](security.md)



[![MCP Observatory risk grade](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/risk-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![Better Stack Badge](https://incidents.betterstack.com/status-badges/v1/monitor/37bc9.svg)](https://incidents.betterstack.com/?utm_source=status_badge)
[![MCP Observatory: known vulnerabilities](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/badge/vulns-square.svg)](https://mcpobservatory.com/servers/github:Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/security)
[![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fcz.psihotelchyne%252Fdog-hotel%2Fversions%2Flatest&query=%24.server.version&label=MCP+Registry&color=2ea44f&prefix=v)](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest)
[![Toolpulse seal](https://toolpulse.avanciq.com/seal/cz-psihotelchyne-dog-hotel-7b9efa.svg)](https://toolpulse.avanciq.com/api/seal/cz-psihotelchyne-dog-hotel-7b9efa)

[![MCP latest supported revision](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/mcp-latest.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![MCP revisions](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/mcp-revisions.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![MCP compatibility range](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/mcp-compatibility.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![Backward compatibility](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/backward-compatibility.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/server-changelog.md)
[![MCP compatibility live smoke tests (6 revisions)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/mcp-compatibility.yml/badge.svg?branch=main)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/mcp-compatibility.yml)

[![MCP: Streamable HTTP](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/transport.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)
[![JSON-RPC: 2.0](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/json-rpc.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)
[![Authentication: not required](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/authentication.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)

[![Tools: 5](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/tools.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/tools.md)
[![API: public](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/api.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)
[![Licence: AGPL-3.0-only](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/licence.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/LICENSE)

[![Example Node.js: 20 / 22 / 24](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/node.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/actions/workflows/test.yml)
[![Example MCP SDK: 1.32.2](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/sdk.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/example-server/package.json)
[![Hosting: self-hosted](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/hosting.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)

[![Languages: 6](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/languages.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/README.md)
[![Human consent: required](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/consent.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/agent-guide.md)
[![HTTPS: enabled](https://raw.githubusercontent.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/main/docs/badges/https.svg)](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/blob/main/docs/en/connection.md)




Psí hotel Chýně є готелем для собак у Chýně поблизу Праги, Чехія. Його публічний сервер Model Context Protocol (MCP) надає інформацію про готель, перевіряє доступність, оцінює вартість та надсилає запити без зобов'язань. Також він може підготувати посилання на форму запиту.

## Кінцева точка та транспорт

- Вебсайт: [psihotelchyne.cz](https://psihotelchyne.cz)
- Кінцева точка MCP: `https://psihotelchyne.cz/mcp`
- Транспорт: MCP Streamable HTTP з використанням JSON-RPC 2.0 через HTTP POST
- Доступ: автентифікація або API-ключ не потрібні.
- Заголовки запиту: `Content-Type: application/json` і `Accept: application/json, text/event-stream`
- Тип вмісту відповіді: `application/json`

## Інструменти

| Інструмент | Назва | Лише для читання | Опис |
| --- | --- | --- | --- |
| `get_hotel_info` | Інформація про готель | Так | Повертає послуги готелю, його номери з цінами за 24 години в CZK, категорії розмірів собак, правило сезону та доплати, контактні дані й посилання на форму запиту, прайс-лист і умови. |
| `check_availability` | Перевірити доступність | Так | Повідомляє, які дні заданого діапазону дат зайняті або закриті для певної послуги. |
| `get_price_quote` | Отримати орієнтовний розрахунок ціни | Так | Надає орієнтовну ціну (діапазон від czk до czkMax) за кожен доступний номер або за послугу без номерів для зазначених дат, кількості собак і, якщо відомо, розміру, відповіді щодо тічки та відповіді щодо агресії до собак для кожного собаки, разом із доступністю на ті самі дати. |
| `prepare_inquiry_form` | Підготувати форму запиту | Так | Створює посилання на форму готелю лише на основі деталей перебування. |
| `send_inquiry` | Надіслати запит без зобов'язань | Ні | Надсилає запит без зобов'язань до готелю від імені людини, для якої ви дієте. |

Використовуйте `get_hotel_info` для отримання актуальних цін.

**Не викликайте `send_inquiry` для тестування. Інструмент надсилає реальний запит до готелю.**

Запит містить персональні дані; як готель їх обробляє, описано в [політиці конфіденційності](https://psihotelchyne.cz/uk/soukromi).

Конфіденційність: інструменти `check_availability`, `get_price_quote` та `prepare_inquiry_form` приймають лише параметри перебування (послугу, номер, дати, кількість собак і відповіді про кожного собаку; `prepare_inquiry_form` також приймає кличку та породу собаки, час передачі й промокод); сервер відхиляє будь-який інший параметр. Посилання на форму запиту, яке повертають ці інструменти, містить лише цю інформацію та залишає контактні поля форми порожніми. Лише інструмент `send_inquiry` приймає ім'я, номер телефону та адресу електронної пошти. Інструкції сервера вимагають від асистента отримати згоду користувача, перш ніж запитувати їх. Якщо користувач не дає згоди, асистент не запитує контактні дані та натомість надає посилання на форму, куди користувач вводить їх особисто.

## Правила для ШІ-агентів

- Використовуйте сервер лише тоді, коли людина просить вас дізнатися про послуги готелю для її собаки або звернутися до готелю щодо однієї з цих послуг.
- Покажіть людині підсумок запиту та отримайте чітке «так» перед викликом `send_inquiry`. Встановлюйте `confirmedByUser` на `true` лише після такого схвалення.
- Ставте по одному запитанню, пропонуйте варіанти та пропускайте запитання, на які вже відповіли. Про час, додаткові перебування та промокод запитуйте лише на прохання. Перш ніж запитати ім’я, номер телефону або адресу електронної пошти, отримайте згоду на їх використання для цього запиту. Без чіткої згоди використовуйте `prepare_inquiry_form` лише з даними перебування, передайте приватне посилання `inquiry` без змін і поясніть `omitted`. Людина сама заповнить контактні дані та надішле форму. За наявності згоди зберіть контактні дані й отримайте окреме схвалення повного підсумку. Лише після цього один раз викличте `send_inquiry` з `confirmedByUser: true`. Чотири інструменти для читання та URL-адреси не повинні містити особистих контактних даних.
- Використовуйте лише ті факти про собаку, які надала вам людина, включно з характером, кусанням, тічкою та вакцинацією. Інструмент `send_inquiry` не має поля для вакцинації; додавайте її до `message`. Заповнюйте поле лише тим, що сказала вам людина.
- Запитайте, чи хоче людина отримувати електронні листи з новинами готелю. Встановіть `newsletterOptOut` на `true`, якщо вона відмовиться.
- Надсилайте запит один раз. Після відмови через перевірку валідації покажіть виправлений підсумок і отримайте нове схвалення. У разі обмеження частоти запитів зупиніться. Якщо результат незрозумілий, надайте людині контакти готелю і не надсилайте запит повторно автоматично.
- Подавайте цінові діапазони як орієнтовні оцінки. Остаточну ціну підтверджує готель.
- Перевірки доступності, розрахунки ціни, підготовлені посилання на форму та запити нічого не бронюють. Запит не має зобов'язань, а готель відповідає телефоном або електронною поштою.

Покроковий опис розмови див. у [посібнику для ШІ-агентів](agent-guide.md).

## Довідка

- [Безпека](security.md)

- [Посібник для ШІ-агентів](agent-guide.md)
- [Параметри та відповіді інструментів](tools.md)
- [Випуск на GitHub та приклад сервера](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/releases/latest). Починаючи з 2.13.2, випуски на GitHub використовують версію з MCP Registry.
- [Зміни робочого сервера за версіями](server-changelog.md)
- [Документ OpenAPI тих самих послуг у вигляді REST API](https://psihotelchyne.cz/api/ai/openapi.json)
- [Ця документація у вікі](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/wiki/UK-%D0%93%D0%BE%D0%BB%D0%BE%D0%B2%D0%BD%D0%B0)
- [Запис у MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/cz.psihotelchyne%2Fdog-hotel/versions/latest) (`cz.psihotelchyne/dog-hotel`)

## Зворотний зв'язок і внесок

- [Повідомити про помилку, запропонувати зміну або поставити запитання](https://github.com/Psi-Hotel-Chyne/PSI-HOTEL-CHYNE-MCP/issues/new/choose). Звернення (issues) є публічними. Не вказуйте в них деталей запитів.
- [Повідомити про бар'єр доступності](../ACCESSIBILITY.md) або [конфіденційно повідомити про вразливість](security.md).
- [Як зробити внесок](../CONTRIBUTING.md) пояснює, як подати патч через звернення (issue) і хто може відкрити pull request.
- [Кодекс поведінки](../CODE_OF_CONDUCT.md) та [журнал змін](release-changelog.md).

## Ліцензія

Copyright © 2026 Psí hotel Chýně. Ліцензовано за GNU Affero General Public License, лише версія 3, див. [LICENSE](../../LICENSE): кожен, хто поширює копію, змінену чи незмінену, надає її одержувачам вихідний код за тією самою ліцензією. Кожен, хто надає іншим можливість користуватися зміненою версією через мережу, пропонує цим користувачам вихідний код. Назва, логотип і фотографії готелю не ліцензуються. Додаткові умови, умови використання робочого сервера та обмеження відповідальності наведено в [NOTICE.md](../NOTICE.md).

Створив Clamier.
За допомогою інструментів: Claude, Codex, Google і власного розуму.
