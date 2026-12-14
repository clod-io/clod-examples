# Connect to the CLōD MCP server

Remote MCP server (Streamable HTTP, stateless JSON): **https://api.clod.io/mcp**
Auth: OAuth sign-in (no key to copy) or a CLōD API key as `Authorization: Bearer <API_KEY>` (or `x-api-key`).
Tools: list_keys, create_key, revoke_key, get_usage (Full-preset key), get_balance, get_billing_summary, create_topup_link, list_models, estimate, chat_completion, generate_image, generate_video + get_video (asynchronous job, poll it), text_to_speech, generate_music, convert_voice, edit_video, transcribe, embeddings.
The tool list follows the models your key can use. Each tool call is a normal billed /v1 request. MCP use of a key without its own budget is capped at $5/day, so set a budget on the key to use that instead.
An OAuth connection creates a key named "MCP: <app>" in the team and project you pick. Revoke it in the dashboard (Settings > Connected apps) or by deleting the key.

The Claude, Claude Code and Codex instructions below are copied from https://api.clod.io/llms.txt.

## Claude (claude.ai, Claude Desktop, mobile)
Settings > Connectors > Add custom connector, URL `https://api.clod.io/mcp`, leave the client ID empty, then Connect. Sign in to CLōD, pick the team and project, approve.

## Claude Code
~~~bash
claude mcp add --transport http clod https://api.clod.io/mcp
# then run /mcp in Claude Code and choose Authenticate
# or with an API key:
claude mcp add --transport http clod https://api.clod.io/mcp --header "Authorization: Bearer $CLOD_API_KEY"
~~~
(also in `claude-code.sh`)

## Codex (CLI, IDE, app)
~~~bash
codex mcp add clod --url https://api.clod.io/mcp
codex mcp login clod
~~~
Or with an API key in `~/.codex/config.toml` (see `codex-config.toml`).

## Cursor
CLōD's published guide has no Cursor-specific command. The server is a standard remote MCP server, so use Cursor's usual remote-server format in `~/.cursor/mcp.json` or `.cursor/mcp.json` (see `cursor-mcp.json`), and sign in with OAuth when Cursor prompts. To use a key instead, see `cursor-mcp.apikey.json`. (This format is Cursor's standard `url`/`headers` config, not something copied from llms.txt.)
