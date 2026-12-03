# Guía de publicación y verificación

1. Crear en GitHub un repositorio público vacío llamado `proyecto-final-automation-testing-ezequiel-de-la-torre-lasala` (sin README inicial).
2. Descomprimir este proyecto. Abrir PowerShell dentro de la carpeta y comprobar `git status` si se utiliza el historial incluido mediante el archivo bundle.
3. Para conservar el historial de la preentrega, alternativa recomendada: clonar el repositorio original en otra carpeta, cambiar su remoto al nuevo repositorio y copiar los archivos del proyecto final por etapas (no copiar `.git`). Eliminar el test antiguo y las utilidades obsoletas para evitar duplicados. Conservar el historial original; no modificar el remoto de la preentrega.
4. Si se empieza desde este ZIP sin historial original, usar estos comandos para publicar el historial de desarrollo generado en el bundle adjunto (si se entregó): `git clone proyecto-final.bundle proyecto-final`, entrar a la carpeta, `git remote set-url origin https://github.com/zequiiii10/proyecto-final-automation-testing-ezequiel-de-la-torre-lasala.git`, `git push -u origin main`. Para publicar también las ramas, usar `git push origin 'refs/remotes/origin/feature/*:refs/heads/feature/*'` únicamente si existen referencias remotas de esas ramas; alternativamente consultar `git branch -a` y publicar las ramas individualmente.
5. Instalar dependencias y ejecutar `python -m pytest --headless`. Esperar 16 pruebas recolectadas. Revisar resultados reales, no asumir que todas pasan.
6. Abrir reporte HTML y verificar duración, estados y logs. Para verificar capturas, modificar temporalmente una assertion UI para que falle, ejecutar esa prueba y revisar PNG y HTML; restaurar inmediatamente la assertion y volver a ejecutar.
7. Comprobar GitHub Actions y descargar artefactos de la ejecución.
8. Entregar el enlace público del repositorio cuando las validaciones estén completas.

El historial generado corresponde a la construcción de esta versión, no a ejecuciones de pruebas ni al historial original de la preentrega. No se han publicado cambios en GitHub.
