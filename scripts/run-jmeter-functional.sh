#!/usr/bin/env sh
set -eu

if ! command -v jmeter >/dev/null 2>&1; then
  echo "Error: JMeter no esta instalado o no esta en el PATH." >&2
  echo "Instala Apache JMeter y vuelve a ejecutar este script." >&2
  exit 1
fi

BASE_HOST="${BASE_HOST:-localhost}"
BASE_PORT="${BASE_PORT:-9090}"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"
RESULT_FILE="jmeter/results/functional-${TIMESTAMP}.jtl"
REPORT_DIR="jmeter/reports/functional-${TIMESTAMP}"

mkdir -p jmeter/results jmeter/reports

jmeter -n \
  -t jmeter/functional/todo-functional.jmx \
  -l "${RESULT_FILE}" \
  -e \
  -o "${REPORT_DIR}" \
  -JBASE_HOST="${BASE_HOST}" \
  -JBASE_PORT="${BASE_PORT}"

python3 scripts/generate-jmeter-dashboard.py \
  "${RESULT_FILE}" \
  "${REPORT_DIR}/student-report.html" \
  "Todo List - Reporte Funcional"

echo "Resultados JTL: ${RESULT_FILE}"
echo "Reporte JMeter HTML: ${REPORT_DIR}/index.html"
echo "Reporte visual para alumnos: ${REPORT_DIR}/student-report.html"
