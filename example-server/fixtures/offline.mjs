// SPDX-License-Identifier: AGPL-3.0-only
// Loaded only in the isolated stdio test process. No real network connections.
import { Socket } from "node:net";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";

function unexpectedConnection() {
  process.stderr.write("Unexpected network attempt\n");
  throw new Error("network disabled");
}

Socket.prototype.connect = unexpectedConnection;
globalThis.fetch = unexpectedConnection;
Client.prototype.connect = async function () {
  if (process.env.EXAMPLE_TEST_MODE === "stdio") return;
  if (process.env.EXAMPLE_TEST_MODE === "offline") throw new Error("private diagnostic");
  unexpectedConnection();
};
