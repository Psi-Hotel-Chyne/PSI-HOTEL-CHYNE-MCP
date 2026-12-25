"""Read-only live MCP smoke test; never sends an inquiry or personal data."""
import json
import os
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

ENDPOINT = "https://psihotelchyne.cz/mcp"
REVISIONS = (
    "2024-10-07", "2024-11-05", "2025-03-26",
    "2025-06-18", "2025-11-25", "2026-07-28",
)
# This revision has no initialize and no session: every request names its
# version in the headers and in the _meta envelope of the body.
STATELESS = "2026-07-28"
CLIENT = {"name": "compatibility-smoke-test", "version": "1.0.0"}
META = "io.modelcontextprotocol/"
ATTEMPTS = 3
EXPECTED_TOOLS = {
    "get_hotel_info", "check_availability", "get_price_quote",
    "prepare_inquiry_form", "send_inquiry",
}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = build_opener(NoRedirect())


def open_with_retry(request):
    """Repeats a request whose connection failed or timed out.

    Single requests of a hosted runner sometimes hang on the way and never reach
    the server. An HTTP error is an answer of the server and is never repeated.
    """
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with OPENER.open(request, timeout=15) as response:
                return response.status, response.headers, response.read(2_000_001)
        except HTTPError:
            raise
        except (URLError, TimeoutError, ConnectionError):
            if attempt == ATTEMPTS:
                raise
            print(f"connection failed, attempt {attempt} of {ATTEMPTS}, trying again")
            time.sleep(2)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def post(method, *, revision=None, session=None, request_id=None, params=None):
    # Explicit allowlist prevents accidental invocation of any write tool.
    require(method in {"initialize", "notifications/initialized", "server/discover",
                       "tools/list", "tools/call"}, "Method not allowed")
    if method == "tools/call":
        require(params == {"name": "get_hotel_info", "arguments": {}},
                "Only the read-only hotel information tool may be called")
    if revision == STATELESS:
        params = {**(params or {}), "_meta": {
            META + "protocolVersion": revision,
            META + "clientInfo": CLIENT,
            META + "clientCapabilities": {},
        }}
    body = {"jsonrpc": "2.0", "method": method}
    if request_id is not None:
        body["id"] = request_id
    if params is not None:
        body["params"] = params
    headers = {"Content-Type": "application/json",
               "Accept": "application/json, text/event-stream",
               "User-Agent": "Psi-Hotel-Chyne-MCP-Compatibility/1.0"}
    if revision:
        headers["MCP-Protocol-Version"] = revision
    if revision == STATELESS:
        headers["Mcp-Method"] = method
        if method == "tools/call":
            headers["Mcp-Name"] = params["name"]
    if session:
        headers["Mcp-Session-Id"] = session
    request = Request(ENDPOINT, data=json.dumps(body).encode("utf-8"),
                      headers=headers, method="POST")
    status, answer, raw = open_with_retry(request)
    require(len(raw) <= 2_000_000, "Response too large")
    if request_id is None:
        require(status == 202 and not raw,
                "Expected HTTP 202 and an empty notification response")
        return None, None
    require(status == 200, "Expected HTTP 200")
    require(answer.get_content_type() == "application/json",
            "Expected application/json")
    data = json.loads(raw)
    require(isinstance(data, dict) and data.get("jsonrpc") == "2.0"
            and data.get("id") == request_id, "Invalid JSON-RPC response")
    require("error" not in data and isinstance(data.get("result"), dict),
            "JSON-RPC returned an error or missing result")
    return data["result"], answer.get("Mcp-Session-Id")


def connect(revision):
    """Checks the greeting of the revision and returns the session, if there is one."""
    if revision == STATELESS:
        result, session = post("server/discover", revision=revision, request_id=1)
        supported = result.get("supportedVersions")
        require(isinstance(supported, list) and revision in supported,
                "Requested revision is not among the supported versions")
        server_info = (result.get("_meta") or {}).get(META + "serverInfo")
    else:
        result, session = post("initialize", request_id=1, params={
            "protocolVersion": revision, "capabilities": {}, "clientInfo": CLIENT,
        })
        require(result.get("protocolVersion") == revision,
                "Requested revision was not negotiated exactly")
        server_info = result.get("serverInfo")
    require(isinstance(result.get("capabilities"), dict)
            and "tools" in result["capabilities"], "Missing tools capability")
    require(isinstance(server_info, dict), "Missing serverInfo")
    if revision != STATELESS:
        post("notifications/initialized", revision=revision, session=session)
    return session


def check(revision):
    session = connect(revision)
    listed, _ = post("tools/list", revision=revision, session=session, request_id=2)
    tools = listed.get("tools")
    require(isinstance(tools, list), "Missing tools list")
    names = {tool.get("name") for tool in tools if isinstance(tool, dict)}
    require(EXPECTED_TOOLS <= names, "Missing documented tools")
    for tool in tools:
        require(isinstance(tool, dict) and isinstance(tool.get("inputSchema"), dict),
                "Missing tool input schema")
    info, _ = post("tools/call", revision=revision, session=session, request_id=3,
                   params={"name": "get_hotel_info", "arguments": {}})
    require(not info.get("isError"), "Read-only tool returned an error")
    require(isinstance(info.get("content"), list) and bool(info["content"]),
            "Missing read-only tool result")
    if revision == STATELESS:
        require(info.get("resultType") == "complete", "Missing complete result type")


def main():
    rows = []
    for revision in REVISIONS:
        try:
            check(revision)
        except Exception as exc:
            # Do not publish response bodies, session identifiers or remote data.
            reason = str(exc) if isinstance(exc, ValueError) and not isinstance(exc, json.JSONDecodeError) else type(exc).__name__
            print(f"{revision}: FAIL ({reason})")
            rows.append((revision, "FAIL"))
        else:
            print(f"{revision}: PASS")
            rows.append((revision, "PASS"))
        time.sleep(1)
    passed = sum(status == "PASS" for _, status in rows)
    summary = [f"## MCP compatibility: {passed}/{len(REVISIONS)} passing",
               "", "| Revision | Result |", "| --- | --- |"]
    summary.extend(f"| {revision} | {status} |" for revision, status in rows)
    summary.extend(["", "Live read-only smoke tests, not full protocol certification."])
    print("\n".join(summary))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as file:
            file.write("\n".join(summary) + "\n")
    return 0 if passed == len(REVISIONS) else 1


if __name__ == "__main__":
    sys.exit(main())
