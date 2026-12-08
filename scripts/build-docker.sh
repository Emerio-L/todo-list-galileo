#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")/.."
docker build -t todo-list-galileo:1.0 .
