#!/usr/bin/env bash
set -euo pipefail

if [[ "${GITHUB_REF:-}" == refs/tags/v* ]]; then
  VERSION="${GITHUB_REF#refs/tags/v}"
elif [[ -n "${GIT_TAG:-}" ]]; then
  VERSION="${GIT_TAG#v}"
else
  NEXT_VERSION=$(grep -m1 '<version>' pom.xml | sed -E 's/.*<version>([^<]+)<\/version>.*/\1/')
  SHORT_SHA=$(git rev-parse --short=12 HEAD)
  VERSION="${NEXT_VERSION%-SNAPSHOT}-${SHORT_SHA}"
fi

echo "VERSION=${VERSION}"
echo "SHORT_SHA=$(git rev-parse --short=12 HEAD)"
echo "BUILD_NUMBER=${GITHUB_RUN_NUMBER:-0}"
