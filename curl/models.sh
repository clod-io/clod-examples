#!/usr/bin/env bash
# Public model catalog (no key needed). With a key, it lists what that key can use.
curl -s https://api.clod.io/v1/models | head -c 2000; echo
