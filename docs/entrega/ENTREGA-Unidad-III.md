---
title: "QuwiNotes — Entrega del Proyecto de Unidad III"
version: "3.0"
fecha: "2026-12-11"
autores: "Adriana Rafaela Laos González (2023077474) y Antony Piero Solorzano Zegarra (2023078696)"
---

# Datos de la entrega

| | |
|---|---|
| Curso | SI-784 Calidad y Pruebas de Software · Docente: Ing. Patrick Cuadros Quiroga |
| Integrantes (grupo de 2) | Adriana Rafaela Laos González (2023077474) · Antony Piero Solorzano Zegarra (2023078696) |
| Proyecto | **QuwiNotes** (antes TARE·IA): asistente académico Android que convierte apuntes, PDF, capturas y tareas del aula virtual en actividades con fecha, planes de estudio y recordatorios. Quwi, la mascota, acompaña la racha de estudio. |
| Repositorio del proyecto | https://github.com/Laos19/TareaIA |
| Asignación (Classroom) | https://classroom50.org/UPT-FAING-EPIS/si784-2026-ii/assignments/si784-2026-ii-proyecto/accept |
| Versión entregada | **v3.0.0**: https://github.com/Laos19/TareaIA/releases/tag/v3.0.0 |

# Enlaces

| Recurso | Enlace |
|---|---|
| APK de QuwiNotes (cada versión) | https://github.com/Laos19/TareaIA/releases/latest |
| Dashboard de utilización | https://tareia-dashboard.onrender.com (demo `admin@demo.tareia.pe` / `tareia2026`) |
| API REST · Swagger | https://tareia-api.onrender.com/api/health · https://tareia-api.onrender.com/api/docs |
| Documentación técnica (GitHub Pages) | https://laos19.github.io/TareaIA/ |
| Reporte de telemetría de utilización | [docs/telemetria/reporte-telemetria.md](../telemetria/reporte-telemetria.md) |
| Video de presentación y 50 videos de usuarios | [docs/evidencias/videos-usuarios.md](../evidencias/videos-usuarios.md) |
| Ejecuciones y reportes de todas las automatizaciones | https://github.com/Laos19/TareaIA/actions |

# Semana 1

| Indicación | Evidencia |
|---|---|
| Título | **QuwiNotes**: `README.md`, `docs/investigacion/problema-y-objetivos.md` |
| Problema detallado con fuentes | `docs/investigacion/problema-y-objetivos.md` (fuentes APA 7 con URL) y FD01 |
| Objetivos de investigación y de solución medibles | `docs/investigacion/problema-y-objetivos.md`: OI-1…OI-4 y OS-1…OS-7 con indicador, línea base, meta, instrumento y semana |
| FD01, FD02, FD03, FD04 | `docs/fd/` en Markdown, Word y PDF |
| Automatización del análisis estático (Sonar, Semgrep, Snyk) | [`sonarqube.yml`](../../.github/workflows/sonarqube.yml), [`semgrep.yml`](../../.github/workflows/semgrep.yml), [`snyk.yml`](../../.github/workflows/snyk.yml) |
| Pruebas unitarias y de mutación + reporte | `ci.yml` (API y dashboard con cobertura), `android.yml` (JVM, incluye `SelectorQuwiTest` y `AccesorioQuwiTest`), `mutacion.yml` (Stryker y Pitest). Artefactos `reporte-ci-pruebas`, `reporte-mutacion-*` |
| Pruebas de integración y de sistema + reporte | `ci.yml` e `infra.yml` contra PostgreSQL 16 migrado con Liquibase y servidor HTTP real |
| Pruebas de interfaz de usuario + reporte | `infra.yml` (Playwright, escritorio y móvil) y `android.yml` (Compose en emulador) |
| Pruebas de aceptación de usuario + reporte | `infra.yml` (Cucumber, Gherkin en español), carpeta `acceptance/` |
| Integrar con 3 aplicaciones **o** plugin con skills y agente | Las dos: Moodle (calendario ICS), Google Calendar, Firebase Auth (Google), Gemini y ML Kit; además servidor MCP + skill + agente para Claude Code. Ver [`docs/integraciones.md`](../integraciones.md) |

# Semanas 2, 3 y 4

