#!/usr/bin/env node
/**
 * Reporte de telemetría de utilización de QuwiNotes (Unidad III, semanas 2–4).
 *
 * Lee el JSON que devuelve `GET /api/dashboard` (vistas `mv_uso_diario`, `v_uso_por_funcion`,
 * `v_uso_por_pantalla`, `v_origen_actividades`) y escribe un reporte Markdown con
 * indicadores, tablas y gráficos Mermaid (GitHub los dibuja al abrir el archivo).
 *
 * Uso: node scripts/telemetria/reporte-telemetria.mjs <dashboard.json> <salida.md> [fuente]
 *   fuente: texto que indica de dónde salieron los datos (producción o entorno de demostración).
 */
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname } from 'node:path';

const [, , entrada, salida, fuente = 'API de producción'] = process.argv;
if (!entrada || !salida) {
  console.error('Uso: reporte-telemetria.mjs <dashboard.json> <salida.md> [fuente]');
  process.exit(2);
}

const d = JSON.parse(readFileSync(entrada, 'utf8'));
const r = d.resumen ?? {};
const n = (v) => (v === null || v === undefined ? '—' : Number(v).toLocaleString('es-PE'));
const pct = (a, b) => (b > 0 ? `${((100 * a) / b).toFixed(1)} %` : '—');

const NOMBRES = {
  app_abierta: 'Abrir la app',
  actividad_creada: 'Crear actividad',
  actividad_confirmada: 'Validar actividad',
  actividad_completada: 'Completar actividad (suma racha de Quwi)',
  actividad_eliminada: 'Eliminar actividad',
  importacion_iniciada: 'Importar (PDF / captura / texto)',
  importacion_ia: 'Propuestas de la IA',
  plan_generado: 'Generar plan de estudio',
  plan_confirmado: 'Confirmar plan',
  calendario_sincronizado: 'Sincronizar con Google Calendar',
  moodle_importado: 'Importar del aula virtual (Moodle)',
  reporte_pdf: 'Exportar reporte PDF',
  recordatorio_mostrado: 'Recordatorio mostrado',
  error_cliente: 'Error en la app',
};

const dias = (d.usoDiario ?? []).slice(-30);
const funciones = d.funciones ?? [];
const pantallas = d.pantallas ?? [];
const origen = d.origenActividades ?? [];

const totalCreadas = dias.reduce((s, x) => s + Number(x.actividadesCreadas || 0), 0);
const totalCompletadas = dias.reduce((s, x) => s + Number(x.actividadesCompletadas || 0), 0);
const totalSesiones = dias.reduce((s, x) => s + Number(x.sesiones || 0), 0);
const diasConUso = dias.filter((x) => Number(x.sesiones) > 0).length;
const pico = dias.reduce((m, x) => (Number(x.usuariosActivos) > Number(m?.usuariosActivos ?? -1) ? x : m), null);

const porOrigen = {};
for (const o of origen) {
  porOrigen[o.origen] ??= { total: 0, validadas: 0 };
  porOrigen[o.origen].total += Number(o.total);
  if (o.estado !== 'PENDIENTE_VALIDAR') porOrigen[o.origen].validadas += Number(o.total);
}

const lineas = [];
const p = (s = '') => lineas.push(s);

