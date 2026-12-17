// Erzeugt PDF-Dateien aus den Druckansichten einer gebauten Themenseite.
// Aufruf: node werkzeug/pdf.js site/a-grundlagen/01-....html docs/a-grundlagen/unterlagen/01
// Voraussetzung: npm install puppeteer-core, Chrome unter CHROME oder /usr/bin/google-chrome
const path = require('path');
const puppeteer = require('puppeteer-core');
(async () => {
  const [, , seite, ziel] = process.argv;
  const url = 'file://' + path.resolve(seite);
  const browser = await puppeteer.launch({
    executablePath: process.env.CHROME || '/usr/bin/google-chrome',
    args: ['--no-sandbox', '--disable-gpu'],
  });
  for (const [zusatz, name] of [['?druck=1', '-seite.pdf'], ['?druck=uebung', '-uebungsblatt.pdf']]) {
    const tab = await browser.newPage();
    await tab.goto(url + zusatz, { waitUntil: 'networkidle0' });
    await tab.evaluate(() => document.fonts.ready);
    await tab.pdf({ path: ziel + name, format: 'A4', printBackground: true, preferCSSPageSize: true });
    await tab.close();
    console.log('geschrieben:', ziel + name);
  }
  await browser.close();
})();
