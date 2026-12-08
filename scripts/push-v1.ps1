$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/dev-env.ps1"
docker push todo-list-galileo:1.0
if ($LASTEXITCODE -ne 0) { throw 'Push fallido. Si falta autenticacion: INTERVENCIÓN DEL USUARIO: ejecutar docker login' }
