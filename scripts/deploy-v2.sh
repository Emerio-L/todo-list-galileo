#!/usr/bin/env bash
set -euo pipefail
# Preparado para una fase futura; requiere imagen 2.0 publicada.
bash "$(dirname "$0")/deploy.sh" 2.0
