import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://localhost:8089';
const OUT_DIR = path.join(process.cwd(), 'screenshots', 'header_footer_refactor');

if (!fs.existsSync(OUT_DIR)) {
  fs.mkdirSync(OUT_DIR, { recursive: true });
}

async function runCapture() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // 1. Desktop Projects Header (1280px)
  await page.setViewport({ width: 1280, height: 800, deviceScaleFactor: 2 });
  await page.goto(`${BASE_URL}/projects/`, { waitUntil: 'networkidle0' });
  await page.screenshot({
    path: path.join(OUT_DIR, '01-desktop-projects-header.png'),
    clip: { x: 0, y: 0, width: 1280, height: 260 }
  });
  console.log('Captured 01-desktop-projects-header.png');

  // 2. Mobile Projects Header (390px)
  await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 2 });
  await page.goto(`${BASE_URL}/projects/`, { waitUntil: 'networkidle0' });
  await page.screenshot({
    path: path.join(OUT_DIR, '02-mobile-projects-header.png'),
    clip: { x: 0, y: 0, width: 390, height: 260 }
  });
  console.log('Captured 02-mobile-projects-header.png');

  // 3. Desktop Projects Footer (1280px)
  await page.setViewport({ width: 1280, height: 800, deviceScaleFactor: 2 });
  await page.goto(`${BASE_URL}/projects/`, { waitUntil: 'networkidle0' });
  const footerElem = await page.$('footer.footer');
  if (footerElem) {
    await footerElem.screenshot({
      path: path.join(OUT_DIR, '03-desktop-projects-footer.png')
    });
    console.log('Captured 03-desktop-projects-footer.png');
  }

  // 4. Mobile Projects Footer (390px)
  await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 2 });
  await page.goto(`${BASE_URL}/projects/`, { waitUntil: 'networkidle0' });
  const mobileFooterElem = await page.$('footer.footer');
  if (mobileFooterElem) {
    await mobileFooterElem.screenshot({
      path: path.join(OUT_DIR, '04-mobile-projects-footer.png')
    });
    console.log('Captured 04-mobile-projects-footer.png');
  }

  // 5. Desktop Homepage Header & Footer
  await page.setViewport({ width: 1280, height: 800, deviceScaleFactor: 2 });
  await page.goto(`${BASE_URL}/`, { waitUntil: 'networkidle0' });
  const homeFooterElem = await page.$('footer.footer');
  if (homeFooterElem) {
    await homeFooterElem.screenshot({
      path: path.join(OUT_DIR, '05-desktop-homepage-footer.png')
    });
    console.log('Captured 05-desktop-homepage-footer.png');
  }

  await browser.close();
  console.log('All verification captures completed successfully!');
}

runCapture().catch(err => {
  console.error('Error during capture:', err);
  process.exit(1);
});
