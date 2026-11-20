import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const OUT_DIR = path.join(process.cwd(), 'screenshots', 'redesigned_platform_section');

async function verify() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // Desktop (1440px)
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://localhost:8088/', { waitUntil: 'domcontentloaded' });
  await new Promise(r => setTimeout(r, 1200));

  const platformEl = await page.$('.platform');
  if (platformEl) {
    await platformEl.screenshot({ path: path.join(OUT_DIR, '01-desktop-platform-screen1-dog-id.png') });
    console.log('Captured screen 1 on desktop');

    // Click tab 2 (Location)
    await page.click('.platform .feature[data-screen="1"]');
    await new Promise(r => setTimeout(r, 600));
    await platformEl.screenshot({ path: path.join(OUT_DIR, '02-desktop-platform-screen2-location.png') });
    console.log('Captured screen 2 on desktop');

    // Click tab 3 (Health)
    await page.click('.platform .feature[data-screen="2"]');
    await new Promise(r => setTimeout(r, 600));
    await platformEl.screenshot({ path: path.join(OUT_DIR, '03-desktop-platform-screen3-health.png') });
    console.log('Captured screen 3 on desktop');

    // Click tab 4 (Incident)
    await page.click('.platform .feature[data-screen="3"]');
    await new Promise(r => setTimeout(r, 600));
    await platformEl.screenshot({ path: path.join(OUT_DIR, '04-desktop-platform-screen4-incident.png') });
    console.log('Captured screen 4 on desktop');
  }

  // Mobile (390px)
  await page.setViewport({ width: 390, height: 844 });
  await page.goto('http://localhost:8088/', { waitUntil: 'domcontentloaded' });
  await new Promise(r => setTimeout(r, 1200));

  const overflow = await page.evaluate(() => {
    return {
      docWidth: document.documentElement.clientWidth,
      scrollWidth: document.documentElement.scrollWidth,
      hasOverflow: document.documentElement.scrollWidth > document.documentElement.clientWidth
    };
  });
  console.log('Mobile 390 overflow check:', overflow);

  const mobilePlatform = await page.$('.platform');
  if (mobilePlatform) {
    await mobilePlatform.screenshot({ path: path.join(OUT_DIR, '05-mobile-platform-showcase.png') });
    console.log('Captured mobile platform showcase');
  }

  // Also capture the Feeding and Insights sections
  const feedingEl = await page.$('.feeding');
  if (feedingEl) {
    await feedingEl.screenshot({ path: path.join(OUT_DIR, '06-desktop-structured-feeding-section.png') });
  }

  const insightsEl = await page.$('#insights');
  if (insightsEl) {
    await insightsEl.screenshot({ path: path.join(OUT_DIR, '07-desktop-read-our-latest-insights-section.png') });
  }

  await browser.close();
  console.log('Verification finished successfully!');
}

verify().catch(e => {
  console.error('Error during verification:', e);
  process.exit(1);
});