| Indicación | Evidencia | Estado |
|---|---|---|
| 1 video de explicación/venta (máx. 10 min) | Guion por minuto: [`docs/evidencias/guion-video-presentacion.md`](../evidencias/guion-video-presentacion.md). Enlace en [`videos-usuarios.md`](../evidencias/videos-usuarios.md#video-principal) | Guion listo; grabación a cargo del equipo |
| 50 videos de estudiantes usando la app | Protocolo de grabación, consentimiento y registro de 50 filas en [`docs/evidencias/videos-usuarios.md`](../evidencias/videos-usuarios.md) | Registro listo; se completa a medida que se graban |
| Reporte de telemetría de utilización | Workflow [`telemetria.yml`](../../.github/workflows/telemetria.yml) (semanal y manual): inicia sesión como administrador en la API desplegada, refresca la vista materializada, lee `GET /api/dashboard` y genera [`docs/telemetria/reporte-telemetria.md`](../telemetria/reporte-telemetria.md) con indicadores, uso diario, funciones, pantallas, origen de las actividades y la lectura frente a OS-1, OS-3 y OS-7. Si la API no responde, usa un entorno efímero con los datos de demostración y lo dice en el reporte | Automatizado |

Telemetría de la app: `ObservadorUso` y `ColaTelemetria` (Android) envían eventos en lotes a `POST /api/eventos`.
No se guardan datos personales (`backend/src/dominio/privacidad.ts`). Las vistas `mv_uso_diario`, `v_uso_por_funcion`,
`v_uso_por_pantalla`, `v_origen_actividades` y `v_resumen_sesiones` alimentan el dashboard y el reporte.

# Novedades de la versión 3.0.0

- La app pasa a llamarse **QuwiNotes**, con un ícono nuevo: la cabeza de Quwi.
- **Quwi** es un cuy, naranja o turquesa, con 17 emociones. Se le pone uno de 6 accesorios (lentes redondos o cuadrados, corbata, casco, audífonos, auriculares) y el accesorio se adapta a la emoción.
- **Un solo widget de racha.** La imagen de Quwi cambia con la hora y con el estado de la racha: mañana, tarde, la racha peligra, última hora, racha perdida, ya estudió hoy.
- Al completar una tarea se suma un día a la racha y el widget se actualiza.
- Pruebas nuevas: `SelectorQuwiTest` (racha y emoción) y `AccesorioQuwiTest` (reglas de los accesorios).
- El reporte de telemetría ahora se genera solo (`telemetria.yml`).
- Diseño de la marca y la mascota: `docs/marca/quwi/v4/`.

# Rúbrica: dónde está cada criterio

| Criterio | Pts | Evidencia |
|---|---:|---|
| Problemática detallada y sustentada · objetivos medibles | 1 | `docs/investigacion/problema-y-objetivos.md` |
| Formatos FD01, FD02, FD03, FD04 | 2 | `docs/fd/` |
| Código fuente de la aplicación y base de datos en GitHub | 2 | `android/` (app QuwiNotes), `backend/`, `dashboard/`, `integrations/mcp/`, `db/changelog/` (Liquibase) |
| Contribuciones al proyecto (40–60 % = 1) | 1 | *Insights → Contributors* y `git shortlog -sn` del repositorio |
| Terraform + reporte de pruebas superadas + reporte de costos | 1 | `infra.yml`: fmt, validate, tflint, `terraform test`, checkov; pruebas en JUnit; Infracost (capa gratuita frente a AWS/Azure); plan/apply en Neon y Render |
| SonarQube con reporte de Bugs, Vulnerabilities y Security Hotspots | 2 | `sonarqube.yml` + `sonar-project.properties` (resumen en cada ejecución) |
| Semgrep y Snyk con reporte de hallazgos | 2 | `semgrep.yml` (SARIF en Code Scanning) y `snyk.yml` (dependencias npm y Gradle, código e IaC) |
| Release y despliegue en la infraestructura aprovisionada | 1 | `release.yml`: Release **v3.0.0** con el APK `quwinotes-android-3.0.0.apk`, API, dashboard y MCP; Liquibase en producción; deploy en Render; smoke test |
| README: diccionario de datos, ER, clases, componentes y despliegue | 1 | `README.md` (lo regenera `docs.yml`), `docs/diagramas/`, `docs/database/diccionario-de-datos.md` |
| GitHub Pages con el detalle de cada clase, método y propiedad | 1 | `pages.yml`: Dokka (Kotlin, incluye el paquete `com.tareia.app.quwi`) y TypeDoc (API, dashboard, MCP) |
| Presentación del proyecto | 2 | `docs/presentacion/` (diapositivas, guion de demo, [`speech-demo-quwinotes.pdf`](../presentacion/speech-demo-quwinotes.pdf)) y video de [`docs/evidencias/`](../evidencias/) |
| Resolución de preguntas | 2 | `docs/presentacion/banco-de-preguntas.md` y la sección de preguntas del speech |
| Dashboard de utilización del producto | 2 | `dashboard/` (web desplegada) y [reporte de telemetría](../telemetria/reporte-telemetria.md) generado cada semana |

# Pendientes del equipo

1. **Aceptar la asignación de Classroom** con la cuenta de GitHub de cada integrante (enlace de arriba) y unirse al mismo equipo. Cuando exista el repositorio de la asignación, se sube a él este mismo repositorio con todo su historial: `git push --mirror` o `scripts/classroom/subir-a-classroom.sh <url-del-repo>`.
2. **Contribuciones repartidas entre 40 % y 60 %.** Antony debe subir sus propios commits con su cuenta: por ejemplo, completar el registro de los 50 videos, el enlace del video y las firmas de los FD.
3. Grabar el video de presentación siguiendo el guion y reunir los 50 videos de usuarios.
4. **Cargar los secretos de despliegue.** En la ejecución de `release.yml` sobre `main` del 11/12, el despliegue se saltó las migraciones, los deploy hooks de Render y el smoke test, porque no hay secretos `LIQUIBASE_*`, `RENDER_DEPLOY_HOOK_*` ni la variable `API_URL`. Por eso el primer reporte de telemetría usó el entorno de demostración. Hay que cargarlos en *Settings → Secrets and variables → Actions* según `docs/automatizaciones.md` y volver a ejecutar `release.yml` y `telemetria.yml`. Para que el reporte use una cuenta administradora propia en vez de la demo, agregar `TELEMETRIA_EMAIL` y `TELEMETRIA_PASSWORD`.
