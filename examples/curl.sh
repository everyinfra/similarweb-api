#!/usr/bin/env bash
# SimilarWeb API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the SimilarWeb API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search notion.so      # 网站域名 / a domain
#   bash examples/curl.sh competitors notion.so
#   bash examples/curl.sh audience notion.so
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|competitors|audience> <value>"}
value=${2:?"value: a domain such as example.com"}

case "$action" in
  search | competitors | audience) params="{\"keyword\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, competitors or audience)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"similarweb\",\"action\":\"$action\",\"params\":$params}"
echo
