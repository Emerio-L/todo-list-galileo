#!/usr/bin/env sh
set -eu

if ! command -v jmeter >/dev/null 2>&1; then
  echo "Error: JMeter no esta instalado o no esta en el PATH." >&2
  echo "Instala Apache JMeter y vuelve a ejecutar este script." >&2
  exit 1
fi

BASE_HOST="${BASE_HOST:-localhost}"
BASE_PORT="${BASE_PORT:-9090}"
USERS="${USERS:-25}"
RAMP_UP="${RAMP_UP:-15}"
DURATION="${DURATION:-60}"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"
RESULT_FILE="jmeter/results/performance-${TIMESTAMP}.jtl"
REPORT_DIR="jmeter/reports/performance-${TIMESTAMP}"

mkdir -p jmeter/results jmeter/reports

jmeter -n \
  -t jmeter/performance/todo-performance.jmx \
  -l "${RESULT_FILE}" \
  -e \
  -o "${REPORT_DIR}" \
  -JBASE_HOST="${BASE_HOST}" \
  -JBASE_PORT="${BASE_PORT}" \
  -JUSERS="${USERS}" \
  -JRAMP_UP="${RAMP_UP}" \
  -JDURATION="${DURATION}"

python3 scripts/generate-jmeter-dashboard.py \
  "${RESULT_FILE}" \
  "${REPORT_DIR}/student-report.html" \
  "Todo List - Reporte De Rendimiento"

echo "Usuarios: ${USERS}"
echo "Ramp-up segundos: ${RAMP_UP}"
echo "Duracion segundos: ${DURATION}"
echo "Resultados JTL: ${RESULT_FILE}"
echo "Reporte JMeter HTML: ${REPORT_DIR}/index.html"
echo "Reporte visual para alumnos: ${REPORT_DIR}/student-report.html"
