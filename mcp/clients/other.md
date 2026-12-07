# Next Exams in other MCP clients

Any client that supports **remote MCP servers over Streamable HTTP with a custom header** can use Next Exams. You need:

| Setting | Value |
|---|---|
| Transport | Streamable HTTP (sometimes called "HTTP" or "remote") |
| URL | `https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json` |
| Header | `Authorization: Bearer nxm_YOUR_KEY` (an MCP key, made on **Configuration → MCP Server**) |
| Fallback header | `X-NextExams-Token: nxm_YOUR_KEY`, for hosts that remove `Authorization` |

The server is stateless: every request is a `POST` with one JSON-RPC message (or a batch of up to 10, at most 1 MB) and gets a plain JSON answer. It does not open an event stream, so `GET` is refused with 405. It supports the protocol versions `2026-07-28`, `2025-11-25`, `2025-06-18`, `2025-03-26` and `2024-11-05`, and the methods `initialize`, `ping`, `tools/list`, `tools/call`, `resources/list`, `resources/templates/list`, `resources/read`, `prompts/list` and `prompts/get`.

## Clients that only run local (stdio) servers

Use [`mcp-remote`](https://www.npmjs.com/package/mcp-remote) as a bridge:

```
npx -y mcp-remote "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json" --header "Authorization:${AUTH_HEADER}"
```

with `AUTH_HEADER=Bearer nxm_YOUR_KEY` in the environment.

## Clients that require OAuth

ChatGPT connectors and claude.ai custom connectors sign in with OAuth. The Next Exams MCP server takes MCP keys only, so these clients cannot connect to it directly.

## Test with curl

```
curl -s -X POST "https://www.example.com/index.php?option=com_nextexams&task=mcp.handle&format=json" \
  -H "Authorization: Bearer nxm_YOUR_KEY" -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"whoami","arguments":{}}}'
```

The answer names the user the key acts as, their Next Exams role, their time zone, today's date there and the permissions the key holds.
