import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://localhost:8088';
const OUT_DIR = path.join(process.cwd(), 'screenshots', 'editorial_modal_and_black_favicon');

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

  // 1. Desktop Option 2 Editorial Split Modal (Manohar Bidaye)
  await page.setViewport({ width: 1280, height: 850, deviceScaleFactor: 2 });
  await page.goto(`${BASE_URL}/about-us/`, { waitUntil: 'networkidle0' });

  // Open modal for Manohar Bidaye
  await page.click('button[data-modal-open="modal-manohar"]');
  await new Promise(r => setTimeout(r, 450));

  await page.screenshot({
    path: path.join(OUT_DIR, '01-desktop-editorial-modal-manohar.png')
  });
  console.log('Captured 01-desktop-editorial-modal-manohar.png');

  // Close modal via close button
  await page.click('#modal-manohar .profile-modal-close');
  await new Promise(r => setTimeout(r, 300));

  // Open modal for Sudhan Deo
  await page.click('button[data-modal-open="modal-sudhan"]');
  await new Promise(r => setTimeout(r, 450));

  await page.screenshot({
    path: path.join(OUT_DIR, '02-desktop-editorial-modal-sudhan.png')
  });
  console.log('Captured 02-desktop-editorial-modal-sudhan.png');

  // Close modal via backdrop click
  await page.mouse.click(50, 50);
  await new Promise(r => setTimeout(r, 300));

  // 2. Mobile Responsive Stack (390px, Manohar Bidaye)
  await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 2 });
  await page.goto(`${BASE_URL}/about-us/`, { waitUntil: 'networkidle0' });

  await page.click('button[data-modal-open="modal-manohar"]');
  await new Promise(r => setTimeout(r, 450));

  await page.screenshot({
    path: path.join(OUT_DIR, '03-mobile-editorial-modal-manohar.png')
  });
  console.log('Captured 03-mobile-editorial-modal-manohar.png');

  // 3. Inspect Favicon SVG with Black Background
  await page.goto(`${BASE_URL}/favicon.svg`, { waitUntil: 'networkidle0' });
  await page.screenshot({
    path: path.join(OUT_DIR, '04-favicon-black-bg-preview.png')
  });
  console.log('Captured 04-favicon-black-bg-preview.png');

  await browser.close();
  console.log('All captures for Option 2 & Black Favicon completed successfully!');
}

runCapture().catch(err => {
  console.error('Error during capture:', err);
  process.exit(1);
});
