#!/usr/bin/env bash
upload_with_retry() {
  local file="$1"
  local url="$2"
  local attempt=1
  local delay=5
  while [[ "${attempt}" -le 3 ]]; do
    local code
    code=$(curl -s -o /tmp/upload_body -w '%{http_code}' \
      -u "${ARTIFACTORY_USER}:${ARTIFACTORY_TOKEN}" -T "${file}" "${url}")
    case "${code}" in
      200|201) return 0 ;;
      401|403|400|409) echo "upload rejected: HTTP ${code}" >&2; return 1 ;;
      *) echo "attempt ${attempt} failed: HTTP ${code}, retry in ${delay}s" >&2 ;;
    esac
    sleep "${delay}"
    delay=$((delay * 3))
    attempt=$((attempt + 1))
  done
  echo "upload failed after 3 attempts" >&2
  return 1
}
