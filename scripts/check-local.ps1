param([string]$BaseUrl = 'http://localhost:9090')
$ErrorActionPreference = 'Stop'
function Assert-Check($Condition, $Message) { if (-not $Condition) { throw $Message } }
$health = Invoke-RestMethod "$BaseUrl/actuator/health"
Assert-Check ($health.status -eq 'UP') 'Health no esta UP'
foreach ($route in '/', '/swagger-ui.html', '/v3/api-docs') {
    $response = Invoke-WebRequest "$BaseUrl$route"
    Assert-Check ($response.StatusCode -eq 200) "Fallo $route"
    Write-Output "$route HTTP 200"
}
$payload = @{ title = 'Verificacion automatica'; description = 'Tarea temporal de comprobacion'; status = 'PENDING'; type = 'WORK' } | ConvertTo-Json
$task = Invoke-RestMethod "$BaseUrl/api/v1/todos" -Method Post -ContentType 'application/json' -Body $payload
try {
    Assert-Check ($task.id -and $task.createdAt) 'Faltan ID o fecha de creacion'
    $payload = @{ title = 'Verificacion editada'; description = 'Descripcion actualizada'; status = 'IN_PROGRESS'; type = 'BUSINESS' } | ConvertTo-Json
    $updated = Invoke-RestMethod "$BaseUrl/api/v1/todos/$($task.id)" -Method Put -ContentType 'application/json' -Body $payload
    Assert-Check ($updated.title -eq 'Verificacion editada' -and $updated.description -eq 'Descripcion actualizada' -and $updated.status -eq 'IN_PROGRESS') 'PUT incorrecto'
    $completed = Invoke-RestMethod "$BaseUrl/api/v1/todos/$($task.id)/complete" -Method Patch
    Assert-Check ($completed.status -eq 'COMPLETED') 'Estado completado incorrecto'
    $tasks = @(Invoke-RestMethod "$BaseUrl/api/v1/todos")
    Assert-Check ($tasks.id -contains $task.id) 'La tarea no aparece en el listado'
} finally {
    Invoke-RestMethod "$BaseUrl/api/v1/todos/$($task.id)" -Method Delete
}
try {
    Invoke-RestMethod "$BaseUrl/api/v1/todos/$($task.id)" | Out-Null
    throw 'La tarea eliminada sigue disponible'
} catch {
    if (-not $_.Exception.Response -or [int]$_.Exception.Response.StatusCode -ne 404) { throw }
}
Write-Output 'PASS: salud, interfaz, Swagger y CRUD completo'
