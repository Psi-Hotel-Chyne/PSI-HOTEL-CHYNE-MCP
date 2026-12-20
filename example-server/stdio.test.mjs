// SPDX-License-Identifier: AGPL-3.0-only
import test from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

function run(mode, input = "") {
  const args = ["--import", "./fixtures/offline.mjs"];
  if (mode === "import") args.push("--input-type=module", "-e", 'import "./server.mjs";');
  else args.push("server.mjs");
  const child = spawnSync(process.execPath, args, {
    cwd: fileURLToPath(new URL(".", import.meta.url)),
    env: { ...process.env, EXAMPLE_TEST_MODE: mode },
    encoding: "utf8", input, timeout: 10000,
  });
  assert.ifError(child.error);
  return child;
}

test("importing the example does not start a client or produce output", () => {
  const child = run("import");
  assert.equal(child.status, 0, child.stderr);
  assert.equal(child.stdout, "");
  assert.equal(child.stderr, "");
});

test("an unreachable hotel gives one safe stderr line and exit code 1", () => {
  const child = run("offline");
  assert.equal(child.status, 1);
  assert.equal(child.stdout, "");
  assert.equal(child.stderr, "Cannot reach the hotel server at https://psihotelchyne.cz/mcp\n");
});

test("stdio emits only the requested JSON-RPC response", () => {
  const child = run("stdio", JSON.stringify({
    jsonrpc: "2.0", id: 17, method: "initialize",
    params: { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "test", version: "1" } },
  }) + "\n");
  assert.equal(child.status, 0, child.stderr);
  assert.equal(child.stderr, "");
  const lines = child.stdout.split("\n");
  assert.equal(lines.length, 2);
  assert.equal(lines[1], "");
  const reply = JSON.parse(lines[0]);
  assert.equal(reply.jsonrpc, "2.0");
  assert.equal(reply.id, 17);
  assert.equal(reply.result.serverInfo.name, "psi-hotel-chyne-example");
});
