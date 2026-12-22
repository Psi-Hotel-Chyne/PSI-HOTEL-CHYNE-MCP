// SPDX-License-Identifier: AGPL-3.0-only
// Copyright (C) 2026 Psí hotel Chýně, https://psihotelchyne.cz
// Additional terms under section 7 of the licence: see ../docs/NOTICE.md

// Tests for the example server. They never touch the network: the hotel server is
// replaced by a fake upstream that records every callTool.

import { readFileSync } from "node:fs";
import test from "node:test";
import assert from "node:assert/strict";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { InMemoryTransport } from "@modelcontextprotocol/sdk/inMemory.js";
import { createExampleServer } from "./server.mjs";

const KNOWN_NAMES = ["get_hotel_info", "check_availability", "get_price_quote", "prepare_inquiry_form", "send_inquiry"];

const FAKE_TOOLS = [
  { name: "get_hotel_info", description: "Hotel information.", inputSchema: { type: "object" } },
  { name: "check_availability", description: "Check availability.", inputSchema: { type: "object" } },
  { name: "prepare_inquiry_form", description: "Prepare a form link.", inputSchema: { type: "object" } },
  { name: "get_price_quote", description: "Indicative price quote.", inputSchema: { type: "object" } },
  {
    name: "send_inquiry",
    description: "Send a non-binding inquiry.",
    inputSchema: { type: "object" },
    outputSchema: {
      type: "object",
      properties: {
        inquiryNumber: { type: ["number", "null"] },
        repeated: { type: "boolean" },
        promo: { type: "string" },
      },
      required: ["inquiryNumber", "repeated", "promo"],
      additionalProperties: false,
    },
    annotations: { title: "Send a non-binding inquiry" },
  },
  { name: "delete_everything", description: "Not documented.", inputSchema: { type: "object" } },
];

const INQUIRY_FIELDS = {
  name: "Test Person",
  phone: "+420 000 000 000",
  email: "test@example.com",
};

function createFakeUpstream() {
  const calls = [];
  return {
    calls,
    async listTools() {
      return { tools: FAKE_TOOLS };
    },
    async callTool({ name, arguments: args }) {
      calls.push({ name, arguments: args });
      if (name === "get_price_quote") {
        return {
          content: [{ type: "text", text: "Refused: bad_range." }],
          structuredContent: { error: "bad_range" },
          isError: true,
        };
      }
      return { content: [{ type: "text", text: `fake answer for ${name}` }] };
    },
  };
}

async function connectThroughMemory(upstream) {
  const [clientTransport, serverTransport] = InMemoryTransport.createLinkedPair();
  const server = createExampleServer(upstream);
  await server.connect(serverTransport);
  const client = new Client({ name: "example-test-client", version: "1.0.0" });
  await client.connect(clientTransport);
  return { client, server };
}

test("read-only tools are forwarded, the unknown tool is not", async () => {
  const upstream = createFakeUpstream();
  const { client, server } = await connectThroughMemory(upstream);
  try {
    const manifest = JSON.parse(readFileSync(new URL("./package.json", import.meta.url), "utf8"));
    assert.equal(client.getServerVersion().version, manifest.version);
    const { tools } = await client.listTools();
    assert.deepEqual(tools.map((tool) => tool.name).sort(), [...KNOWN_NAMES].sort());

    const inquiry = tools.find((tool) => tool.name === "send_inquiry");
    assert.ok(
      inquiry.description.startsWith("SIMULATION: this example never sends anything to the hotel. "),
    );
    assert.equal(inquiry.annotations.readOnlyHint, true);
    assert.equal(inquiry.annotations.destructiveHint, false);
    assert.equal(inquiry.annotations.title, "Send a non-binding inquiry");

    const args = { from: "2027-02-14", to: "2027-02-16", dogs: 1 };
    const result = await client.callTool({ name: "check_availability", arguments: args });
    assert.deepEqual(upstream.calls, [{ name: "check_availability", arguments: args }]);
    assert.deepEqual(result.content, [{ type: "text", text: "fake answer for check_availability" }]);

    await assert.rejects(client.callTool({ name: "delete_everything", arguments: {} }), (error) => {
      assert.match(error.message, /Unknown tool/);
      assert.doesNotMatch(error.message, /delete_everything/);
      return true;
    });
    assert.equal(upstream.calls.length, 1);

    // A refusal keeps its text and loses the data that does not fit the output schema.
    const refused = await client.callTool({ name: "get_price_quote", arguments: {} });
    assert.deepEqual(refused, {
      content: [{ type: "text", text: "Refused: bad_range." }],
      isError: true,
    });
  } finally {
    await client.close();
    await server.close();
  }
});

