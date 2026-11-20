const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://127.0.0.1:8088';
const OUTPUT_DIR = path.join(__dirname, 'screenshots', 'navbar_redesign');

if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

async function run() {
  console.log('Starting Navbar Redesign & Horizontal Logo Verification Suite...\n');
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  try {
    // 1. DESKTOP TEST (1440x900)
    console.log('--- 1. Desktop Test (1440px) ---');
    const desktopPage = await browser.newPage();
    await desktopPage.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
    await desktopPage.goto(`${BASE_URL}/`, { waitUntil: 'networkidle2' });

    const desktopAudit = await desktopPage.evaluate(() => {
      const header = document.querySelector('.header');
      const logo = document.querySelector('.header .brand img');
      const headerRect = header.getBoundingClientRect();
      const logoRect = logo.getBoundingClientRect();
      const solutionsDropdown = document.querySelector('.dropdown-solutions');
      const stakeholdersDropdown = document.querySelector('.dropdown-stakeholders');

      return {
        headerHeight: headerRect.height,
        logoWidth: logoRect.width,
        logoHeight: logoRect.height,
        logoTop: logoRect.top,
        logoBottom: logoRect.bottom,
        headerBottom: headerRect.bottom,
        isContained: logoRect.bottom <= headerRect.bottom,
        logoNaturalWidth: logo.naturalWidth,
        logoNaturalHeight: logo.naturalHeight,
        hasSolutionsDropdown: !!solutionsDropdown,
        hasStakeholdersDropdown: !!stakeholdersDropdown
      };
    });

    console.log('Desktop Header Audit:', desktopAudit);
    if (!desktopAudit.isContained) {
      throw new Error(`Logo overflows header on Desktop! Logo bottom: ${desktopAudit.logoBottom}, Header bottom: ${desktopAudit.headerBottom}`);
    }

    // Capture desktop header default
    const headerEl = await desktopPage.$('.header');
    await headerEl.screenshot({ path: path.join(OUTPUT_DIR, '01-desktop-navbar-default.png') });
    console.log('Captured: 01-desktop-navbar-default.png');

    // Test Solutions Dropdown Hover
    await desktopPage.hover('.has-dropdown:nth-child(2)');
    await new Promise(r => setTimeout(r, 400));
    await desktopPage.screenshot({
      path: path.join(OUTPUT_DIR, '02-desktop-solutions-dropdown.png'),
      clip: { x: 0, y: 0, width: 1440, height: 550 }
    });
    console.log('Captured: 02-desktop-solutions-dropdown.png');

    // Test Stakeholders Dropdown Hover
    await desktopPage.hover('.has-dropdown:nth-child(3)');
    await new Promise(r => setTimeout(r, 400));
    await desktopPage.screenshot({
      path: path.join(OUTPUT_DIR, '03-desktop-stakeholders-dropdown.png'),
      clip: { x: 0, y: 0, width: 1440, height: 500 }
    });
    console.log('Captured: 03-desktop-stakeholders-dropdown.png');

    // Test Scrolled Glassmorphic State
    await desktopPage.evaluate(() => window.scrollTo(0, 300));
    await new Promise(r => setTimeout(r, 300));
    await headerEl.screenshot({ path: path.join(OUTPUT_DIR, '04-desktop-navbar-scrolled.png') });
    console.log('Captured: 04-desktop-navbar-scrolled.png');

    await desktopPage.close();

    // 2. MOBILE TEST (iPhone 16 Pro Max - 440px)
    console.log('\n--- 2. Mobile Test (440px iPhone 16 Pro Max) ---');
    const mobilePage440 = await browser.newPage();
    await mobilePage440.setViewport({ width: 440, height: 956, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    await mobilePage440.goto(`${BASE_URL}/`, { waitUntil: 'networkidle2' });

    const mobileAudit440 = await mobilePage440.evaluate(() => {
      const header = document.querySelector('.header');
      const logo = document.querySelector('.header .brand img');
      const menuBtn = document.querySelector('.menu-toggle');
      const headerRect = header.getBoundingClientRect();
      const logoRect = logo.getBoundingClientRect();

      return {
        headerHeight: headerRect.height,
        logoWidth: logoRect.width,
        logoHeight: logoRect.height,
        logoTop: logoRect.top,
        logoBottom: logoRect.bottom,
        headerBottom: headerRect.bottom,
        isContained: logoRect.bottom <= headerRect.bottom,
        overflowPixels: Math.max(0, logoRect.bottom - headerRect.bottom),
        menuBtnVisible: !!menuBtn && menuBtn.offsetWidth > 0
      };
    });

    console.log('Mobile 440px Audit:', mobileAudit440);
    if (!mobileAudit440.isContained) {
      throw new Error(`Mobile 440px Logo OVERFLOWS header! Overflow: ${mobileAudit440.overflowPixels}px`);
    }

    // Capture mobile top header (announcement + navbar + hero)
    await mobilePage440.screenshot({
      path: path.join(OUTPUT_DIR, '05-mobile-header-contained-440.png'),
      clip: { x: 0, y: 0, width: 440, height: 350 }
    });
    console.log('Captured: 05-mobile-header-contained-440.png');

    // Open Mobile Drawer
    await mobilePage440.click('.menu-toggle');
    await new Promise(r => setTimeout(r, 400));

    const drawerAudit = await mobilePage440.evaluate(() => {
      const navlinks = document.querySelector('.navlinks');
      const toggle = document.querySelector('.menu-toggle');
      return {
        isDrawerOpen: navlinks.classList.contains('open'),
        isHamburgerActive: toggle.classList.contains('is-active')
      };
    });
    console.log('Drawer Open Audit:', drawerAudit);

    await mobilePage440.screenshot({
      path: path.join(OUTPUT_DIR, '06-mobile-drawer-open-440.png'),
      clip: { x: 0, y: 0, width: 440, height: 800 }
    });
    console.log('Captured: 06-mobile-drawer-open-440.png');

    // Click Solutions Dropdown inside Mobile Drawer
    await mobilePage440.click('.has-dropdown:nth-child(2) > .nav-link');
    await new Promise(r => setTimeout(r, 300));
    await mobilePage440.screenshot({
      path: path.join(OUTPUT_DIR, '07-mobile-solutions-accordion-open.png'),
      clip: { x: 0, y: 0, width: 440, height: 800 }
    });
    console.log('Captured: 07-mobile-solutions-accordion-open.png');

    await mobilePage440.close();

    // 3. MOBILE TEST (iPhone 12/13/14 - 390px)
    console.log('\n--- 3. Mobile Test (390px iPhone 12/13/14) ---');
    const mobilePage390 = await browser.newPage();
    await mobilePage390.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    await mobilePage390.goto(`${BASE_URL}/`, { waitUntil: 'networkidle2' });

    const mobileAudit390 = await mobilePage390.evaluate(() => {
      const header = document.querySelector('.header');
      const logo = document.querySelector('.header .brand img');
      const headerRect = header.getBoundingClientRect();
      const logoRect = logo.getBoundingClientRect();

      return {
        headerHeight: headerRect.height,
        logoWidth: logoRect.width,
        logoHeight: logoRect.height,
        isContained: logoRect.bottom <= headerRect.bottom,
        overflowPixels: Math.max(0, logoRect.bottom - headerRect.bottom)
      };
    });

    console.log('Mobile 390px Audit:', mobileAudit390);
    if (!mobileAudit390.isContained) {
      throw new Error(`Mobile 390px Logo OVERFLOWS header! Overflow: ${mobileAudit390.overflowPixels}px`);
    }

    await mobilePage390.screenshot({
      path: path.join(OUTPUT_DIR, '08-mobile-header-contained-390.png'),
      clip: { x: 0, y: 0, width: 390, height: 350 }
    });
    console.log('Captured: 08-mobile-header-contained-390.png');

    await mobilePage390.close();

    console.log('\n============================================================');
    console.log('ALL NAVBAR REDESIGN & LOGO VERIFICATIONS PASSED WITH 100% SUCCESS');
    console.log('============================================================');

  } catch (err) {
    console.error('Test execution failed:', err);
    process.exit(1);
  } finally {
    await browser.close();
  }
}

run();
