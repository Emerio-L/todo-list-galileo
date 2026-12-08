$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/dev-env.ps1"
docker run -d --name todo-list-galileo -p 9090:9090 todo-list-galileo:1.0
if ($LASTEXITCODE -ne 0) { throw 'No se pudo iniciar el contenedor. Revise el puerto y nombre existentes.' }
