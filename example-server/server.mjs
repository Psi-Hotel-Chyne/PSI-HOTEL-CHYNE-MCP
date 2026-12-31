// SPDX-License-Identifier: AGPL-3.0-only
// Copyright (C) 2026 Psí hotel Chýně, https://psihotelchyne.cz
// Additional terms under section 7 of the licence: see ../docs/NOTICE.md

// Example MCP server for Psí hotel Chýně, a dog hotel near Prague.
// It forwards four read-only tools to the hotel's public MCP server, so the user
// sees live rooms, prices, availability and a form link. The fifth tool, send_inquiry, is only
// simulated. Two safety rules hold the whole file: the inquiry never leaves the
// computer, and a read-only call with a parameter its tool does not know is refused.

import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  CallToolResultSchema,
  ErrorCode,
  ListToolsRequestSchema,
  McpError,
} from "@modelcontextprotocol/sdk/types.js";

const { version } = JSON.parse(readFileSync(new URL("./package.json", import.meta.url), "utf8"));
const HOTEL_URL = "https://psihotelchyne.cz/mcp";
// An assistant may add personal data the tool never asked for; it must not leave the computer.
function isDate(value) {
  if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const date = new Date(value);
  return Number.isFinite(date.getTime()) && date.toISOString().slice(0, 10) === value;
}

const oneOf = (...choices) => (value) => choices.includes(value);
const answers = (...choices) => (values) => Array.isArray(values) && values.every(oneOf("", ...choices));

// Validate the documented wire format locally. The hotel decides availability
// and service-specific rules, including whether the requested dates are allowed.
const availability = {
  service: oneOf("stay", "daycare", "meeting"),
  variant: oneOf("classic", "premium", "deluxe", "suite", "suite_premium", "vip"),
  from: isDate,
  to: isDate,
  dogs: Number.isSafeInteger,
  sizes: answers("small", "medium", "large", "giant"),
  bite: answers("no", "yes"),
};
// Free text in a link is visible to anyone who has the URL. Reject obvious
// e-mail addresses and phone numbers locally, even in a dog's details.
const linkText = (limit) => (value) => {
  if (typeof value !== "string" || value.length > limit) return false;
  // Match the hotel's rule without changing the text of accepted fields.
  const folded = value.normalize("NFKC");
  return !folded.includes("@") && (folded.match(/\p{Nd}/gu)?.length ?? 0) < 6;
};
const hour = (value) => value === "" || (typeof value === "string" && /^(?:0[89]|1\d|20):00$/.test(value));
const dogFields = {
  name: linkText(60),
  breed: linkText(80),
  size: oneOf("small", "medium", "large", "giant"),
  sex: oneOf("male", "female"),
  neutered: oneOf("no", "yes"),
  heat: oneOf("now", "soon", "no", "male", "unknown"),
  bite: oneOf("no", "yes"),
  biteDog: oneOf("no", "yes"),
  bath: oneOf("no", "yes"),
};
const prefill = {
  service: availability.service,
  variant: availability.variant,
  from: isDate,
  to: isDate,
  dogCount: oneOf(0, 1, 2, 3, 4, "more"),
  dogs: (dogs) => Array.isArray(dogs) && dogs.length <= 4 && dogs.every((dog) =>
    dog && typeof dog === "object" && !Array.isArray(dog) &&
    dogFields.name(dog.name) && dogFields.breed(dog.breed) &&
    Object.entries(dog).every(([key, value]) => Object.hasOwn(dogFields, key) && dogFields[key](value))),
  arrivalTime: hour,
  departureTime: hour,
  language: oneOf("cs", "en", "de", "es", "fr", "it", "pl", "sk", "ru", "uk", "zh"),
  promoCode: linkText(80),
};
const READ_ONLY_TOOLS = new Map([
  ["get_hotel_info", {}],
  ["check_availability", availability],
  ["prepare_inquiry_form", prefill],
  ["get_price_quote", { ...availability, heat: answers("now", "soon", "no", "male", "unknown") }],
]);
const INQUIRY_TOOL = "send_inquiry";

const SIMULATION_PREFIX = "SIMULATION: this example never sends anything to the hotel. ";
const UPSTREAM_FAILED = "The hotel server did not answer. Please try again later.";
const NEEDS_CONFIRMATION =
  "The person has to approve the inquiry first. Show them a summary, get a clear yes, then call again with confirmedByUser: true.";
const SIMULATED_RESULT_TEXT =
  "This is a simulation. Nothing was sent to the hotel and nothing was stored.";

const text = (value) => ({ content: [{ type: "text", text: value }] });

