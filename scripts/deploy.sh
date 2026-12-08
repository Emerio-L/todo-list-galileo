#!/usr/bin/env bash
set -euo pipefail
version="${1:-1.0}"
case "$version" in 1.0|2.0) ;; *) echo 'Version permitida: 1.0 o 2.0' >&2; exit 1;; esac
image="todo-list-galileo:$version"
name=todo-list-galileo
# Ejecutar manualmente en el servidor, despues de autenticar SSH.
# H2 en memoria: reemplazar el contenedor elimina sus tareas.
docker pull "$image"
if docker container inspect "$name" >/dev/null 2>&1; then
  current=$(docker inspect --format '{{.Config.Image}}' "$name")
  case "$current" in todo-list-galileo:*) ;; *) echo 'El contenedor no pertenece a este proyecto' >&2; exit 1;; esac
  docker stop "$name"
  docker rm "$name"
fi
docker run -d --name "$name" --restart unless-stopped -p 9090:9090 "$image"
for attempt in {1..60}; do
  if curl --fail --silent http://localhost:9090/actuator/health | grep -q '"UP"'; then
    docker ps --filter "name=^/${name}$"
    exit 0
  fi
  sleep 2
done
docker logs --tail 100 "$name"
echo 'La aplicacion no paso el control de salud' >&2
exit 1
