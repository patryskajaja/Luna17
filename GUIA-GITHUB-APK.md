# Compilar Luna17 Web con GitHub Actions

Este proyecto incluye `.github/workflows/build-android-apk.yml`. El flujo no usa claves API ni modifica la web publicada: instala dependencias, genera el proyecto Android, compila una APK release y la guarda como artefacto durante 14 días.

## 1. Crear el repositorio desde el teléfono

En GitHub, crea un repositorio nuevo, por ejemplo `luna17-mobile`. Déjalo privado si no quieres publicar el código. Descarga el ZIP del proyecto, descomprímelo si tu gestor lo permite y sube todos los archivos manteniendo la carpeta `.github/workflows/`.

Si GitHub no muestra archivos que empiezan por punto, activa la opción para mostrar archivos ocultos o utiliza la aplicación móvil/web de GitHub para subir el archivo `build-android-apk.yml` dentro de `.github/workflows/`.

## 2. Ejecutar la compilación

Abre el repositorio en GitHub, entra en **Actions**, selecciona **Build Luna17 Android APK** y pulsa **Run workflow**. Elige la rama `main` y confirma. No hace falta crear secretos ni añadir una tarjeta.

También se ejecutará automáticamente al hacer push a `main`.

## 3. Descargar la APK

Cuando el trabajo termine con un símbolo verde, abre la ejecución, baja hasta **Artifacts** y descarga `luna17-android-apk`. Descomprime ese archivo y abre `app-release.apk` en el teléfono.

Android puede pedir permiso para instalar aplicaciones desconocidas al gestor de archivos o al navegador. Actívalo solo para esa aplicación y vuelve a instalar.

## 4. Si falla

Abre la ejecución fallida y consulta el paso marcado en rojo. Los problemas de dependencias aparecen en **Install JavaScript dependencies**; los problemas de Android aparecen en **Build release APK**. No compartas contraseñas, códigos de verificación ni claves API en incidencias o capturas.

La compilación en GitHub puede estar sujeta a los límites vigentes de la cuenta y del repositorio. El workflow no activa servicios de pago ni contiene credenciales.
