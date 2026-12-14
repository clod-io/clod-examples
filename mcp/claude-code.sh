#!/usr/bin/env bash
# OAuth (recommended): then run /mcp in Claude Code and choose Authenticate
claude mcp add --transport http clod https://api.clod.io/mcp

# Or with an API key:
# claude mcp add --transport http clod https://api.clod.io/mcp --header "Authorization: Bearer $CLOD_API_KEY"
