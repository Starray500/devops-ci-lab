#!/usr/bin/env bash
# smoke.sh: is the new deploy up, and is it the version we shipped?
set -euo pipefail
base="${1:?usage: smoke.sh <base-url> <expected-version>}"
want="${2:?usage: smoke.sh <base-url> <expected-version>}"
wait_s="${SMOKE_WAIT:-30}"

for ((i = 1; i <= wait_s; i++)); do
  if health=$(curl -fsS --max-time 2 "$base/health"); then
    break
  fi
  [[ $i -eq $wait_s ]] && { echo "smoke: no healthy answer" >&2; exit 1; }
  sleep 1
done

got=$(jq -r .version <<<"$health")
if [[ $got != "$want" ]]; then
  echo "smoke: version is $got, expected $want" >&2
  exit 1
fi

# A read-only request through the whole stack (API + database).
curl -fsS --max-time 2 "$base/items/SMOKE-1" | jq -e '.stock >= 0' >/dev/null
echo "smoke: ok ($got after ${i}s)"
