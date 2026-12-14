# CLōD examples

Quickstarts for [CLōD](https://clod.io): one OpenAI-compatible API key for text, vision, image, video, speech, transcription and embeddings, plus a remote MCP server for agents.

- API base URL: `https://api.clod.io/v1` (auth: `Authorization: Bearer $CLOD_API_KEY`)
- Models: https://app.clod.io/models (free models are marked), or `GET https://api.clod.io/v1/models` (no key needed). Use the model's `id` wherever these examples say `YOUR_MODEL_ID`.
- Agent guide: https://api.clod.io/llms.txt · OpenAPI: https://api.clod.io/openapi.json · MCP: https://api.clod.io/mcp · Docs: https://clod.io/docs

## Free tier
- No payment or card required to start.
- Free text models: 50 requests and 200K tokens per day.
- Free video: 3 free videos per user per day.
- Free images: 5 free images per user per day, plus 5 free premium images per user lifetime.
- Which models are free: https://app.clod.io/models (free ones are marked)
- Beyond that: pay-as-you-go credit top-ups on the same key.

## Get a key
1. Sign up at https://app.clod.io. It's free and needs no card.
2. Create a key under **API keys**. You can give each key its own budget.
3. `cp .env.example .env` and paste your key, or `export CLOD_API_KEY=...`

## Quickstarts
| Folder | What |
|---|---|
| `curl/` | Raw HTTP: list models, chat |
| `python/` | OpenAI Python SDK: chat, streaming, image, embeddings |
| `js/` | OpenAI Node SDK: chat, streaming |
| `mcp/` | Connect Claude, Claude Code, Codex and Cursor to the CLōD MCP server |
| `AGENTS.md` | A snippet to drop into your repo so coding agents set CLōD up correctly |

~~~bash
# Python
cd python && pip install -r requirements.txt && python quickstart.py
# Node
cd js && npm install && node quickstart.mjs
~~~

## MCP in one line
~~~bash
claude mcp add --transport http clod https://api.clod.io/mcp     # then /mcp > Authenticate
codex mcp add clod --url https://api.clod.io/mcp && codex mcp login clod
~~~
See [mcp/README.md](mcp/README.md) for Claude Desktop, Cursor and API-key setups.
`mcp.json` at the root works with Cursor (OAuth sign-in, no key needed; see [mcp/README.md](mcp/README.md) for the API key variant).

## Errors
OpenAI shape: `{"error":{"message","type","code","param"}}`. 401 bad key · 402 no balance (`insufficient_quota`) or $0 sandbox key (`budget_exceeded`) · 403 key budget used up or missing permission · 429 rate limit (see `Retry-After`).

## Security
Report security issues to support@clod.io (see https://clod.io/.well-known/security.txt).

## License
MIT. See LICENSE.
