#!/usr/bin/env bash
set -euo pipefail
: "$CLOD_API_KEY"   # export CLOD_API_KEY=...
MODEL="$CLOD_MODEL" # an id from https://app.clod.io/models
curl -s https://api.clod.io/v1/chat/completions \
  -H "Authorization: Bearer $CLOD_API_KEY" -H "Content-Type: application/json" \
  -d '{"model":"'"$MODEL"'","messages":[{"role":"user","content":"Say hello"}]}'
echo
