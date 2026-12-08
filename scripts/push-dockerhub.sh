#!/usr/bin/env sh
set -eu
docker push todo-list-galileo:1.0 || { echo 'Si falta autenticacion: INTERVENCIÓN DEL USUARIO: ejecutar docker login' >&2; exit 1; }
