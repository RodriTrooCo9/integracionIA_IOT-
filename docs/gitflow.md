# GitFlow y publicaciones

| Rama | Origen | Pull request |
| --- | --- | --- |
| `feature/<tema>` | `develop` | Hacia `develop` |
| `release/<x.y.z>` | `develop` | Hacia `main` y luego retorno a `develop` |
| `hotfix/<x.y.z>` | `main` | Hacia `main` y luego retorno a `develop` |

Usar commits de merge para mantener el vínculo entre ambas ramas permanentes. En el PR de release, actualizar `VERSION` y `CHANGELOG.md`. Incrementar la versión menor para funcionalidades compatibles, la revisión para correcciones compatibles y la versión mayor para cambios incompatibles en la API pública estable. Durante la fase `0.y.z` se documentan los cambios incompatibles en cada versión menor.

Los PR hacia `main` y `develop` ejecutan validación estática, tests aislados con SQLite, compilación ESP32 y construcción de la imagen FastAPI. Los checks no conectan hardware. La suite `tests_e2e/` requiere un entorno independiente y se ejecuta fuera del pipeline de integración.

Tras el merge del PR de release, etiquetar el commit de `main` con un tag anotado `vX.Y.Z`. El workflow valida el tag y su correspondencia con `VERSION`, empaqueta los archivos versionados y publica el release con notas de GitHub. Conservar los tags históricos. Enviar el commit de publicación de vuelta a `develop` por PR.
