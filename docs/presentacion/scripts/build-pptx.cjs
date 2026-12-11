// Genera docs/presentacion/QuwiNotes-presentacion.pptx: una imagen fiel de cada diapositiva del deck
// reveal.js (capturada con Playwright a 2×) y las mismas notas del orador (<aside class="notes">).
// Así el PowerPoint se ve igual que el HTML aunque el equipo no tenga instaladas las fuentes de la marca.
// pptxgenjs NO es dependencia del repo. Instálalo aparte y apunta NODE_PATH a esa carpeta:
//   npm install --prefix /tmp/pptx pptxgenjs@3.12.0
//   NODE_PATH=/tmp/pptx/node_modules node docs/presentacion/scripts/build-pptx.cjs
const fs = require('fs');
const os = require('os');
const path = require('path');
const pptxgen = require('pptxgenjs');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');

const DIR = path.resolve(__dirname, '..');
const html = fs.readFileSync(path.join(DIR, 'index.html'), 'utf8');
const notas = [...html.matchAll(/<aside class="notes">([\s\S]*?)<\/aside>/g)].map((m) =>
  m[1].replace(/<[^>]+>/g, '').split('\n').map((l) => l.trim()).filter(Boolean).join('\n\n'));

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'quwinotes-pptx-'));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(DIR, 'index.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Reveal.configure({ transition: 'none', progress: false }));
  const total = await p.evaluate(() => Reveal.getTotalSlides());
  if (notas.length !== total) throw new Error(`hay ${total} diapositivas y ${notas.length} notas`);

  const pres = new pptxgen();
  pres.layout = 'LAYOUT_WIDE';
  pres.author = 'Adriana Rafaela Laos González y Antony Piero Solorzano Zegarra';
  pres.title = 'QuwiNotes · Exposición';
  pres.company = 'Universidad Privada de Tacna';
  for (let i = 0; i < total; i++) {
    await p.evaluate((n) => Reveal.slide(n), i);
    await p.waitForTimeout(400);
    const png = path.join(tmp, `d${i}.png`);
    await p.screenshot({ path: png });
    const s = pres.addSlide();
    s.addImage({ path: png, x: 0, y: 0, w: 13.333, h: 7.5 });
    s.addNotes(notas[i]);
  }
  await b.close();
  await pres.writeFile({ fileName: path.join(DIR, 'QuwiNotes-presentacion.pptx') });
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`PPTX generado: docs/presentacion/QuwiNotes-presentacion.pptx (${total} diapositivas)`);
})().catch((e) => { console.error(e); process.exit(1); });
