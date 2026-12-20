# Підключення та приклади

[English](../en/connection.md) · [Česky](../cs/connection.md) · [Slovenčina](../sk/connection.md) · [Polski](../pl/connection.md) · [Deutsch](../de/connection.md) · **Українська**

[Головна](README.md) · **Підключення та приклади** · [Посібник для AI-агентів](agent-guide.md) · [Інструменти](tools.md) · [Зміни робочого сервера](server-changelog.md) · [Історія випусків](release-changelog.md) · [Безпека](security.md)


## Кінцева точка та транспорт

- Вебсайт: [psihotelchyne.cz](https://psihotelchyne.cz)
- Кінцева точка MCP: `https://psihotelchyne.cz/mcp`
- Транспорт: MCP Streamable HTTP з використанням JSON-RPC 2.0 через HTTP POST
- Доступ: автентифікація або API-ключ не потрібні.
- Заголовки запиту: `Content-Type: application/json` і `Accept: application/json, text/event-stream`
- Тип вмісту відповіді: `application/json`

## Додавання сервера до MCP-клієнта

Додайте віддалений сервер у своєму MCP-клієнті, виберіть Streamable HTTP і вкажіть його URL-адресу, як показано в цьому прикладі запису сервера.

```json
{
  "url": "https://psihotelchyne.cz/mcp"
}
```

## Безпечне тестування за допомогою прикладу сервера

Папка [example-server](../../example-server) містить невеликий MCP-сервер, що працює на вашому комп'ютері. Він запитує в робочого сервера номери, ціни та доступність, тож ви бачите реальні дані. Інструмент `send_inquiry` там лише імітується: до готелю нічого не надсилається і нічого не зберігається.

Вам потрібен Node.js 20 або новіший.

```sh
cd example-server
npm ci --ignore-scripts
```

Потім додайте його до свого MCP-клієнта як локальний (stdio) сервер із повним шляхом до файлу:

```json
{
  "command": "node",
  "args": ["/path/to/example-server/server.mjs"]
}
```

## Приклади HTTP-запитів

Бібліотека MCP-клієнта виконує ці кроки самостійно.

### Ініціалізація

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"example-client","version":"1.0.0"}}}'
```

### Підтвердження ініціалізації

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

Сервер відповідає кодом 202 із порожнім тілом.

### Список інструментів

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

### Отримання орієнтовного розрахунку ціни

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_price_quote","arguments":{"from":"2027-02-14","to":"2027-02-16","dogs":1}}}'
```


### Підготувати форму без надсилання запиту

У прикладі використано вигадані дані перебування. Передайте посилання `inquiry` без змін і поясніть `omitted`. Посилання нічого не бронює.

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "prepare_inquiry_form",
    "arguments": {
      "service": "stay",
      "from": "2027-02-14",
      "to": "2027-02-16",
      "variant": "classic",
      "dogCount": 1,
      "dogs": [
        {
          "name": "Rex",
          "breed": "mix",
          "size": "medium",
          "sex": "male",
          "bite": "no"
        }
      ],
      "language": "uk"
    }
  }
}
```

## Як виглядають відповіді

Це приклади відповідей станом на 16 грудня 2026 року. Сервер завжди повертає актуальні значення.

**`get_hotel_info`**, номери:

| Номер | Ціна за 24 години | Собаки у ціні | Прогулянки на день | Щоденне фото |
| --- | --- | --- | --- | --- |
| Classic | 550 CZK | 1 | 0 | Ні |
| Premium | 650 CZK | 1 | 1 | Так |
| Suite | 1,100 CZK | 2 | 0 | Ні |
| VIP (весь будинок, all-inclusive) | 2,200 CZK | 2 | 2 | Так |

Додаткова прогулянка понад кількість, включену в номер, коштує 200 CZK за собаку в кожному номері, включно з VIP.

**`check_availability`**, з 14 до 16 лютого 2027 року (сервер відповідає англійською):

> No full or closed day in this range. Occupancy: low. [...] Nothing is reserved.

**`get_price_quote`**, один собака, з 14 до 16 лютого 2027 року (сервер відповідає англійською):

> Indicative price for 1 dog(s), 2027-02-14 to 2027-02-16: Classic 1 100 to 2 510 Kč; Premium 1 300 to 2 710 Kč; VIP 4 400 Kč. [...] The price is indicative and nothing is reserved.

Ціна подана як діапазон, оскільки розмір собаки та відповідь щодо тічки не були вказані.
