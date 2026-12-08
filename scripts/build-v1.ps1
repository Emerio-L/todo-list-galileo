$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/dev-env.ps1"
Push-Location "$PSScriptRoot/.."
try {
    mvn clean verify
    if ($LASTEXITCODE -ne 0) { throw 'Fallaron las pruebas Maven' }
    docker build -t todo-list-galileo:1.0 .
    if ($LASTEXITCODE -ne 0) { throw 'Fallo el build Docker' }
} finally { Pop-Location }
