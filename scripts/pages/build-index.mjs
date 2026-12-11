#!/usr/bin/env node
// Genera site/index.html: portada de la documentación técnica en GitHub Pages.
// Detecta qué secciones existen en site/ y enlaza solo a esas.
// Uso: node scripts/pages/build-index.mjs [carpetaSitio=site]
import { existsSync, readdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const site = process.argv[2] ?? 'site';
const repo = process.env.GITHUB_REPOSITORY ?? 'Laos19/TareaIA';
const sha = (process.env.GITHUB_SHA ?? 'local').slice(0, 7);
const runUrl = process.env.GITHUB_RUN_ID
  ? `https://github.com/${repo}/actions/runs/${process.env.GITHUB_RUN_ID}`
  : null;
const fecha = new Intl.DateTimeFormat('es-PE', {
  dateStyle: 'long',
  timeStyle: 'short',
  timeZone: 'America/Lima',
}).format(new Date());

const has = (p) => existsSync(join(site, p));
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const sections = [
  {
    path: 'docs/telemetria/reporte-telemetria.html',
    title: 'Reporte de telemetría de utilización',
    desc: 'Estudiantes activos, uso diario, funciones y pantallas más usadas, y lectura frente a los objetivos medibles. Lo genera cada semana el workflow telemetria.yml.',
    tag: 'Uso del producto',
  },
  {
    path: 'docs/entrega/ENTREGA-Unidad-III.html',
    title: 'Entrega de la Unidad III',
    desc: 'Cada criterio de la rúbrica con su evidencia: semanas 1 a 4, novedades de la versión 3.0.0 y pendientes del equipo.',
    tag: 'Entrega',
  },
  {
    path: 'docs/evidencias/',
    title: 'Videos de presentación y de usuarios',
    desc: 'Guion del video de venta (máx. 10 min) y registro de los 50 videos de estudiantes usando QuwiNotes.',
    tag: 'Evidencias',
  },
  {
    path: 'kotlin/',
    title: 'App Android (Dokka)',
    desc: 'Cada clase, método y propiedad de la app Kotlin: dominio, casos de uso, IA, infraestructura y conexión con la nube.',
    tag: 'Código',
  },
  {
    path: 'api/',
    title: 'API, dashboard y MCP (TypeDoc)',
    desc: 'Referencia del código TypeScript generada desde los comentarios TSDoc.',
    tag: 'Código',
  },
  {
    path: 'db/',
    title: 'Base de datos',
    desc: 'Diccionario de datos y diagrama entidad-relación generados desde PostgreSQL 16 migrado con Liquibase.',
    tag: 'Datos',
  },
  {
    path: 'diagramas/',
    title: 'Diagramas de arquitectura',
    desc: 'Clases (app y API), entidad-relación, componentes y despliegue en Mermaid, generados desde el código.',
    tag: 'Arquitectura',
  },
  {
    path: 'reportes/',
    title: 'Reportes de automatizaciones',
    desc: 'Pruebas superadas, mutación, SonarQube, Semgrep, Snyk, costos e infraestructura de la última ejecución.',
    tag: 'Calidad',
  },
  {
    path: 'presentacion/',
    title: 'Presentación',
    desc: 'Diapositivas de la exposición. Tecla S para la vista del orador con notas.',
    tag: 'Exposición',
  },
  {
    path: 'documentos/',
    title: 'Documentos en PDF',
    desc: 'FD01–FD04, problema y objetivos, diccionario de datos y documento de entrega en formato UPT.',
    tag: 'Entrega',
  },
  {
    path: 'docs/',
    title: 'Documentos del proyecto',
    desc: 'Documentos FD, guía de automatizaciones, integraciones e infraestructura.',
    tag: 'Documentos',
  },
].filter((s) => has(s.path));

// Subreportes disponibles (para listarlos bajo la tarjeta de reportes).
const reportes = has('reportes')
  ? readdirSync(join(site, 'reportes'), { withFileTypes: true })
      .filter((d) => d.isDirectory())
      .map((d) => d.name)
      .sort()
  : [];

const cards = sections
  .map((s) => {
    const extra =
      s.path === 'reportes/' && reportes.length
        ? `<ul class="sub">${reportes.map((r) => `<li><a href="reportes/${esc(r)}/">${esc(r.replace(/-/g, ' '))}</a></li>`).join('')}</ul>`
        : '';
    return `<article class="card">
  <span class="tag">${esc(s.tag)}</span>
  <h2><a href="${esc(s.path)}">${esc(s.title)}</a></h2>
  <p>${esc(s.desc)}</p>${extra}
</article>`;
  })
  .join('\n');

const html = `<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QuwiNotes · Documentación técnica</title>
<meta name="description" content="Documentación técnica y reportes de QuwiNotes (antes TARE·IA), asistente académico Android.">
<style>
:root{--bg:#fbfaf7;--fg:#1d2330;--muted:#5b6474;--line:#e3e0d8;--card:#ffffff;--accent:#0f766e}
@media (prefers-color-scheme:dark){:root{--bg:#12151c;--fg:#e7e9ee;--muted:#9aa3b2;--line:#2a2f3a;--card:#191d26;--accent:#5eead4}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:1040px;margin:0 auto;padding:48px 16px 64px}
h1{font-size:clamp(1.8rem,4vw,2.6rem);line-height:1.15;margin:0 0 8px}
.lead{color:var(--muted);max-width:60ch;margin:0 0 32px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px}
.card h2{font-size:1.15rem;margin:6px 0 6px}.card p{margin:0;color:var(--muted)}
.card a{color:var(--fg);text-decoration:none}.card a:hover{color:var(--accent);text-decoration:underline}
.tag{font-size:.75rem;letter-spacing:.06em;text-transform:uppercase;color:var(--accent);font-weight:600}
.sub{margin:10px 0 0;padding-left:18px;font-size:.92rem}.sub a{color:var(--accent)}
footer{margin-top:40px;color:var(--muted);font-size:.875rem;border-top:1px solid var(--line);padding-top:16px}
footer a{color:var(--accent)}
</style>
</head>
<body>
<main>
<h1>QuwiNotes</h1>
<p class="lead">Antes TARE·IA. Asistente académico Android que convierte apuntes y avisos del aula virtual en actividades, planes de estudio y recordatorios; Quwi, la mascota, cuida tu racha de estudio.
<a href="https://github.com/${esc(repo)}/releases/latest">Descargar el APK</a> ·
Autores: Adriana Rafaela Laos González y Antony Piero Solorzano Zegarra.
Curso SI-784 Calidad y Pruebas de Software · Universidad Privada de Tacna.</p>
<section class="grid">
${cards || '<p>Aún no hay secciones publicadas.</p>'}
</section>
<footer>
Generado automáticamente el ${esc(fecha)} (hora de Lima) desde el commit
<a href="https://github.com/${esc(repo)}/commit/${esc(sha)}"><code>${esc(sha)}</code></a>${runUrl ? ` · <a href="${esc(runUrl)}">ejecución del workflow</a>` : ''}
· <a href="https://github.com/${esc(repo)}">repositorio</a>
</footer>
</main>
</body>
</html>
`;

writeFileSync(join(site, 'index.html'), html);
writeFileSync(join(site, '.nojekyll'), '');
console.log(`✔ ${join(site, 'index.html')} con ${sections.length} secciones`);
