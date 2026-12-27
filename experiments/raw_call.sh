#!/usr/bin/env bash
set -euo pipefail

REQ_FILE="${1:-stream_request.json}"

if [[ -z "${ANTHROPIC_API_KEY:-}" && -f ../.env ]]; then
  set -a
  source ../.env
  set +a
fi

curl -sN https://api.anthropic.com/v1/messages \
  -H "x-api-key: ${ANTHROPIC_API_KEY}" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: text/event_stream; charset=utf-8" \
  -d @"${REQ_FILE}"
