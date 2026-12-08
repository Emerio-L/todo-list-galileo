# Evidencias — Actividad 6

Ejecutar desde la raíz del proyecto. Marcar cada casilla solo al guardar una captura real. Docker está construido y el contenedor está healthy. Las casillas permanecen vacías hasta guardar las capturas.

## E01 — Aplicación TodoList v1.0 funcionando localmente
- [ ] Captura del navegador con título v1.0, URL y una tarea con ID, descripción, estado y fecha.
```powershell
Start-Process http://localhost:9090/
```
Mostrar también edición y estados si se solicitan. La ejecución actual corresponde al contenedor Docker en puerto 9090.

## E02 — mvn clean verify exitoso
- [ ] Captura del resumen de pruebas y BUILD SUCCESS.
```powershell
. ./scripts/dev-env.ps1
mvn clean verify
```

## E03 — Imagen Docker v1.0
- [ ] Captura con el repositorio público y la etiqueta seleccionada por el propietario.
```powershell
docker images
```
Imagen construida y verificada.

## E04 — Contenedor en ejecución
- [ ] Captura con el contenedor local y puerto 9090.
```powershell
docker ps
```
Contenedor iniciado y healthy.

## E05 — Logs y salud
- [ ] Captura del arranque sin errores críticos y salud UP.
```powershell
docker logs todo-list-galileo
curl.exe -f http://localhost:9090/actuator/health
```
Logs y salud comprobados en Docker.

## E06 — Swagger funcionando
- [ ] Captura de Swagger con endpoints desplegados.
```powershell
Start-Process http://localhost:9090/swagger-ui.html
```

## E07 — Historial y tag v1.0
- [ ] Captura del commit de cierre y tag v1.0.
```powershell
git log --oneline --decorate -5
git tag --list
```
Mostrar el commit de cierre y el tag v1.0 al finalizar esta fase.

## Fases posteriores
- [ ] Publicación Docker Hub de 1.0.
- [ ] Despliegue remoto y comprobación de salud en el destino autorizado.
- [ ] Desarrollo, pruebas e imagen 2.0.
- [ ] Actualización 1.0 → 2.0.
- [ ] Rollback 2.0 → 1.0.

No capturar credenciales ni pantallas de autenticación.
