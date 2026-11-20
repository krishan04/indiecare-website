import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://localhost:8088';
const OUT_DIR = path.join(process.cwd(), 'screenshots', 'favicon_resolution_verification');

if (!fs.existsSync(OUT_DIR)) {
  fs.mkdirSync(OUT_DIR, { recursive: true });
}

async function runCheck() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1280, height: 800 });
  await page.goto(`${BASE_URL}/about-us/`, { waitUntil: 'networkidle0' });

  // Extract all icon links from page
  const iconLinks = await page.evaluate(() => {
    const links = Array.from(document.querySelectorAll('link[rel*="icon"]'));
    return links.map(l => ({
      rel: l.rel,
      type: l.type,
      sizes: l.sizes ? Array.from(l.sizes).join(' ') : '',
      href: l.href
    }));
  });

  console.log('Icon links found in DOM:', JSON.stringify(iconLinks, null, 2));

  // Test loading the 32x32 icon in browser
  await page.goto(`${BASE_URL}/assets/img/favicon-32x32.png?v=5`, { waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(OUT_DIR, '01-favicon-32x32-browser-render.png') });
  console.log('Captured 01-favicon-32x32-browser-render.png');

  // Test loading vector svg in browser
  await page.goto(`${BASE_URL}/favicon.svg?v=5`, { waitUntil: 'networkidle0' });
  await page.screenshot({ path: path.join(OUT_DIR, '02-favicon-vector-svg-render.png') });
  console.log('Captured 02-favicon-vector-svg-render.png');

  await browser.close();
  console.log('Verification finished successfully!');
}

runCheck().catch(err => {
  console.error('Error:', err);
  process.exit(1);
});
