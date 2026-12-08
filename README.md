# TodoList v2.0 — Actividad 6

Aplicación académica de lista de tareas con API REST y una interfaz web responsive.

## Versión 2.0

La versión 2.0 agrega búsqueda instantánea por título o descripción y filtro por estado (`Todos`, `Pendiente`, `En progreso`, `Completada`) directamente en la interfaz. La API y el CRUD de v1.0 se mantienen.

La etiqueta de imagen Docker queda a elección del propietario.

Aplicación para crear, listar, editar y eliminar tareas con ID, título, descripción obligatoria, tipo (`WORK`, `HOME`, `BUSINESS`), estado y fecha de creación. Incluye resumen automático, detalles, interfaz responsive en español, API REST, Swagger y fecha límite opcional. Conserva Spring Boot 3.3.5, Java 21, JPA y H2.

## Procedencia y alcance

La estructura inicial se basa en el [repositorio de ejemplo proporcionado por el docente](https://github.com/retana/todo-list-app), revisión `11c249c6511d31cacd09cc3af709cff68279f948`, y fue adaptada para la actividad de implementación. La API, entidades, DTO, repositorio, servicio, pruebas originales y herramientas JMeter/Postman proceden de esa base; no se atribuyen al estudiante como código original. La adaptación incorpora interfaz web, configuración externa, automatización y documentación académica. Se inicializó un historial Git independiente.

## Requisitos y ejecución local

Java 21, Maven 3.9+, Git y Docker Desktop con motor Linux para contenedores.
Desde la raíz del proyecto, en PowerShell:

```powershell
. ./scripts/dev-env.ps1
java -version
mvn -version
docker --version
mvn clean verify
mvn spring-boot:run
```

`dev-env.ps1` detecta Java 21 y Maven descargados en `../.tools` de este equipo; en otro equipo instala los requisitos y usa su PATH. No modifica permanentemente el sistema.

Alternativa después de compilar:

```powershell
java -jar target/todo-list-app-0.0.1-SNAPSHOT.jar
```

Interfaz: http://localhost:9090/ · Swagger: http://localhost:9090/swagger-ui.html · Salud: http://localhost:9090/actuator/health

## Docker: construcción y ejecución

El Dockerfile conserva dos etapas, Java 21, usuario sin privilegios y comprobación de salud. El build Maven dentro de Docker omite pruebas porque el flujo las ejecuta previamente con `mvn clean verify`.

```powershell
./scripts/build-v1.ps1
docker images
docker run -d --name todo-list-galileo -p 9090:9090 todo-list-galileo:1.0
docker ps
docker logs todo-list-galileo
curl.exe -f http://localhost:9090/actuator/health
```

Para comprobar salud, interfaz, Swagger y CRUD: `./scripts/check-local.ps1`. La comprobación elimina su propia tarea temporal.

Comando de construcción exacto: `docker build -t todo-list-galileo:1.0 .`.
El puerto 9090 debe estar libre: detén primero la ejecución Maven/JAR si vas a iniciar Docker. `scripts/run-v1.ps1` ejecuta el mismo comando de inicio y no borra contenedores existentes.

## Docker Hub

Publicación pendiente hasta disponer de imagen y autenticación. El usuario debe ejecutar personalmente:

```powershell
docker login
```

Después:

```powershell
./scripts/push-v1.ps1
```

No se guardan credenciales en el proyecto. Los scripts no ejecutan `docker login`.

## Variables de entorno

| Variable | Valor predeterminado | Uso |
|---|---|---|
| SERVER_PORT | 9090 | Puerto HTTP interno |
| DB_URL | jdbc:h2:file:./data/todolistdb;DB_CLOSE_ON_EXIT=FALSE | Conexión H2 |
| DB_USERNAME | sa | Usuario local de H2 |
| DB_PASSWORD | vacío | Solo proporcionar externamente si se configura |
| H2_CONSOLE_ENABLED | false | Habilita consola de diagnóstico |
| H2_WEB_ALLOW_OTHERS | false | Permite acceso externo a la consola |
| DDL_AUTO | update | Gestión del esquema |

`.env.example` contiene configuración sin secretos. Spring Boot no carga archivos `.env` automáticamente. Configura variables en la sesión PowerShell, por ejemplo `$env:SERVER_PORT='9090'`, o utiliza `docker run --env-file .env.example ...` con los mismos nombre, puertos e imagen del comando anterior. Si cambias el puerto interno, cambia también el mapeo Docker; el HEALTHCHECK respeta SERVER_PORT.

**Persistencia:** H2 usa almacenamiento en archivo por defecto en `./data/todolistdb`. Las tareas permanecen después de recargar el navegador, cerrar el navegador y reiniciar Spring Boot. Configura `DB_URL` si necesitas otra ubicación; la carpeta `data/` está excluida de Git.

## Endpoints

| Método | Ruta | Función |
|---|---|---|
| GET | /api/v1/todos | Lista; admite `?status=PENDING` |
| GET | /api/v1/todos/{id} | Busca por ID |
| POST | /api/v1/todos | Crea |
| PUT | /api/v1/todos/{id} | Reemplaza campos editables |
| PATCH | /api/v1/todos/{id} | Actualiza parcialmente |
| PATCH | /api/v1/todos/{id}/complete | Completa |
| DELETE | /api/v1/todos/{id} | Elimina |
| GET | /actuator/health | Salud |
| GET | /v3/api-docs | OpenAPI |

Estados API: `PENDING`, `IN_PROGRESS`, `COMPLETED`. La interfaz muestra PENDIENTE, EN PROGRESO y COMPLETADA. Título obligatorio: máximo 120 caracteres; descripción: máximo 500. ID y fechas de creación/actualización los genera el servidor.

Ejemplo PowerShell:

```powershell
$body = @{title='Preparar entrega';description='Verificar actividad 6';status='PENDING';type='WORK'} | ConvertTo-Json
Invoke-RestMethod http://localhost:9090/api/v1/todos -Method Post -ContentType 'application/json' -Body $body
```

Se conservan la colección `postman/` y los planes `jmeter/`. Sus herramientas son opcionales y su ejecución no se da por realizada. Los reportes heredados no constituyen evidencias de esta adaptación.

## Despliegue remoto — pendiente, no ejecutado

Un despliegue remoto requiere Docker Linux, puerto habilitado y credenciales SSH introducidas manualmente. No se incluyen destinos ni credenciales en este repositorio.

```powershell
$SshUser = Read-Host 'Usuario SSH del servidor'
scp ./scripts/deploy*.sh ./scripts/rollback-v1.sh "${SshUser}@<servidor>:~/"
ssh "${SshUser}@<servidor>"
```

En la sesión Linux, cuando se autorice esa fase:

```bash
bash ~/deploy-v1.sh
curl -f http://localhost:9090/actuator/health
```

Los scripts descargan la imagen antes de detener el contenedor y verifican su pertenencia al proyecto. Luego lo reemplazan y esperan salud. Si falla la nueva versión, muestran logs y terminan con error; el rollback es explícito. No modifican otros contenedores.

## Actualización y rollback — preparados, no ejecutados

Cuando se desarrolle una nueva imagen, pruebe y publique:

```bash
bash ~/deploy-v2.sh
# Regresar al software 1.0:
bash ~/rollback-v1.sh
```

Ambos usan puerto 9090 y un nombre de contenedor definido por el propietario.

## Publicación web

GitHub Pages solo sirve contenido estático y no ejecuta el backend Spring Boot ni la base H2. Por ello, publicar este repositorio en Pages no constituye por sí solo una demo funcional. Para una URL pública operativa se necesita desplegar el backend en un servicio compatible y configurar la interfaz para consumir esa URL.

## Git y evidencias

Validaciones de fase 1: Maven con 4 pruebas exitosas; build Docker exitoso; contenedor healthy; salud, Swagger y CRUD comprobados. Cierre de versión:

```powershell
git add .
git commit -m "TodoList v1.0 - version inicial para implementacion"
git tag v1.0
git log --oneline --decorate -5
git tag --list
```

Consulta `EVIDENCIAS.md` y `DOCUMENTACION-ACTIVIDAD-6.md` para el estado real y las capturas. No considerar un comando preparado como una ejecución exitosa.
