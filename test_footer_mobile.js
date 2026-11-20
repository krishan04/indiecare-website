const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://127.0.0.1:8088';
const OUTPUT_DIR = path.join(__dirname, 'screenshots', 'footer_verifications');

if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

async function testViewport(browser, name, width, height) {
  console.log(`\nTesting Footer on ${name} (${width}x${height})...`);
  const page = await browser.newPage();
  await page.setViewport({ width, height, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
  await page.goto(`${BASE_URL}/`, { waitUntil: 'networkidle2' });

  // Scroll to footer
  await page.evaluate(() => {
    const footer = document.querySelector('footer');
    if (footer) footer.scrollIntoView({ behavior: 'instant', block: 'end' });
  });

  await new Promise(r => setTimeout(r, 400));

  const metrics = await page.evaluate(() => {
    const box = document.querySelector('.footer-callback-box, footer div[style*="grid-template-columns: 1.2fr .8fr"]');
    const h3 = box ? box.querySelector('h3') : null;
    const form = box ? box.querySelector('form') : null;
    const btn = form ? form.querySelector('button') : null;
    const footer = document.querySelector('footer');
    const footerBottom = document.querySelector('.footer-bottom');

    const boxStyle = box ? window.getComputedStyle(box) : null;
    const footerStyle = footer ? window.getComputedStyle(footer) : null;

    return {
      boxWidth: box ? box.offsetWidth : 0,
      gridTemplateColumns: boxStyle ? boxStyle.gridTemplateColumns : '',
      padding: boxStyle ? boxStyle.padding : '',
      h3Width: h3 ? h3.offsetWidth : 0,
      h3Height: h3 ? h3.offsetHeight : 0,
      formWidth: form ? form.offsetWidth : 0,
      btnWidth: btn ? btn.offsetWidth : 0,
      btnHeight: btn ? btn.offsetHeight : 0,
      footerPaddingBottom: footerStyle ? footerStyle.paddingBottom : '',
      footerBottomHeight: footerBottom ? footerBottom.offsetHeight : 0
    };
  });

  console.log('Metrics:', JSON.stringify(metrics, null, 2));

  // Take screenshot of the footer
  const footerElement = await page.$('footer');
  const screenshotPath = path.join(OUTPUT_DIR, `footer-${name.toLowerCase().replace(/[^a-z0-9]+/g, '-')}.png`);
  if (footerElement) {
    await footerElement.screenshot({ path: screenshotPath });
    console.log(`✓ Screenshot saved: ${screenshotPath}`);
  }

  // Also take full viewport screenshot when scrolled to footer
  const viewScreenshotPath = path.join(OUTPUT_DIR, `view-${name.toLowerCase().replace(/[^a-z0-9]+/g, '-')}.png`);
  await page.screenshot({ path: viewScreenshotPath });
  console.log(`✓ Viewport screenshot saved: ${viewScreenshotPath}`);

  await page.close();
  return { name, width, height, metrics, screenshotPath, viewScreenshotPath };
}

async function run() {
  console.log('======================================================================');
  console.log('TESTING FOOTER MOBILE REDESIGN ON IPHONE 16 PRO MAX & IPHONE 12/13/14');
  console.log('======================================================================');

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const results = [];
  try {
    results.push(await testViewport(browser, 'iPhone-16-Pro-Max', 440, 956));
    results.push(await testViewport(browser, 'iPhone-12-13-14', 390, 844));
  } catch (err) {
    console.error('Test error:', err);
  } finally {
    await browser.close();
  }

  fs.writeFileSync(path.join(__dirname, 'footer_test_results.json'), JSON.stringify(results, null, 2));
  console.log('\nAll footer tests completed!');
}

run();
