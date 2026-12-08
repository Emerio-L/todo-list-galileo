# Revisión del proyecto TodoList Galileo

## Resultado general

La aplicación fue revisada sobre la versión local preparada para publicar en GitHub. Se conservaron el diseño y la arquitectura existentes, incorporando tipos de tarea, resumen de estados, detalles y persistencia H2 en archivo.

Repositorio: https://github.com/Emerio-L/todo-list-galileo

## Tecnologías utilizadas

- Java 21 y Spring Boot 3.3.5.
- Spring Web, Spring Data JPA y Bean Validation.
- H2 Database 2.2.224, configurada por defecto en `./data/todolistdb`.
- Maven, JUnit, Spring Boot Test, MockMvc y JaCoCo.
- HTML, CSS y JavaScript nativo.
- OpenAPI/Swagger para documentar la API REST.

## Arquitectura

El backend sigue una arquitectura por capas: controlador REST, servicio, repositorio JPA, entidades y DTOs. La interfaz estática es servida por Spring Boot y consume `/api/v1/todos`. H2 usa almacenamiento en archivo para conservar los datos al cerrar el navegador y reiniciar Spring Boot.

## Estructura principal

```text
src/main/java/com/galileo/todolist/
├── controller/       API REST y manejo HTTP
├── dto/              solicitudes y respuestas
├── exception/        errores de API
├── model/            Todo, TodoStatus y TodoType
├── repository/       repositorio JPA
└── service/          reglas de negocio y mapeo
src/main/resources/
├── application.yml
└── static/            HTML, CSS y JavaScript
src/test/java/         pruebas de integración
capturas/              evidencias visuales reales
postman/               colección de pruebas de API
jmeter/                planes funcionales y de rendimiento
```

## Funcionalidades implementadas

- Crear, listar, buscar, filtrar, editar, completar y eliminar tareas.
- Descripción obligatoria.
- Tipo obligatorio: Trabajo (`WORK`), Casa (`HOME`) o Negocios (`BUSINESS`).
- Tipo visible en formulario, listado, edición y detalles.
- Resumen independiente del filtro con total, pendientes, en progreso y completadas.
- Detalle de tarea con nombre, descripción, tipo, estado y fecha límite.
- Persistencia H2 en archivo, con `data/` excluido del repositorio.
- Validación de entradas y respuestas de error HTTP.
- Diseño responsive verificado en viewport de 390x844.

## Resultados reales de las pruebas

Comando ejecutado:

```powershell
mvn clean verify
```

Resultado observado: `BUILD SUCCESS`.

- Tests ejecutados: 5.
- Fallos: 0.
- Errores: 0.
- Omitidos: 0.
- JaCoCo generó el reporte de cobertura.
- Se generó `target/todo-list-app-0.0.1-SNAPSHOT.jar`.

También se comprobó manualmente la creación con tipo y descripción, el listado, los contadores, la edición/actualización, el detalle, los filtros, la eliminación y la validación de campos obligatorios.

### Persistencia comprobada

Se creó una tarea de prueba mediante la API, se detuvo Spring Boot, se inició nuevamente y la tarea volvió a aparecer desde `jdbc:h2:file:./data/todolistdb`. Después se eliminó la tarea de prueba.

### Evidencias visuales

- `capturas/01-inicio.png`: inicio y resumen.
- `capturas/02-agregar-tarea.png`: formulario de agregar tarea.
- `capturas/03-listado.png`: tarea en el listado y contadores.
- `capturas/04-detalles.png`: diálogo de detalles.

## Instalación y ejecución

Requisitos: JDK 21 y Maven 3.9 o superior.

```powershell
cd todolist-24000223
mvn clean verify
mvn spring-boot:run
```

Abrir `http://localhost:9090/`. Para ejecutar el JAR:

```powershell
java -jar target/todo-list-app-0.0.1-SNAPSHOT.jar
```

El archivo de datos se crea en `./data/todolistdb`. Puede cambiarse con `DB_URL` sin incluir credenciales en el repositorio.

## Higiene de la entrega

La entrega excluye `.git`, `node_modules`, `target`, `data`, archivos `.env` reales, credenciales y tokens. No se incluyen datos personales.