// A refusal carries its reason in the text only. Clients check structured content
// against the tool's output schema, which describes a successful answer, and would
// show a schema error instead of the reason.
const refusal = (content) => ({ content, isError: true });

function unknownParameter(key) {
  return `Unknown parameter ${key}. Nothing was sent to the hotel.`;
}

// Build the server. `upstream` needs only listTools() and callTool({ name, arguments }),
// so the test can pass a fake instead of a live connection.
export function createExampleServer(upstream) {
  const server = new Server(
    { name: "psi-hotel-chyne-example", version },
    {
      capabilities: { tools: {} },
      instructions:
        "Rooms, prices and availability come live from the hotel server; prices are indicative and reserve nothing. " +
        "Ask one question at a time and offer choices. Never put contact details in read tools or links. " +
        "Before asking for contact details, ask for consent. Without clear consent, use prepare_inquiry_form " +
        "and give the person its link unchanged. send_inquiry is only a simulation and sends nothing.",
    },
  );

  server.setRequestHandler(ListToolsRequestSchema, async () => {
    let tools;
    try {
      ({ tools } = await upstream.listTools());
    } catch {
      throw new McpError(ErrorCode.InternalError, UPSTREAM_FAILED);
    }
    return { tools: tools.filter(isKnownTool).map(markSimulation) };
  });

  server.setRequestHandler(CallToolRequestSchema, async (request) => {
    const { name, arguments: args = {} } = request.params;

    if (name === INQUIRY_TOOL) {
      if (args.confirmedByUser !== true) {
        return refusal(text(NEEDS_CONFIRMATION).content);
      }
      return {
        ...text(SIMULATED_RESULT_TEXT),
        structuredContent: { inquiryNumber: null, repeated: false, promo: "not_requested" },
      };
    }

    if (!READ_ONLY_TOOLS.has(name)) {
      throw new McpError(ErrorCode.InvalidParams, "Unknown tool");
    }

    const validators = READ_ONLY_TOOLS.get(name);
    const unknown = Object.keys(args).find((key) => !Object.hasOwn(validators, key));
    if (unknown !== undefined) {
      return refusal(text(name === "get_hotel_info"
        ? "Unknown parameter, nothing was sent to the hotel. This tool takes no parameters."
        : unknownParameter(unknown)).content);
    }
    if (validators === prefill && Array.isArray(args.dogs)) {
      for (const [i, dog] of args.dogs.entries()) {
        if (!dog || typeof dog !== "object" || Array.isArray(dog)) continue;
        const key = Object.keys(dog).find((field) => !Object.hasOwn(dogFields, field));
        if (key !== undefined) return refusal(text(unknownParameter(`dogs[${i}].${key}`)).content);
      }
    }
    for (const [key, value] of Object.entries(args)) {
      if (!validators[key](value)) {
        return refusal(text(`Invalid value for ${key}. Nothing was sent to the hotel.`).content);
      }
    }

    try {
      const result = await upstream.callTool({ name, arguments: args });
      return result.isError ? refusal(result.content) : result;
    } catch {
      return refusal(text(UPSTREAM_FAILED).content);
    }
  });

  return server;
}

function isKnownTool(tool) {
  return tool.name === INQUIRY_TOOL || READ_ONLY_TOOLS.has(tool.name);
}

// The hotel's send_inquiry would send a real inquiry, so it is relabelled and marked
// read only here: a call to it only produces the simulated answer above.
function markSimulation(tool) {
  if (tool.name !== INQUIRY_TOOL) return tool;
  return {
    ...tool,
    description: `${SIMULATION_PREFIX}${tool.description ?? ""}`,
    annotations: { ...tool.annotations, readOnlyHint: true, destructiveHint: false },
  };
}

async function startStdioServer() {
  const client = new Client({ name: "psi-hotel-chyne-example", version });
  try {
    await client.connect(new StreamableHTTPClientTransport(new URL(HOTEL_URL)));
  } catch {
    // One fixed line only: no error details, and stdout stays clean for the protocol.
    process.stderr.write(`Cannot reach the hotel server at ${HOTEL_URL}\n`);
    process.exitCode = 1;
    return;
  }
  const upstream = {
    listTools: () => client.listTools(),
    // client.callTool() would turn a refusal of the hotel into a schema error, see refusal().
    callTool: (params) => client.request({ method: "tools/call", params }, CallToolResultSchema),
  };
  await createExampleServer(upstream).connect(new StdioServerTransport());
}

// Connect only when the file is started directly, never when the test imports it.
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  await startStdioServer();
}
