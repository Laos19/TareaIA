# Reporte de telemetría de utilización — QuwiNotes

> Generado automáticamente el **2026-12-11 17:32 UTC** por el workflow `telemetria.yml`.
> Fuente de datos: **entorno efímero de CI con datos de demostración (la API de producción no respondió)** (`GET /api/dashboard`, vistas de PostgreSQL alimentadas por los eventos que envía la app).
> La telemetría no guarda datos personales: solo tipo de evento, pantalla y fecha (ver `backend/src/dominio/privacidad.ts`).

## 1. Indicadores clave

| Indicador | Valor |
|---|---:|
| Estudiantes registrados | 1 |
| Estudiantes activos (últimos 7 días) | 2 |
| Tasa de actividad semanal | 200.0 % |
| Sesiones (últimos 7 días) | 13 |
| Duración media de sesión | 25.6 min |
| Sesiones abiertas ahora | 1 |
| Actividades académicas registradas | 4 |
| Eventos de uso (últimos 30 días) | 391 |
| Errores reportados por la app (7 días) | 0 |

## 2. Uso diario (últimos 30 días)

Días con uso: **29/30** · sesiones en el periodo: **53** · actividades creadas: **4** · completadas: **0** (0.0 %) · día pico: **2026-11-12** con 1 estudiantes activos.

```mermaid
xychart-beta
  title "Sesiones (barras) y estudiantes activos (línea) por día"
  x-axis ["11-12", "11-13", "11-14", "11-15", "11-16", "11-17", "11-18", "11-19", "11-20", "11-21", "11-22", "11-23", "11-24", "11-25", "11-26", "11-27", "11-28", "11-29", "11-30", "12-01", "12-02", "12-03", "12-04", "12-05", "12-06", "12-07", "12-08", "12-09", "12-10", "12-11"]
  y-axis "Cantidad" 0 --> 4
  bar [2, 2, 2, 1, 2, 1, 2, 2, 2, 1, 3, 2, 2, 2, 1, 3, 0, 1, 2, 2, 3, 2, 1, 2, 3, 2, 1, 1, 2, 1]
  line [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
```

| Día | Sesiones | Estudiantes activos | Eventos | Actividades creadas | Completadas |
|---|---:|---:|---:|---:|---:|
| 2026-11-12 | 2 | 1 | 18 | 0 | 0 |
| 2026-11-13 | 2 | 1 | 11 | 0 | 0 |
| 2026-11-14 | 2 | 1 | 14 | 0 | 0 |
| 2026-11-15 | 1 | 1 | 7 | 0 | 0 |
| 2026-11-16 | 2 | 1 | 13 | 0 | 0 |
| 2026-11-17 | 1 | 1 | 8 | 0 | 0 |
| 2026-11-18 | 2 | 1 | 18 | 0 | 0 |
| 2026-11-19 | 2 | 1 | 12 | 0 | 0 |
| 2026-11-20 | 2 | 1 | 15 | 0 | 0 |
| 2026-11-21 | 1 | 1 | 8 | 0 | 0 |
| 2026-11-22 | 3 | 1 | 24 | 0 | 0 |
| 2026-11-23 | 2 | 1 | 14 | 0 | 0 |
| 2026-11-24 | 2 | 1 | 12 | 0 | 0 |
| 2026-11-25 | 2 | 1 | 19 | 0 | 0 |
| 2026-11-26 | 1 | 1 | 7 | 0 | 0 |
| 2026-11-27 | 3 | 1 | 23 | 0 | 0 |
| 2026-11-28 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-29 | 1 | 1 | 6 | 0 | 0 |
| 2026-11-30 | 2 | 1 | 16 | 0 | 0 |
| 2026-12-01 | 2 | 1 | 16 | 0 | 0 |
| 2026-12-02 | 3 | 1 | 24 | 0 | 0 |
| 2026-12-03 | 2 | 1 | 15 | 0 | 0 |
| 2026-12-04 | 1 | 1 | 6 | 0 | 0 |
| 2026-12-05 | 2 | 1 | 16 | 0 | 0 |
| 2026-12-06 | 3 | 1 | 23 | 0 | 0 |
| 2026-12-07 | 2 | 1 | 18 | 0 | 0 |
| 2026-12-08 | 1 | 1 | 9 | 0 | 0 |
| 2026-12-09 | 1 | 1 | 6 | 0 | 0 |
| 2026-12-10 | 2 | 1 | 13 | 0 | 0 |
| 2026-12-11 | 1 | 1 | 0 | 4 | 0 |