test("send_inquiry is only simulated and keeps the caller's data out", async () => {
  const upstream = createFakeUpstream();
  const { client, server } = await connectThroughMemory(upstream);
  try {
    // The client checks answers against the output schema only after it has listed the tools.
    await client.listTools();
    const refused = await client.callTool({ name: "send_inquiry", arguments: { ...INQUIRY_FIELDS } });
    assert.equal(refused.isError, true);
    assert.match(refused.content[0].text, /approve the inquiry first/);
    assert.equal(refused.structuredContent, undefined);

    const simulated = await client.callTool({
      name: "send_inquiry",
      arguments: { ...INQUIRY_FIELDS, confirmedByUser: true },
    });
    assert.notEqual(simulated.isError, true);
    assert.deepEqual(simulated.structuredContent, {
      inquiryNumber: null,
      repeated: false,
      promo: "not_requested",
    });

    const answers = JSON.stringify([refused, simulated]);
    for (const value of Object.values(INQUIRY_FIELDS)) {
      assert.equal(answers.includes(value), false, `the answer repeats ${value}`);
    }
    assert.deepEqual(upstream.calls, []);
  } finally {
    await client.close();
    await server.close();
  }
});

test("a read-only tool with an unknown parameter never reaches the hotel", async () => {
  const upstream = createFakeUpstream();
  const { client, server } = await connectThroughMemory(upstream);
  try {
    const availability = {
      service: "stay",
      variant: "classic",
      from: "2027-02-14",
      to: "2027-02-16",
      dogs: 1,
      sizes: ["medium"],
      bite: ["no"],
    };
    const quote = { ...availability, heat: ["no"] };
    const info = {};

    for (const [name, args] of [
      ["get_hotel_info", info],
      ["check_availability", availability],
      ["get_price_quote", quote],
      ["prepare_inquiry_form", { from: availability.from, dogCount: 1, dogs: [] }],
    ]) {
      const result = await client.callTool({
        name,
        arguments: { ...args, email: "test@example.com" },
      });
      assert.equal(result.isError, true);
      assert.match(result.content[0].text, /Unknown parameter/);
      assert.equal(result.structuredContent, undefined);
      const answer = JSON.stringify(result);
      assert.equal(answer.includes("test@example.com"), false);
      assert.equal(answer.includes("email"), name !== "get_hotel_info");
    }
    assert.deepEqual(upstream.calls, []);

    await client.callTool({ name: "get_price_quote", arguments: quote });
    await client.callTool({ name: "check_availability", arguments: availability });
    await client.callTool({ name: "get_hotel_info", arguments: info });
    assert.deepEqual(upstream.calls, [
      { name: "get_price_quote", arguments: quote },
      { name: "check_availability", arguments: availability },
      { name: "get_hotel_info", arguments: info },
    ]);
  } finally {
    await client.close();
    await server.close();
  }
});

test("invalid values stay local even under allowed parameter names", async () => {
  const upstream = createFakeUpstream();
  const { client, server } = await connectThroughMemory(upstream);
  try {
    const dates = { from: "2028-02-29", to: "2028-03-01" };
    const contact = INQUIRY_FIELDS.email;
    for (const name of ["check_availability", "get_price_quote"]) {
      for (const invalid of [
        { from: contact }, { to: "2027-02-29" }, { to: dates.to + contact },
        { dogs: INQUIRY_FIELDS }, { dogs: 1.5 }, { service: contact },
        { variant: contact }, { sizes: ["small", INQUIRY_FIELDS] },
        { bite: ["no", contact] }, { sizes: "medium" },
        ...(name === "get_price_quote" ? [{ heat: [contact] }] : []),
      ]) {
        const result = await client.callTool({ name, arguments: { ...dates, ...invalid } });
        assert.deepEqual(upstream.calls, []);
        assert.equal(result.isError, true);
        assert.match(result.content[0].text, /Invalid value/);
        assert.equal(JSON.stringify(result).includes(contact), false);
      }
    }
    const args = { ...dates, dogs: 2, sizes: ["", "giant"], bite: ["", "yes"], heat: ["unknown", ""] };
    await client.callTool({ name: "get_price_quote", arguments: args });
    assert.deepEqual(upstream.calls, [{ name: "get_price_quote", arguments: args }]);
  } finally {
    await client.close();
    await server.close();
  }
});

