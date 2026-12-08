#!/usr/bin/env sh
set -eu

IMAGE_NAME="${IMAGE_NAME:-todo-list-galileo}"
IMAGE_TAG="${IMAGE_TAG:-1.0}"
SEVERITY="${TRIVY_SEVERITY:-HIGH,CRITICAL}"

trivy image --severity "${SEVERITY}" --ignore-unfixed --exit-code 1 "${IMAGE_NAME}:${IMAGE_TAG}"

#trivy fs --scanners vuln,secret .
#trivy image --severity HIGH,CRITICAL mi-app:1.0
