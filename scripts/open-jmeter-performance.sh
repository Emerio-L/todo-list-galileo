#!/usr/bin/env sh
set -eu

if ! command -v jmeter >/dev/null 2>&1; then
  echo "Error: JMeter no esta instalado o no esta en el PATH." >&2
  exit 1
fi

jmeter -t jmeter/performance/todo-performance.jmx
