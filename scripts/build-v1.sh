#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mvn clean verify
bash scripts/build-docker.sh
