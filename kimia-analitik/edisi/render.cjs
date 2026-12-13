// node render.cjs daftar.json  -> tiap butir {html, pdf, margin:[t,r,b,l]} dirender tanpa header/footer
const { chromium } = require('playwright');
const jobs = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8'));
(async () => {
  const b = await chromium.launch(process.env.CHROMIUM_PATH ? {executablePath: process.env.CHROMIUM_PATH} : {}); const p = await b.newPage();
  for (const j of jobs) {
    await p.goto('file://' + j.html, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    if (await p.locator('img').evaluateAll(imgs => imgs.some(i => !i.naturalWidth))) throw Error('Gambar gagal dimuat di '+j.html);
    const [t, r, bo, l] = j.margin || ['22mm', '18mm', '19mm', '18mm'];
    await p.pdf({ path: j.pdf, format: 'A4', printBackground: true, displayHeaderFooter: false,
      margin: { top: t, right: r, bottom: bo, left: l } });
    console.log('ok', j.pdf.split('/').pop());
  }
  await b.close();
})();
