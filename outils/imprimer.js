// Fabrique le CV en PDF et les images à partir des pages de outils/. Demande Playwright (Chromium).
//   python3 outils/generer.py && node outils/imprimer.js
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const racine = path.resolve(__dirname, '..');
const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.webp': 'image/webp', '.woff2': 'font/woff2' };

(async () => {
  const serveur = http.createServer((q, r) => {
    const f = path.join(racine, decodeURI(q.url.split('?')[0]));
    if (!f.startsWith(racine) || !fs.existsSync(f)) return r.writeHead(404).end();
    r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }).end(fs.readFileSync(f));
  }).listen(0, '127.0.0.1');
  await new Promise((ok) => serveur.once('listening', ok));
  const base = `http://127.0.0.1:${serveur.address().port}/outils/`;
  const nav = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const page = await nav.newPage({ viewport: { width: 1200, height: 630 } });

  await page.goto(base + 'cv.html');
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: path.join(racine, 'CV_Enzo_Cerejo.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true });

  await page.goto(base + 'partage.html');
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(3500);   // le portrait en particules se forme
  await page.screenshot({ path: path.join(racine, 'assets/partage/apercu-reseaux-sociaux.png') });

  for (const [nom, t] of [['favicon', 64], ['apple-touch-icon', 180]]) {
    const p = await nav.newPage({ viewport: { width: t, height: t } });
    await p.goto(base + 'partage.html');
    await p.setContent(`<link rel="stylesheet" href="${base}../assets/style/site.css"><body style="background:#1a35f0;color:#fff;display:grid;place-items:center;height:100vh;font-size:${t * 0.5}px;font-family:var(--titre);font-weight:780;letter-spacing:-.03em;line-height:1">EC`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(racine, `assets/images/${nom}.png`) });
  }
  await nav.close();
  serveur.close();
})();
