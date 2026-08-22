# Luna17 · Registro de trabajo

## Auditoría

- [x] Localizar y clonar el repositorio móvil disponible.
- [x] Verificar el estado limpio del commit base `4ae2b8e81422307ba200d705b5182317e05ed218`.
- [x] Validar TypeScript y configuración Expo de la shell Android/WebView.
- [x] Confirmar que la web publicada sigue siendo la fuente de verdad de la APK.
- [ ] Obtener el proyecto fuente de la web fullstack o acceso editable equivalente.
- [ ] Obtener las 15 cartas originales existentes y sus metadatos.
- [ ] Obtener el script existente de marca de agua y el ZIP del Paquete de Estudio.
- [ ] Obtener las referencias privadas autorizadas de Floky, Rubí y el avatar.

## Mazo y activos

- [x] Consolidar el inventario operativo de las 78 cartas y el mapa provisional de archivos; el cotejo con los activos existentes sigue pendiente.
- [ ] Crear y validar una carta piloto normal antes de ampliar la producción visual.
- [x] Crear y comprobar un validador mecánico de formato y trazabilidad que complemente la revisión visual humana.
- [ ] Completar los Arcanos Mayores pendientes según el inventario real.
- [ ] Crear los 56 Arcanos Menores originales.
- [ ] Definir las asignaciones personalizadas aprobadas para Floky, Rubí y avatar.
- [ ] Generar solo las versiones personalizadas con referencias privadas autorizadas.
- [x] Crear y comprobar un reemplazo aislado del script de marca de agua, ya que el script original no está disponible.
- [ ] Aplicar la marca Luna17 de forma determinista después de la validación visual.

## Integración y publicación

- [ ] Integrar únicamente activos validados en la web fuente.
- [x] Preparar y verificar el borrador del Paquete de Estudio con el método propio y sin activos finales.
- [ ] Actualizar el Paquete de Estudio con los activos finales y método propio.
- [ ] Ejecutar los 44 tests existentes tras cada bloque integrado.
- [ ] Ejecutar comprobación TypeScript, build y revisión responsive de la web.
- [x] Compilar la APK release mediante GitHub Actions; ejecución `32138256060` exitosa sobre el commit `4ae2b8e81422307ba200d705b5182317e05ed218`.
- [x] Actualizar y validar la acción Java del flujo Android; ejecución `32140116782` exitosa sin la advertencia de deprecación de Java.
- [ ] Descargar y validar localmente el binario de la APK; bloqueado por tiempos de espera TLS al recuperar el artefacto de GitHub.
- [ ] Comprobar la APK en un dispositivo Android real.
- [ ] Activar el cron de métricas a las 22:00 de Madrid solo con confirmación explícita.
- [ ] Activar cualquier flujo Bizum solo con precio e instrucciones explícitas.

## Verificación de caché y temporales en CI

- [x] Añadir un inventario no destructivo de caché y temporales al flujo de pruebas principal.
- [x] Validar el script y el archivo de workflow sin alterar la compilación APK ni las pruebas existentes.
- [ ] Confirmar la ejecución CI tras publicar el cambio.
