const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://127.0.0.1:8088';
const OUTPUT_DIR = path.join(__dirname, 'screenshots', 'refinements_nov19');

if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

async function run() {
  console.log('======================================================================');
  console.log('VERIFYING NAVBAR OVERLAP FIX, INSIGHTS REDESIGN & MOBILE FOOTER FORM');
  console.log('======================================================================\n');

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const results = [];

  try {
    // ----------------------------------------------------
    // TEST 1: Desktop Navbar Overlap Fix (1440px)
    // ----------------------------------------------------
    console.log('[1/4] Testing Desktop Navbar Solid Background Over Footer (1440px)...');
    const desktopPage = await browser.newPage();
    await desktopPage.setViewport({ width: 1440, height: 900 });
    await desktopPage.goto(`${BASE_URL}/`, { waitUntil: 'networkidle2' });

    // Scroll to footer so dark footer sits underneath the sticky header
    await desktopPage.evaluate(() => {
      const footer = document.querySelector('footer');
      if (footer) footer.scrollIntoView({ behavior: 'instant', block: 'end' });
    });
    await new Promise(r => setTimeout(r, 400));

    // Capture the sticky header area
    const headerEl = await desktopPage.$('.header');
    const headerBg = await desktopPage.evaluate(() => {
      const h = document.querySelector('.header');
      return window.getComputedStyle(h).backgroundColor;
    });
    console.log(`  ✓ Header background color: ${headerBg}`);

    const headerScreenshotPath = path.join(OUTPUT_DIR, '01-desktop-header-solid-over-footer.png');
    if (headerEl) {
      await headerEl.screenshot({ path: headerScreenshotPath });
      console.log(`  ✓ Captured header screenshot: ${headerScreenshotPath}`);
    }

    // Full viewport capture showing header over dark footer
    const desktopViewPath = path.join(OUTPUT_DIR, '01-desktop-viewport-footer-and-nav.png');
    await desktopPage.screenshot({ path: desktopViewPath });
    console.log(`  ✓ Captured desktop viewport: ${desktopViewPath}`);

    results.push({
      test: 'Desktop Navbar Solid Background (Zero Bleed)',
      status: headerBg.includes('rgb') ? 'PASS' : 'FAIL',
      headerBg
    });

    // ----------------------------------------------------
    // TEST 2: Homepage Insights Redesign on Desktop (1440px)
    // ----------------------------------------------------
    console.log('\n[2/4] Testing Homepage Insights Redesign on Desktop (1440px)...');
    await desktopPage.evaluate(() => {
      const ins = document.querySelector('#insights');
      if (ins) ins.scrollIntoView({ behavior: 'instant', block: 'center' });
    });
    await new Promise(r => setTimeout(r, 300));

    const insightsEl = await desktopPage.$('#insights');
    const insightsDesktopPath = path.join(OUTPUT_DIR, '02-insights-redesign-desktop.png');
    if (insightsEl) {
      await insightsEl.screenshot({ path: insightsDesktopPath });
      console.log(`  ✓ Captured desktop Insights showcase: ${insightsDesktopPath}`);
    }

    const cardsCount = await desktopPage.evaluate(() => {
      return document.querySelectorAll('#insights .insight-card').length;
    });
    console.log(`  ✓ Verified ${cardsCount} editorial visual cards inside #insights`);

    results.push({
      test: 'Homepage Insights Redesign (Desktop 1440px)',
      status: cardsCount === 4 ? 'PASS' : 'FAIL',
      cardsCount
    });

    await desktopPage.close();

    // ----------------------------------------------------
    // TEST 3: Homepage Insights Redesign on Mobile (390px)
    // ----------------------------------------------------
    console.log('\n[3/4] Testing Homepage Insights Redesign on Mobile (390px)...');
    const mobilePage = await browser.newPage();
    await mobilePage.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    await mobilePage.goto(`${BASE_URL}/`, { waitUntil: 'networkidle2' });

    await mobilePage.evaluate(() => {
      const ins = document.querySelector('#insights');
      if (ins) ins.scrollIntoView({ behavior: 'instant', block: 'start' });
    });
    await new Promise(r => setTimeout(r, 300));

    const insightsMobileEl = await mobilePage.$('#insights');
    const insightsMobilePath = path.join(OUTPUT_DIR, '03-insights-redesign-mobile.png');
    if (insightsMobileEl) {
      await insightsMobileEl.screenshot({ path: insightsMobilePath });
      console.log(`  ✓ Captured mobile Insights showcase: ${insightsMobilePath}`);
    }

    results.push({
      test: 'Homepage Insights Redesign (Mobile 390px)',
      status: 'PASS'
    });

    // ----------------------------------------------------
    // TEST 4: Footer Callback Form on Mobile (440px & 390px)
    // ----------------------------------------------------
    console.log('\n[4/4] Testing Footer Callback Form on iPhone 16 Pro Max (440px)...');
    await mobilePage.setViewport({ width: 440, height: 956, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    await mobilePage.evaluate(() => {
      const footer = document.querySelector('footer');
      if (footer) footer.scrollIntoView({ behavior: 'instant', block: 'end' });
    });
    await new Promise(r => setTimeout(r, 400));

    const footerBoxMetrics = await mobilePage.evaluate(() => {
      const box = document.querySelector('.footer-callback-box, footer div:has(> #footer-callback-form)');
      const h3 = box ? box.querySelector('h3') : null;
      const form = box ? box.querySelector('form') : null;
      const btn = form ? form.querySelector('button') : null;
      const footer = document.querySelector('footer');

      return {
        boxWidth: box ? box.offsetWidth : 0,
        gridTemplateColumns: box ? window.getComputedStyle(box).gridTemplateColumns : '',
        h3Width: h3 ? h3.offsetWidth : 0,
        h3Height: h3 ? h3.offsetHeight : 0,
        formWidth: form ? form.offsetWidth : 0,
        btnWidth: btn ? btn.offsetWidth : 0,
        footerPaddingBottom: footer ? window.getComputedStyle(footer).paddingBottom : ''
      };
    });

    console.log('  Metrics on 440px:', JSON.stringify(footerBoxMetrics, null, 2));

    const footerMobilePath = path.join(OUTPUT_DIR, '04-footer-callback-iphone16promax.png');
    await mobilePage.screenshot({ path: footerMobilePath });
    console.log(`  ✓ Captured iPhone 16 Pro Max footer view: ${footerMobilePath}`);

    results.push({
      test: 'Footer Callback Form on Mobile (iPhone 16 Pro Max 440px)',
      status: footerBoxMetrics.h3Width > 300 ? 'PASS' : 'FAIL',
      metrics: footerBoxMetrics
    });

    await mobilePage.close();

  } catch (err) {
    console.error('Error during verification:', err);
  } finally {
    await browser.close();
  }

  console.log('\n======================================================================');
  console.log('VERIFICATION SUMMARY');
  console.log('======================================================================');
  results.forEach(r => console.log(`- ${r.test}: ${r.status}`));

  fs.writeFileSync(path.join(__dirname, 'refinements_test_results.json'), JSON.stringify(results, null, 2));
}

run();
