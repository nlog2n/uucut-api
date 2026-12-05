# MCP

uucut.cc runs a remote [Model Context Protocol](https://modelcontextprotocol.io) server. Nothing to install.

- URL: `https://uucut.cc/api/mcp` (Streamable HTTP)
- Header: `Authorization: Bearer sk_...` (your uucut.cc API key, from Settings -> API keys)

## Clients

**Claude Code**

```
claude mcp add --transport http uucut https://uucut.cc/api/mcp --header "Authorization: Bearer sk_..."
```

**Claude Desktop, Cursor and other clients that start local servers**: copy
[`claude_desktop_config.json`](claude_desktop_config.json) into the client's MCP settings and put your key in
`env`. It uses [`mcp-remote`](https://www.npmjs.com/package/mcp-remote) as a bridge.

**Clients with remote MCP support**: URL `https://uucut.cc/api/mcp`, header `Authorization: Bearer sk_...`.

Claude Code may show "Dynamic Client Registration rejected": uucut.cc uses API keys, not OAuth sign-in, so this
message can be ignored.

## Tools

| Tool | What it does | Credits |
|---|---|---|
| `optimize_cutting` | Computes the plan. Returns `summary`, `share_url` (drawn layouts), totals, parts not cut and one entry per sheet layout; `include_layout: true` adds part coordinates | 1 |
| `validate_cutting_task` | Checks a task without solving: invalid fields, parts too large, no sheet of the material, not enough stock, unit mistakes | free |
| `account_credits` | Credits left and where to buy more | free |

Calls share the account's rate limit (10 per minute) and credits with the HTTP API.

Try asking: *"Use uucut: 2440 x 1220 mm sheets, cut 4 of 720 x 560 and 6 of 764 x 540, kerf 4."*
