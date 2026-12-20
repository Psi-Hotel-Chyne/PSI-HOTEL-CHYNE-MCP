# Connection and examples

**English** · [Česky](../cs/connection.md) · [Slovenčina](../sk/connection.md) · [Polski](../pl/connection.md) · [Deutsch](../de/connection.md) · [Українська](../uk/connection.md)

[Home](README.md) · **Connection and examples** · [Guide for AI agents](agent-guide.md) · [Tools](tools.md) · [Live server changelog](server-changelog.md) · [Release changelog](release-changelog.md) · [Security](security.md)


## Endpoint and transport

- Website: [psihotelchyne.cz](https://psihotelchyne.cz)
- MCP endpoint: `https://psihotelchyne.cz/mcp`
- Transport: MCP Streamable HTTP, using JSON-RPC 2.0 over HTTP POST
- Access: No authentication or API key is required.
- Request headers: `Content-Type: application/json` and `Accept: application/json, text/event-stream`
- Response content type: `application/json`

## Add the server to an MCP client

Add a remote server in your MCP client, select Streamable HTTP and set its URL as shown in this example server entry.

```json
{
  "url": "https://psihotelchyne.cz/mcp"
}
```

## Try it safely with the example server

The folder [example-server](../../example-server) holds a small MCP server that runs on your computer. It asks the live server for rooms, prices and availability, so you see real data. `send_inquiry` is only simulated there: nothing is sent to the hotel and nothing is stored.

You need Node.js 20 or newer.

```sh
cd example-server
npm ci --ignore-scripts
```

Then add it to your MCP client as a local (stdio) server, with the full path to the file:

```json
{
  "command": "node",
  "args": ["/path/to/example-server/server.mjs"]
}
```

## HTTP examples

An MCP client library does these steps itself.

### Initialize

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"example-client","version":"1.0.0"}}}'
```

### Confirm the initialization

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

The server answers 202 with an empty body.

### List tools

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

### Get an indicative price quote

```sh
curl --request POST 'https://psihotelchyne.cz/mcp' \
  --header 'Content-Type: application/json' \
  --header 'Accept: application/json, text/event-stream' \
  --header 'MCP-Protocol-Version: 2025-06-18' \
  --data '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_price_quote","arguments":{"from":"2027-02-14","to":"2027-02-16","dogs":1}}}'
```


### Prepare a form without sending an inquiry

This example uses fictional stay details. Give the person the returned `inquiry` link unchanged and explain `omitted`. The link reserves nothing.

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
      "language": "en"
    }
  }
}
```

## What the answers look like

These are sample answers of 16 December 2026. The server always returns the current values.

**`get_hotel_info`**, rooms:

| Room | Price per 24 hours | Dogs covered | Walks per day | Daily photo |
| --- | --- | --- | --- | --- |
| Classic | 550 CZK | 1 | 0 | No |
| Premium | 650 CZK | 1 | 1 | Yes |
| Suite | 1,100 CZK | 2 | 0 | No |
| VIP (the whole house, all-inclusive) | 2,200 CZK | 2 | 2 | Yes |

An extra walk above the number included in the room costs 200 CZK per dog in every room, including VIP.

**`check_availability`**, 14 to 16 February 2027:

> No full or closed day in this range. Occupancy: low. [...] Nothing is reserved.

**`get_price_quote`**, one dog, 14 to 16 February 2027:

> Indicative price for 1 dog(s), 2027-02-14 to 2027-02-16: Classic 1 100 to 2 510 Kč; Premium 1 300 to 2 710 Kč; VIP 4 400 Kč. [...] The price is indicative and nothing is reserved.

The price is a range because the size of the dog and its heat answer were not given.
