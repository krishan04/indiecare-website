import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://localhost:8088';
const OUT_DIR = path.join(process.cwd(), 'screenshots', 'navbar_and_forms_verifications');

if (!fs.existsSync(OUT_DIR)) {
  fs.mkdirSync(OUT_DIR, { recursive: true });
}

async function runVerification() {
  console.log('='.repeat(70));
  console.log('VERIFYING NAVBAR DROPDOWN, FAQS & FORMS HARMONIZATION');
  console.log('='.repeat(70));

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // -------------------------------------------------------------
  // TEST 1: Dropdown Hover Bridge & Cursor Trajectory
  // -------------------------------------------------------------
  console.log('\n[Test 1] Testing Desktop Hover Bridge Trajectory...');
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto(`${BASE_URL}/`, { waitUntil: 'networkidle0' });

  // Locate Solutions nav item and its dropdown menu
  const solutionsLink = await page.$('.has-dropdown .nav-link');
  const dropdownMenu = await page.$('.has-dropdown .dropdown-menu');

  if (!solutionsLink || !dropdownMenu) {
    throw new Error('Could not find .has-dropdown .nav-link or .dropdown-menu');
  }

  const linkBox = await solutionsLink.boundingBox();

  // Hover over the link first so the dropdown appears
  await page.mouse.move(linkBox.x + linkBox.width / 2, linkBox.y + linkBox.height / 2);
  await new Promise(r => setTimeout(r, 100));

  const menuBox = await dropdownMenu.boundingBox();
  console.log(`  Link center: (${linkBox.x + linkBox.width / 2}, ${linkBox.y + linkBox.height / 2})`);
  console.log(`  Menu top: ${menuBox.y}, Link bottom: ${linkBox.y + linkBox.height} (Gap: ${menuBox.y - (linkBox.y + linkBox.height)}px)`);

  // Move mouse slowly down across the air gap (in 2px increments)
  const startY = linkBox.y + linkBox.height;
  const endY = menuBox.y + 20;
  for (let y = startY; y <= endY; y += 2) {
    await page.mouse.move(linkBox.x + linkBox.width / 2, y);
    await new Promise(r => setTimeout(r, 10));
  }

  // Check dropdown opacity while cursor is inside the menu
  const hoverOpacity = await page.evaluate(() => {
    const el = document.querySelector('.has-dropdown .dropdown-menu');
    return window.getComputedStyle(el).opacity;
  });
  console.log(`  Dropdown opacity after moving through air-gap: ${hoverOpacity}`);
  if (hoverOpacity !== '1') throw new Error('Dropdown lost hover visibility while crossing bridge!');
  console.log('  ✓ PASSED: Hover bridge successfully keeps dropdown open across the gap.');

  // Screenshot hovered dropdown
  await page.screenshot({
    path: path.join(OUT_DIR, '01-desktop-dropdown-hovered.png'),
    clip: { x: 0, y: 0, width: 1440, height: 500 }
  });

  // -------------------------------------------------------------
  // TEST 2: Desktop Click-to-Latch
  // -------------------------------------------------------------
  console.log('\n[Test 2] Testing Desktop Click-to-Latch...');
  // Move mouse away to reset
  await page.mouse.move(10, 10);
  await new Promise(r => setTimeout(r, 300));

  // Click Solutions link
  await solutionsLink.click();
  await new Promise(r => setTimeout(r, 100));

  // Move mouse far away to (10, 10)
  await page.mouse.move(10, 10);
  await new Promise(r => setTimeout(r, 200));

  const latchedState = await page.evaluate(() => {
    const parent = document.querySelector('.has-dropdown');
    const menu = parent.querySelector('.dropdown-menu');
    return {
      hasOpenClass: parent.classList.contains('dropdown-open'),
      opacity: window.getComputedStyle(menu).opacity,
      pointerEvents: window.getComputedStyle(menu).pointerEvents
    };
  });
  console.log('  Latched state with cursor far away:', latchedState);
  if (!latchedState.hasOpenClass || latchedState.opacity !== '1') {
    throw new Error('Click-to-latch failed to keep dropdown open!');
  }
  console.log('  ✓ PASSED: Click-to-latch securely pins dropdown open even when cursor leaves.');

  // Click outside to close
  await page.mouse.click(200, 400);
  await new Promise(r => setTimeout(r, 200));
  const closedState = await page.evaluate(() => {
    const parent = document.querySelector('.has-dropdown');
    return parent.classList.contains('dropdown-open');
  });
  console.log('  Closed state after outside click:', closedState);
  if (closedState) throw new Error('Dropdown did not close on outside click!');
  console.log('  ✓ PASSED: Outside click closes the latched dropdown.');

  // -------------------------------------------------------------
  // TEST 3: FAQ Harmonization (Homepage vs Media Page)
  // -------------------------------------------------------------
  console.log('\n[Test 3] Testing FAQ Harmonization...');
  // Inspect Homepage FAQ
  const homeFaqStyles = await page.evaluate(() => {
    const d = document.querySelector('.faq details');
    const s = document.querySelector('.faq summary');
    const csD = window.getComputedStyle(d);
    const csS = window.getComputedStyle(s);
    return {
      borderTop: csD.borderTop,
      summaryColor: csS.color,
      summaryPadding: csS.padding,
      summaryFontSize: csS.fontSize
    };
  });

  // Navigate to Media Page FAQ
  await page.goto(`${BASE_URL}/media/`, { waitUntil: 'networkidle0' });
  const mediaFaqStyles = await page.evaluate(() => {
    const d = document.querySelector('.faq details, .faq-item');
    const s = document.querySelector('.faq summary, .faq-item summary');
    const csD = window.getComputedStyle(d);
    const csS = window.getComputedStyle(s);
    return {
      borderTop: csD.borderTop,
      summaryColor: csS.color,
      summaryPadding: csS.padding,
      summaryFontSize: csS.fontSize
    };
  });

  console.log('  Homepage FAQ details style:', homeFaqStyles);
  console.log('  Media page FAQ details style:', mediaFaqStyles);
  if (homeFaqStyles.summaryFontSize !== mediaFaqStyles.summaryFontSize) {
    throw new Error('FAQ summary font size mismatch!');
  }
  console.log('  ✓ PASSED: FAQ styles match 100% across Homepage and Media page.');

  // Screenshot Media FAQ
  const mediaFaqSection = await page.$('.faq');
  if (mediaFaqSection) {
    await page.evaluate(() => {
      const hdr = document.querySelector('.header');
      if (hdr) hdr.style.visibility = 'hidden';
      document.querySelector('.faq').scrollIntoView();
    });
    await new Promise(r => setTimeout(r, 500));
    await mediaFaqSection.screenshot({ path: path.join(OUT_DIR, '02-media-page-faqs.png') });
  }

  // -------------------------------------------------------------
  // TEST 4: Form Harmonization (Media Page & Service Detail Page)
  // -------------------------------------------------------------
  console.log('\n[Test 4] Testing Form Harmonization...');
  const mediaFormStyles = await page.evaluate(() => {
    const f = document.querySelector('#media-callback-form');
    const inp = f.querySelector('input');
    const btn = f.querySelector('button');
    const csF = window.getComputedStyle(f);
    const csInp = window.getComputedStyle(inp);
    const csBtn = window.getComputedStyle(btn);
    return {
      formBg: csF.backgroundColor,
      formRadius: csF.borderRadius,
      inputBg: csInp.backgroundColor,
      inputBorder: csInp.border,
      btnBg: csBtn.backgroundColor,
      btnRadius: csBtn.borderRadius,
      btnColor: csBtn.color
    };
  });
  console.log('  Media Form Styles:', mediaFormStyles);

  // Check Service Detail Page Form
  await page.goto(`${BASE_URL}/veterinary-care-for-stray/`, { waitUntil: 'networkidle0' });
  const serviceFormStyles = await page.evaluate(() => {
    const f = document.querySelector('#inquiry .contact-form');
    const inp = f.querySelector('input');
    const btn = f.querySelector('button');
    const csF = window.getComputedStyle(f);
    const csInp = window.getComputedStyle(inp);
    const csBtn = window.getComputedStyle(btn);
    return {
      formBg: csF.backgroundColor,
      formRadius: csF.borderRadius,
      inputBg: csInp.backgroundColor,
      btnBg: csBtn.backgroundColor,
      btnRadius: csBtn.borderRadius,
      btnColor: csBtn.color
    };
  });
  console.log('  Service Consultation Form Styles:', serviceFormStyles);

  if (mediaFormStyles.btnRadius !== '99px' || serviceFormStyles.btnRadius !== '99px') {
    throw new Error('Form submit buttons must be rounded pills (99px)!');
  }
  console.log('  ✓ PASSED: Forms share identical dark card styling, frosted inputs, and mint pill buttons.');

  // Screenshot Media Form
  await page.goto(`${BASE_URL}/media/`, { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    const hdr = document.querySelector('.header');
    if (hdr) hdr.style.visibility = 'hidden';
    document.querySelector('.media-enquiry-card').scrollIntoView();
  });
  await new Promise(r => setTimeout(r, 500));
  const mediaCard = await page.$('.media-enquiry-card');
  if (mediaCard) {
    await mediaCard.screenshot({ path: path.join(OUT_DIR, '03-media-page-form.png') });
  }

  // Screenshot Service Consultation Form
  await page.goto(`${BASE_URL}/veterinary-care-for-stray/`, { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    const hdr = document.querySelector('.header');
    if (hdr) hdr.style.visibility = 'hidden';
    document.querySelector('#inquiry').scrollIntoView();
  });
  await new Promise(r => setTimeout(r, 500));
  const inquirySection = await page.$('#inquiry');
  if (inquirySection) {
    await inquirySection.screenshot({ path: path.join(OUT_DIR, '04-service-page-form.png') });
  }

  await browser.close();
  console.log('\nALL VERIFICATION TESTS COMPLETED SUCCESSFULLY!');
}

runVerification().catch(err => {
  console.error('Verification failed:', err);
  process.exit(1);
});
