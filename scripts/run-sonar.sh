#!/usr/bin/env sh
set -eu

SONAR_HOST_URL="${SONAR_HOST_URL:-http://localhost:9000}"

if [ -z "${SONAR_TOKEN:-}" ]; then
  echo "Error: define SONAR_TOKEN con un token de tu SonarQube local." >&2
  echo "Ejemplo: SONAR_TOKEN=xxxxx ./scripts/run-sonar.sh" >&2
  exit 1
fi

mvn -B clean verify sonar:sonar \
  -Dsonar.host.url="${SONAR_HOST_URL}" \
  -Dsonar.token="${SONAR_TOKEN}"
