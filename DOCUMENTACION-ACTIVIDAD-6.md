# Documentación — Actividad 6

Documento de referencia local. No contiene identificadores del estudiante ni destinos de despliegue.

## Desarrollo

Base docente: https://github.com/retana/todo-list-app, revisión 11c249c6511d31cacd09cc3af709cff68279f948. Se analizó controller, service, repository, DTO, entidad, enum, configuración, Dockerfile, Maven, pruebas y herramientas auxiliares antes de adaptar la aplicación.

Se conserva la API Spring Boot/Java 21/H2. La interfaz estática agrega creación, listado, edición y eliminación con confirmación; representa los tres estados en español. Muestra ID y fecha de creación y mantiene fecha límite opcional. No agrega prioridad.

Comprobaciones realizadas el 14 de septiembre de 2026:
- Pruebas originales: 2 ejecutadas, 0 fallos, 0 errores (Java 22 disponible inicialmente).
- Verificación final con Java 21.0.12.1 y Maven 3.9.9: 4 pruebas, 0 fallos, 0 errores; BUILD SUCCESS.
- Se corrigió una aserción de prueba para comparar la fecha leída de H2 antes y después de editar, respetando su precisión temporal.
- JAR arrancado en puerto 9090; GET /, /actuator/health, /swagger-ui.html y /v3/api-docs: HTTP 200.
- Navegador: crear, editar título/descripción/estado, completar y eliminar: verificados. Swagger cargado con sus endpoints. Diseño móvil revisado a 390 × 844 y vista de escritorio restaurada.
- Los registros técnicos locales están en verification/ (excluido de Git).

## Git

Se eliminó únicamente .git de la copia recién clonada y se inicializó un repositorio independiente. No se modificó el historial del proyecto padre. Se prepara el cierre con el mensaje solicitado y tag v1.0 tras pasar las comprobaciones Docker. Consultar git log y git tag para el identificador del commit.

## Docker

Dockerfile multietapa heredado, Java 21 y usuario no root. Se adaptó HEALTHCHECK a SERVER_PORT y se agregó .dockerignore.
La etiqueta de imagen queda a elección del propietario.
Docker Desktop y el motor local fueron comprobados en la fase anterior. Los identificadores de imagen y contenedor se omiten de esta copia pública.

## Implementación local

Aplicación ejecutada como JAR en http://localhost:9090/. Salud y Swagger comprobados. Después se detuvo el JAR y se inició el contenedor Docker. El script check-local.ps1 pasó contra Docker: salud UP, interfaz, Swagger, OpenAPI y CRUD completo, con eliminación de la tarea temporal. H2 en memoria pierde datos al reiniciar.

## Docker Hub

Pendiente. No se ha publicado ninguna imagen ni ejecutado docker login. La autenticación debe realizarla el propietario personalmente.

## Implementación remota

Pendiente y no autorizada para ejecución en esta fase. No se conserva ningún destino ni credencial SSH.

## Versión 2.0

No desarrollada. La prioridad se reserva para una futura versión.

## Actualización

Procedimiento preparado: publicar imagen 2.0 y ejecutar deploy-v2.sh en el servidor. Requiere pruebas previas; no existe evidencia de ejecución. El script descarga antes de reemplazar el contenedor y espera salud.

## Rollback

Procedimiento preparado: rollback-v1.sh recupera una etiqueta anterior. No ejecutado. Recupera la versión del software; no restaura datos H2 en memoria.

## Buenas prácticas

Variables de entorno con defaults; secretos fuera del proyecto; .env ignorado; consola H2 deshabilitada por defecto y configurable; usuario Docker sin privilegios; imágenes con tag explícito; pruebas antes de build; atribución al docente; scripts limitados al contenedor propio. Se retiró una credencial incrustada de un script heredado antes de cualquier commit. Los informes heredados no se presentan como resultados nuevos.

## Preguntas de análisis — respuestas preliminares

1. **¿Por qué Docker?** Empaqueta aplicación y runtime para repetir el despliegue sin instalar Java en cada servidor.
2. **¿Imagen y contenedor?** La imagen es el paquete; el contenedor es una instancia en ejecución.
3. **¿Por qué variables de entorno?** Separan configuración del código y permiten cambiar puertos/conexiones sin recompilar.
4. **¿Para qué los tags?** Identifican las versiones a desplegar. No sobrescribir 1.0 cuando se publique 2.0; un digest ofrece identificación inmutable adicional.
5. **¿Qué valida health?** El estado reportado por Actuator, incluyendo la conexión a la base; no sustituye las pruebas funcionales completas.
6. **¿Qué limita el rollback?** Puede revertir software, pero los datos y cambios de esquema necesitan una estrategia compatible y respaldos.
7. **¿Qué falta para producción?** Evaluar autenticación/autorización, TLS, persistencia y backups, dependencias y observabilidad. No se afirma que esta aplicación académica tenga esos controles.

Estas respuestas son preliminares: no se proporcionó un cuestionario oficial para adaptar su redacción.

## Evidencias

Checklist y comandos exactos en EVIDENCIAS.md. E01–E07 corresponden a la fase local: aplicación, Maven, imagen, contenedor, logs, Swagger y cierre Git. Las fases remotas no se han ejecutado.