p('# Reporte de telemetría de utilización — QuwiNotes');
p();
p(`> Generado automáticamente el **${new Date(d.generadoEn ?? Date.now()).toISOString().slice(0, 16).replace('T', ' ')} UTC** por el workflow \`telemetria.yml\`.`);
p(`> Fuente de datos: **${fuente}** (\`GET /api/dashboard\`, vistas de PostgreSQL alimentadas por los eventos que envía la app).`);
p('> La telemetría no guarda datos personales: solo tipo de evento, pantalla y fecha (ver `backend/src/dominio/privacidad.ts`).');
p();
p('## 1. Indicadores clave');
p();
p('| Indicador | Valor |');
p('|---|---:|');
p(`| Estudiantes registrados | ${n(r.usuarios)} |`);
p(`| Estudiantes activos (últimos 7 días) | ${n(r.usuariosActivos7d)} |`);
p(`| Tasa de actividad semanal | ${pct(Number(r.usuariosActivos7d), Number(r.usuarios))} |`);
p(`| Sesiones (últimos 7 días) | ${n(r.sesiones7d)} |`);
p(`| Duración media de sesión | ${r.duracionMediaMin == null ? '—' : `${Number(r.duracionMediaMin).toFixed(1)} min`} |`);
p(`| Sesiones abiertas ahora | ${n(r.sesionesAbiertas)} |`);
p(`| Actividades académicas registradas | ${n(r.actividades)} |`);
p(`| Eventos de uso (últimos 30 días) | ${n(r.eventos30d)} |`);
p(`| Errores reportados por la app (7 días) | ${n(r.erroresCliente7d)} |`);
p();
p('## 2. Uso diario (últimos 30 días)');
p();
if (dias.length) {
  p(`Días con uso: **${diasConUso}/${dias.length}** · sesiones en el periodo: **${n(totalSesiones)}** · `
    + `actividades creadas: **${n(totalCreadas)}** · completadas: **${n(totalCompletadas)}** (${pct(totalCompletadas, totalCreadas)})`
    + (pico ? ` · día pico: **${pico.dia}** con ${n(pico.usuariosActivos)} estudiantes activos.` : '.'));
  p();
  const etiquetas = dias.map((x) => `"${x.dia.slice(5)}"`).join(', ');
  const maxY = Math.max(1, ...dias.map((x) => Number(x.sesiones)), ...dias.map((x) => Number(x.usuariosActivos)));
  p('```mermaid');
  p('xychart-beta');
  p('  title "Sesiones (barras) y estudiantes activos (línea) por día"');
  p(`  x-axis [${etiquetas}]`);
  p(`  y-axis "Cantidad" 0 --> ${Math.ceil(maxY * 1.1)}`);
  p(`  bar [${dias.map((x) => Number(x.sesiones)).join(', ')}]`);
  p(`  line [${dias.map((x) => Number(x.usuariosActivos)).join(', ')}]`);
  p('```');
  p();
  p('| Día | Sesiones | Estudiantes activos | Eventos | Actividades creadas | Completadas |');
  p('|---|---:|---:|---:|---:|---:|');
  for (const x of dias) p(`| ${x.dia} | ${n(x.sesiones)} | ${n(x.usuariosActivos)} | ${n(x.eventos)} | ${n(x.actividadesCreadas)} | ${n(x.actividadesCompletadas)} |`);
} else {
  p('_Todavía no hay días con uso registrado._');
}
p();
p('## 3. Funciones más usadas');
p();
if (funciones.length) {
  const total = funciones.reduce((s, f) => s + Number(f.total), 0);
  p('```mermaid');
  p('pie showData');
  p('  title Eventos por función');
  for (const f of funciones.slice(0, 8)) p(`  "${(NOMBRES[f.tipo] ?? f.tipo).replace(/"/g, "'")}" : ${Number(f.total)}`);
  p('```');
  p();
  p('| Función | Evento | Veces | % | Estudiantes que la usaron |');
  p('|---|---|---:|---:|---:|');
  for (const f of funciones) p(`| ${NOMBRES[f.tipo] ?? f.tipo} | \`${f.tipo}\` | ${n(f.total)} | ${pct(Number(f.total), total)} | ${n(f.usuarios)} |`);
} else {
  p('_Sin eventos de funciones todavía._');
}
p();
p('## 4. Pantallas más visitadas');
p();
if (pantallas.length) {
  p('| Pantalla | Vistas | Sesiones |');
  p('|---|---:|---:|');
  for (const x of pantallas) p(`| ${x.pantalla} | ${n(x.vistas)} | ${n(x.sesiones)} |`);
} else {
  p('_Sin vistas de pantalla todavía._');
}
p();
p('## 5. Origen de las actividades y validación (RN09)');
p();
if (Object.keys(porOrigen).length) {
  p('| Origen | Actividades | Ya validadas / en curso | % |');
  p('|---|---:|---:|---:|');
  for (const [o, v] of Object.entries(porOrigen)) p(`| ${o} | ${n(v.total)} | ${n(v.validadas)} | ${pct(v.validadas, v.total)} |`);
  p();
  p('| Origen | Estado | Total |');
  p('|---|---|---:|');
  for (const o of origen) p(`| ${o.origen} | ${o.estado} | ${n(o.total)} |`);
} else {
  p('_Sin actividades todavía._');
}
p();
p('## 6. Lectura frente a los objetivos medibles');
p();
p('| Objetivo (docs/investigacion/problema-y-objetivos.md) | Métrica del reporte | Meta | Valor actual |');
p('|---|---|---:|---:|');
const totAct = Object.values(porOrigen).reduce((s, v) => s + v.total, 0);
const autom = (porOrigen.IA?.total ?? 0) + (porOrigen.INTEGRACION?.total ?? 0);
p(`| OS-1 · Que la mayoría de actividades no se escriban a mano | Origen IA + Moodle / total | ≥ 50 % | ${pct(autom, totAct)} |`);
p(`| Adopción: estudiantes que usan la app cada semana | Activos 7 d / registrados | — | ${pct(Number(r.usuariosActivos7d), Number(r.usuarios))} |`);
p(`| OS-3 · Cumplimiento: tareas registradas que se completan | Completadas / creadas (30 d) | ≥ 80 % | ${pct(totalCompletadas, totalCreadas)} |`);
p(`| Hábito: días seguidos de uso (racha de Quwi) | Días con uso / días del periodo | — | ${dias.length ? pct(diasConUso, dias.length) : '—'} |`);
p(`| OS-7 · La app no falla en manos de los usuarios | Errores de cliente en 7 días | ≈ 0 | ${n(r.erroresCliente7d)} |`);
p();
p('---');
p('Reporte reproducible: `gh workflow run telemetria.yml` o la pestaña **Actions → Reporte de telemetría**. '
  + 'El dashboard interactivo está en el servicio web desplegado (ver README).');

mkdirSync(dirname(salida), { recursive: true });
writeFileSync(salida, `${lineas.join('\n')}\n`);
console.log(`Reporte escrito en ${salida}`);
