# Using CLōD in this project (for coding agents)

Paste this section into your repo's AGENTS.md (or CLAUDE.md / .cursor/rules) so coding agents set up CLōD correctly.

## CLōD inference API
- CLōD is OpenAI-compatible. Use the official OpenAI SDK with `base_url="https://api.clod.io/v1"` (Python) / `baseURL: "https://api.clod.io/v1"` (JS). Don't add a CLōD-specific SDK.
- Auth: read the key from the `CLOD_API_KEY` env var and send `Authorization: Bearer <key>`. Never hardcode or commit keys. Keep `.env` in `.gitignore`.
- Model ids: don't guess or hardcode model names from memory. Get them from `GET https://api.clod.io/v1/models` (works without a key) or https://app.clod.io/models (free models are marked), and read the id from config (`CLOD_MODEL`).
- Endpoints: `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/images/generations`, `/v1/videos` (asynchronous: create, then poll `GET /v1/videos/{id}`), `/v1/audio/speech`, `/v1/audio/transcriptions`. Check video cost first with `GET /v1/videos/estimate?model=<id>&seconds=5`.
- Errors use the OpenAI shape. 402 = out of balance (tell the user, don't retry). 403 = key budget used up or missing permission. 429 = rate limited (respect `Retry-After`).
- Free tier: no card needed. Free text models get 50 requests and 200K tokens a day, and you get 3 free videos and 5 free images a day. Beyond that, credit is added by a person via a Stripe-hosted top-up link. An agent must never enter card details.
- Full agent guide: https://api.clod.io/llms.txt · OpenAPI: https://api.clod.io/openapi.json
- MCP (optional): `https://api.clod.io/mcp`. Setup for Claude, Codex and Cursor: https://clod.io/docs/mcp