test("the prefill tool forwards stay fields and keeps unknown dog fields and contact values local", async () => {
  const upstream = createFakeUpstream();
  const { client, server } = await connectThroughMemory(upstream);
  try {
    const name = "prepare_inquiry_form";
    const dog = { name: "Čiko", breed: "Mops", sex: "male", size: "small", bite: "no" };
    const args = { from: "2027-02-14", dogCount: 1, dogs: [dog], arrivalTime: "08:00", promoCode: "WINTER" };
    const email = "owner@example.com";
    for (const invalid of [{ dogs: [{ ...dog, email }] }, { dogs: [{ ...dog, name: email }] },
      { promoCode: email }, { departureTime: email }, { dogCount: 5 }, { dogCount: -1 }, { dogs: [{ ...dog, phone: INQUIRY_FIELDS.phone }] }]) {
      const result = await client.callTool({ name, arguments: { ...args, ...invalid } });
      assert.equal(result.isError, true);
      assert.ok(!JSON.stringify(result).includes(email));
      if (invalid.dogs?.[0].email) assert.match(result.content[0].text, /dogs\[0\]\.email/);
    }
    assert.deepEqual(upstream.calls, []);
    await client.callTool({ name, arguments: args });
    assert.deepEqual(upstream.calls, [{ name, arguments: args }]);
  } finally {
    await client.close();
    await server.close();
  }
});

// Checks at the client boundary, with no network or disk writes by the example.
async function session(t, upstream = createFakeUpstream()) {
  const { client, server } = await connectThroughMemory(upstream);
  t.after(async () => { await client.close(); await server.close(); });
  return { client, upstream };
}

const dog = { name: "Rex", breed: "mix", size: "small", bite: "no" };
const form = { from: "2027-02-14", variant: "classic", dogCount: 1, dogs: [dog] };

test("Unicode contact data stays out of form links", async (t) => {
  const { client, upstream } = await session(t);
  for (const value of ["owner＠example.com", "１２３４５６", "¹²³⁴⁵⁶", "١٢٣-٤٥٦", "1a2b3c4d5e6"]) {
    for (const fields of [{ promoCode: value }, { dogs: [{ ...dog, breed: value }] }]) {
      const result = await client.callTool({ name: "prepare_inquiry_form", arguments: { ...form, ...fields } });
      assert.equal(result.isError, true);
      assert.ok(!JSON.stringify(result).includes(value));
    }
  }
  assert.deepEqual(upstream.calls, []);
  const args = { ...form, promoCode: "ＳＡＶＥ12345" };
  await client.callTool({ name: "prepare_inquiry_form", arguments: args });
  assert.deepEqual(upstream.calls, [{ name: "prepare_inquiry_form", arguments: args }]);
});

test("contact in a second dog's name blocks the whole form", async (t) => {
  const { client, upstream } = await session(t);
  const args = { ...form, dogCount: 2, dogs: [dog, { ...dog, name: INQUIRY_FIELDS.email }] };
  const result = await client.callTool({ name: "prepare_inquiry_form", arguments: args });
  assert.equal(result.isError, true);
  assert.ok(!JSON.stringify(result).includes(INQUIRY_FIELDS.email));
  assert.deepEqual(upstream.calls, []);
});

