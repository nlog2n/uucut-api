#!/bin/sh
# Usage: UUCUT_KEY=sk_... ./cut.sh [request.json]
set -e
BODY="${1:-$(dirname "$0")/../requests/simple.json}"
curl -sS "https://uucut.cc/api/v1/cut?share=true" \
  -H "Authorization: Bearer $UUCUT_KEY" \
  -H "Content-Type: application/json" \
  --data @"$BODY"