## 3. Funciones más usadas

```mermaid
pie showData
  title Eventos por función
  "Abrir la app" : 52
  "Crear actividad" : 34
  "Validar actividad" : 27
  "Completar actividad (suma racha de Quwi)" : 25
  "Propuestas de la IA" : 21
  "Generar plan de estudio" : 18
  "Sincronizar con Google Calendar" : 16
  "Importar del aula virtual (Moodle)" : 6
```

| Función | Evento | Veces | % | Estudiantes que la usaron |
|---|---|---:|---:|---:|
| Abrir la app | `app_abierta` | 52 | 24.8 % | 1 |
| Crear actividad | `actividad_creada` | 34 | 16.2 % | 1 |
| Validar actividad | `actividad_confirmada` | 27 | 12.9 % | 1 |
| Completar actividad (suma racha de Quwi) | `actividad_completada` | 25 | 11.9 % | 1 |
| Propuestas de la IA | `importacion_ia` | 21 | 10.0 % | 1 |
| Generar plan de estudio | `plan_generado` | 18 | 8.6 % | 1 |
| Sincronizar con Google Calendar | `calendario_sincronizado` | 16 | 7.6 % | 1 |
| Importar del aula virtual (Moodle) | `moodle_importado` | 6 | 2.9 % | 1 |
| Confirmar plan | `plan_confirmado` | 6 | 2.9 % | 1 |
| Exportar reporte PDF | `reporte_pdf` | 5 | 2.4 % | 1 |

## 4. Pantallas más visitadas

| Pantalla | Vistas | Sesiones |
|---|---:|---:|
| Inicio | 52 | 52 |
| Tareas | 48 | 48 |
| Importar | 32 | 32 |
| Plan | 29 | 29 |
| Calendario | 20 | 20 |

## 5. Origen de las actividades y validación (RN09)

| Origen | Actividades | Ya validadas / en curso | % |
|---|---:|---:|---:|
| IA | 1 | 0 | 0.0 % |
| INTEGRACION | 1 | 1 | 100.0 % |
| MANUAL | 2 | 2 | 100.0 % |

| Origen | Estado | Total |
|---|---|---:|
| IA | PENDIENTE_VALIDAR | 1 |
| INTEGRACION | CONFIRMADA | 1 |
| MANUAL | CONFIRMADA | 2 |

## 6. Lectura frente a los objetivos medibles

| Objetivo (docs/investigacion/problema-y-objetivos.md) | Métrica del reporte | Meta | Valor actual |
|---|---|---:|---:|
| OS-1 · Que la mayoría de actividades no se escriban a mano | Origen IA + Moodle / total | ≥ 50 % | 50.0 % |
| Adopción: estudiantes que usan la app cada semana | Activos 7 d / registrados | — | 200.0 % |
| OS-3 · Cumplimiento: tareas registradas que se completan | Completadas / creadas (30 d) | ≥ 80 % | 0.0 % |
| Hábito: días seguidos de uso (racha de Quwi) | Días con uso / días del periodo | — | 96.7 % |
| OS-7 · La app no falla en manos de los usuarios | Errores de cliente en 7 días | ≈ 0 | 0 |

---
Reporte reproducible: `gh workflow run telemetria.yml` o la pestaña **Actions → Reporte de telemetría**. El dashboard interactivo está en el servicio web desplegado (ver README).