test("only boolean true confirms a simulated inquiry", async (t) => {
  const { client, upstream } = await session(t);
  for (const confirmedByUser of ["true", 1, false, null]) {
    const result = await client.callTool({ name: "send_inquiry", arguments: { ...INQUIRY_FIELDS, confirmedByUser } });
    assert.equal(result.isError, true);
    assert.match(result.content[0].text, /approve the inquiry first/);
  }
  assert.deepEqual(upstream.calls, []);
});

test("repeated simulations remain independent and never reach the hotel", async (t) => {
  const { client, upstream } = await session(t);
  for (let i = 0; i < 2; i++) {
    const result = await client.callTool({ name: "send_inquiry", arguments: { ...INQUIRY_FIELDS, confirmedByUser: true } });
    assert.equal(result.structuredContent.inquiryNumber, null);
    assert.equal(result.structuredContent.repeated, false);
    assert.match(result.content[0].text, /simulation/);
  }
  assert.deepEqual(upstream.calls, []);
});

test("upstream exception details never appear in a tool reply", async (t) => {
  const { client } = await session(t, { async callTool() { throw new Error(INQUIRY_FIELDS.email); } });
  const result = await client.callTool({ name: "get_hotel_info", arguments: {} });
  assert.deepEqual(result, { isError: true, content: [
    { type: "text", text: "The hotel server did not answer. Please try again later." },
  ] });
});

test("prototype-related keys never pass through to the hotel", async (t) => {
  const { client, upstream } = await session(t);
  for (const key of ["constructor", "__proto__"]) {
    const args = { ...form, dogs: [{ ...dog, [key]: INQUIRY_FIELDS.email }] };
    const result = await client.callTool({ name: "prepare_inquiry_form", arguments: args });
    assert.equal(result.isError, true);
  }
  const rejected = await client.callTool({ name: "get_hotel_info", arguments: { constructor: "unexpected" } });
  assert.equal(rejected.isError, true);
  assert.deepEqual(upstream.calls, []);
  // The SDK can strip this outer key before the handler receives it.
  const result = await client.callTool({ name: "get_hotel_info", arguments: { ["__proto__"]: INQUIRY_FIELDS.email } });
  if (result.isError) assert.deepEqual(upstream.calls, []);
  else assert.deepEqual(upstream.calls, [{ name: "get_hotel_info", arguments: {} }]);
  assert.ok(!JSON.stringify(result).includes(INQUIRY_FIELDS.email));
});

test("listing tools reports a fixed internal error and recovers", async (t) => {
  const fake = createFakeUpstream();
  const { client } = await session(t, {
    async listTools() {
      if (this.failed) return fake.listTools();
      this.failed = true;
      throw new Error("private diagnostic");
    },
  });
  await assert.rejects(client.listTools(), (error) => {
    assert.equal(error.code, -32603);
    assert.match(error.message, /hotel server did not answer/);
    assert.doesNotMatch(error.message, /private diagnostic/);
    return true;
  });
  assert.equal((await client.listTools()).tools.length, 5);
});

test("a failed read is not retried and a later read succeeds", async (t) => {
  let attempts = 0;
  const { client } = await session(t, {
    async callTool() {
      if (++attempts === 1) throw new Error("unavailable");
      return { content: [{ type: "text", text: "back online" }] };
    },
  });
  const request = { name: "get_hotel_info", arguments: {} };
  assert.equal((await client.callTool(request)).isError, true);
  assert.equal(attempts, 1);
  assert.equal((await client.callTool(request)).content[0].text, "back online");
  assert.equal(attempts, 2);
});

test("two clients receive the right replies in reverse completion order", { timeout: 5000 }, async (t) => {
  let release, ready;
  const waiting = new Promise((resolve) => { ready = resolve; });
  const slow = new Promise((resolve) => { release = resolve; });
  const shared = {
    async callTool({ arguments: args }) {
      if (args.dogs === 1) { ready(); await slow; }
      return { content: [{ type: "text", text: String(args.dogs) }] };
    },
  };
  const a = await session(t, shared);
  const b = await session(t, shared);
  const request = (client, dogs) => client.callTool({ name: "check_availability", arguments: { dogs } });
  const first = request(a.client, 1);
  await waiting;
  try {
    assert.equal((await request(b.client, 2)).content[0].text, "2");
  } finally { release(); }
  assert.equal((await first).content[0].text, "1");
});
