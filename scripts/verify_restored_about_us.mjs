import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://localhost:8088';
const OUT_DIR = path.join(process.cwd(), 'screenshots', 'about_us_restored_sections');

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

  // Desktop (1280px)
  await page.setViewport({ width: 1280, height: 850, deviceScaleFactor: 2 });
  await page.goto(`${BASE_URL}/about-us/`, { waitUntil: 'networkidle0' });

  // 1. Sustainability & One Health section
  const sustainElem = await page.$('.sustainability-split');
  if (sustainElem) {
    await sustainElem.screenshot({
      path: path.join(OUT_DIR, '01-desktop-sustainability-one-health.png')
    });
    console.log('Captured 01-desktop-sustainability-one-health.png');
  }

  // 2. Achievements & Recognition Certificates
  const certElem = await page.$('.cert-grid');
  if (certElem) {
    await certElem.screenshot({
      path: path.join(OUT_DIR, '02-desktop-achievements-certificates.png')
    });
    console.log('Captured 02-desktop-achievements-certificates.png');
  }

  // 3. Get In Touch Contact Pathways
  const contactElem = await page.$('.contact-pathway-banner');
  if (contactElem) {
    await contactElem.screenshot({
      path: path.join(OUT_DIR, '03-desktop-get-in-touch-pathways.png')
    });
    console.log('Captured 03-desktop-get-in-touch-pathways.png');
  }

  // Mobile (390px)
  await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 2 });
  await page.goto(`${BASE_URL}/about-us/`, { waitUntil: 'networkidle0' });

  const mobileSustain = await page.$('.sustainability-split');
  if (mobileSustain) {
    await mobileSustain.screenshot({
      path: path.join(OUT_DIR, '04-mobile-sustainability.png')
    });
    console.log('Captured 04-mobile-sustainability.png');
  }

  const mobileCerts = await page.$('.cert-grid');
  if (mobileCerts) {
    await mobileCerts.screenshot({
      path: path.join(OUT_DIR, '05-mobile-certificates.png')
    });
    console.log('Captured 05-mobile-certificates.png');
  }

  const mobileContact = await page.$('.contact-pathway-banner');
  if (mobileContact) {
    await mobileContact.screenshot({
      path: path.join(OUT_DIR, '06-mobile-contact-pathways.png')
    });
    console.log('Captured 06-mobile-contact-pathways.png');
  }

  await browser.close();
  console.log('All restored sections verification screenshots captured successfully!');
}

runCapture().catch(err => {
  console.error('Error during capture:', err);
  process.exit(1);
});
