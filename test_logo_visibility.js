const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://127.0.0.1:8088';
const OUTPUT_DIR = path.join(__dirname, 'screenshots', 'logo_verifications');

if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

async function run() {
  console.log('Launching browser to test logo visibility & header background...');
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const results = [];

  try {
    // 1. Desktop Test (1440x900)
    console.log('\n--- 1. Desktop 1440x900 Test ---');
    const desktopPage = await browser.newPage();
    await desktopPage.setViewport({ width: 1440, height: 900, deviceScaleFactor: 2 });
    await desktopPage.goto(`${BASE_URL}/`, { waitUntil: 'networkidle2' });

    const desktopHeader = await desktopPage.evaluate(() => {
      const header = document.querySelector('.header');
      const brandImg = document.querySelector('.header .brand img');
      const firstNavLink = document.querySelector('.navlinks a:not(.btn)');
      const headerStyle = window.getComputedStyle(header);
      const imgStyle = window.getComputedStyle(brandImg);
      const linkStyle = firstNavLink ? window.getComputedStyle(firstNavLink) : null;

      return {
        headerBg: headerStyle.backgroundColor,
        imgSrc: brandImg ? brandImg.currentSrc || brandImg.src : '',
        imgNaturalWidth: brandImg ? brandImg.naturalWidth : 0,
        imgNaturalHeight: brandImg ? brandImg.naturalHeight : 0,
        imgFilter: imgStyle.filter,
        linkColor: linkStyle ? linkStyle.color : '',
        imgVisible: brandImg && brandImg.naturalWidth > 0 && brandImg.offsetWidth > 0
      };
    });

    console.log('Desktop Header Audit:', desktopHeader);
    results.push({ name: 'Desktop Header', data: desktopHeader });

    // Capture desktop header
    const headerEl = await desktopPage.$('.header');
    if (headerEl) {
      await headerEl.screenshot({ path: path.join(OUTPUT_DIR, '01-desktop-header-logo.png') });
      console.log('Captured: 01-desktop-header-logo.png');
    }

    // Scroll to Insights section
    await desktopPage.evaluate(() => {
      const insights = document.getElementById('insights');
      if (insights) insights.scrollIntoView({ behavior: 'instant', block: 'start' });
    });
    await new Promise(r => setTimeout(r, 400));

    const insightsAudit = await desktopPage.evaluate(() => {
      const card1 = document.querySelector('#insights .insight-card');
      const card1Img = card1 ? card1.querySelector('img') : null;
      return {
        card1Src: card1Img ? card1Img.currentSrc || card1Img.src : '',
        card1NaturalWidth: card1Img ? card1Img.naturalWidth : 0,
        card1NaturalHeight: card1Img ? card1Img.naturalHeight : 0,
        card1Loaded: card1Img && card1Img.naturalWidth > 0
      };
    });
    console.log('Desktop Insights Card 1 Audit:', insightsAudit);
    results.push({ name: 'Desktop Insights Card 1', data: insightsAudit });

    const insightsEl = await desktopPage.$('#insights');
    if (insightsEl) {
      await insightsEl.screenshot({ path: path.join(OUTPUT_DIR, '02-desktop-insights-card1.png') });
      console.log('Captured: 02-desktop-insights-card1.png');
    }

    // Scroll to Footer
    await desktopPage.evaluate(() => {
      const footer = document.querySelector('footer');
      if (footer) footer.scrollIntoView({ behavior: 'instant', block: 'end' });
    });
    await new Promise(r => setTimeout(r, 400));

    const footerAudit = await desktopPage.evaluate(() => {
      const footerLogo = document.querySelector('footer .brand img');
      const imgStyle = footerLogo ? window.getComputedStyle(footerLogo) : null;
      return {
        footerLogoSrc: footerLogo ? footerLogo.currentSrc || footerLogo.src : '',
        footerLogoNaturalWidth: footerLogo ? footerLogo.naturalWidth : 0,
        footerLogoFilter: imgStyle ? imgStyle.filter : '',
        footerLogoLoaded: footerLogo && footerLogo.naturalWidth > 0
      };
    });
    console.log('Desktop Footer Audit:', footerAudit);
    results.push({ name: 'Desktop Footer Logo', data: footerAudit });

    const footerEl = await desktopPage.$('footer');
    if (footerEl) {
      await footerEl.screenshot({ path: path.join(OUTPUT_DIR, '03-desktop-footer-logo.png') });
      console.log('Captured: 03-desktop-footer-logo.png');
    }
    await desktopPage.close();

    // 2. Mobile Test iPhone 16 Pro Max (440x956)
    console.log('\n--- 2. Mobile 440x956 (iPhone 16 Pro Max) ---');
    const mobilePage440 = await browser.newPage();
    await mobilePage440.setViewport({ width: 440, height: 956, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    await mobilePage440.goto(`${BASE_URL}/`, { waitUntil: 'networkidle2' });

    const mobileHeader440 = await mobilePage440.evaluate(() => {
      const header = document.querySelector('.header');
      const brandImg = document.querySelector('.header .brand img');
      const menuBtn = document.querySelector('.menu');
      const headerStyle = window.getComputedStyle(header);
      const menuStyle = window.getComputedStyle(menuBtn);
      const imgStyle = window.getComputedStyle(brandImg);

      return {
        headerBg: headerStyle.backgroundColor,
        menuColor: menuStyle.color,
        imgNaturalWidth: brandImg ? brandImg.naturalWidth : 0,
        imgFilter: imgStyle.filter,
        imgVisible: brandImg && brandImg.naturalWidth > 0 && brandImg.offsetWidth > 0
      };
    });
    console.log('Mobile 440 Header Audit:', mobileHeader440);
    results.push({ name: 'Mobile 440 Header', data: mobileHeader440 });

    const header440El = await mobilePage440.$('.header');
    if (header440El) {
      await header440El.screenshot({ path: path.join(OUTPUT_DIR, '05-mobile-header-logo-440.png') });
      console.log('Captured: 05-mobile-header-logo-440.png');
    }

    // Open mobile menu
    await mobilePage440.click('.menu');
    await new Promise(r => setTimeout(r, 300));
    const navlinksAudit = await mobilePage440.evaluate(() => {
      const navlinks = document.querySelector('.navlinks');
      const style = window.getComputedStyle(navlinks);
      const firstA = navlinks.querySelector('a:not(.btn)');
      const aStyle = firstA ? window.getComputedStyle(firstA) : null;
      return {
        navBg: style.backgroundColor,
        isOpen: navlinks.classList.contains('open'),
        linkColor: aStyle ? aStyle.color : ''
      };
    });
    console.log('Mobile Menu Open Audit:', navlinksAudit);
    results.push({ name: 'Mobile 440 Menu Open', data: navlinksAudit });

    await mobilePage440.screenshot({ path: path.join(OUTPUT_DIR, '07-mobile-drawer-open.png'), clip: { x: 0, y: 0, width: 440, height: 600 } });
    console.log('Captured: 07-mobile-drawer-open.png');

    // Close menu
    await mobilePage440.click('.menu');
    await new Promise(r => setTimeout(r, 200));

    // Scroll to Insights on Mobile
    await mobilePage440.evaluate(() => {
      const insights = document.getElementById('insights');
      if (insights) insights.scrollIntoView({ behavior: 'instant', block: 'start' });
    });
    await new Promise(r => setTimeout(r, 400));
    await mobilePage440.screenshot({ path: path.join(OUTPUT_DIR, '06-mobile-insights-card1.png'), clip: { x: 0, y: 0, width: 440, height: 956 } });
    console.log('Captured: 06-mobile-insights-card1.png');

    // Scroll to Footer on Mobile
    await mobilePage440.evaluate(() => {
      const footer = document.querySelector('footer');
      if (footer) footer.scrollIntoView({ behavior: 'instant', block: 'end' });
    });
    await new Promise(r => setTimeout(r, 400));
    await mobilePage440.screenshot({ path: path.join(OUTPUT_DIR, '08-mobile-footer-logo.png'), clip: { x: 0, y: 0, width: 440, height: 956 } });
    console.log('Captured: 08-mobile-footer-logo.png');

    await mobilePage440.close();

    // 3. Mobile Test iPhone 12/13/14 (390x844)
    console.log('\n--- 3. Mobile 390x844 (iPhone 12/13/14) ---');
    const mobilePage390 = await browser.newPage();
    await mobilePage390.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
    await mobilePage390.goto(`${BASE_URL}/`, { waitUntil: 'networkidle2' });

    const header390El = await mobilePage390.$('.header');
    if (header390El) {
      await header390El.screenshot({ path: path.join(OUTPUT_DIR, '04-mobile-header-logo-390.png') });
      console.log('Captured: 04-mobile-header-logo-390.png');
    }
    await mobilePage390.close();

    console.log('\n=========================================');
    console.log('ALL VERIFICATION AUDITS COMPLETED SUCCESSFULLY');
    console.log('=========================================');
    console.log(JSON.stringify(results, null, 2));

  } catch (err) {
    console.error('Test execution failed:', err);
    process.exit(1);
  } finally {
    await browser.close();
  }
}

run();
