# Pruebas Con JMeter

Esta carpeta contiene pruebas funcionales y de rendimiento para la API Todo List.

## Archivos

- `functional/todo-functional.jmx`: flujo funcional completo con aserciones.
- `performance/todo-performance.jmx`: prueba de carga parametrizable.
- `results/`: aqui se guardan archivos `.jtl`.
- `reports/`: aqui se generan dashboards HTML.

## Preparacion

Levantar la API:

```sh
mvn spring-boot:run
```

La API debe responder en:

```text
http://localhost:9090
```

## Abrir En JMeter GUI

Plan funcional:

```sh
./scripts/open-jmeter-functional.sh
```

Plan de rendimiento:

```sh
./scripts/open-jmeter-performance.sh
```

Alternativa manual:

1. Ejecutar `jmeter`
2. Ir a `File > Open`
3. Seleccionar `jmeter/functional/todo-functional.jmx` o `jmeter/performance/todo-performance.jmx`

En la GUI se pueden revisar los endpoints, aserciones y listeners visuales.

## Ejecutar Y Generar Reporte HTML

Funcional:

```sh
./scripts/run-jmeter-functional.sh
```

Rendimiento:

```sh
./scripts/run-jmeter-performance.sh
```

Rendimiento con parametros:

```sh
USERS=50 RAMP_UP=30 DURATION=120 ./scripts/run-jmeter-performance.sh
```

Despues de ejecutar, abrir:

```text
jmeter/reports/<nombre-del-reporte>/index.html
```

Tambien se genera un reporte visual mas simple para alumnos:

```text
jmeter/reports/<nombre-del-reporte>/student-report.html
```

`index.html` es el dashboard nativo de JMeter. `student-report.html` es el reporte recomendado para presentar en clase.

## Variables

- `BASE_HOST`: host de la API. Valor por defecto: `localhost`.
- `BASE_PORT`: puerto de la API. Valor por defecto: `9090`.
- `USERS`: usuarios concurrentes para rendimiento. Valor por defecto: `25`.
- `RAMP_UP`: segundos para levantar todos los usuarios. Valor por defecto: `15`.
- `DURATION`: duracion total en segundos. Valor por defecto: `60`.

## Lectura Rapida De Resultados

- `Error %`: debe estar cerca de `0.00%`.
- `Average`: tiempo promedio de respuesta.
- `Throughput`: cantidad de peticiones procesadas.
- `p90`, `p95`, `p99`: percentiles de latencia.
