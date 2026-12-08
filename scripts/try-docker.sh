#!/usr/bin/env sh
set -eu
docker run -d --name todo-list-galileo -p 9090:9090 todo-list-galileo:1.0
