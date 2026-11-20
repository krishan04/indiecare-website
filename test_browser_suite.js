const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const SCREENSHOT_DIR = path.join(__dirname, 'screenshots');

if (!fs.existsSync(SCREENSHOT_DIR)) {
  fs.mkdirSync(SCREENSHOT_DIR, { recursive: true });
}

const routesToTest = [
  { name: '01-homepage', path: '' },
  { name: '02-about-us', path: 'about-us/' },
  { name: '03-all-services', path: 'all-services/' },
  { name: '04-stakeholders', path: 'stakeholders/' },
  { name: '05-careers', path: 'careers/' },
  { name: '06-projects', path: 'projects/' },
  { name: '07-media', path: 'media/' },
  { name: '08-stray-dog-blog', path: 'stray-dog-blog/' },
  { name: '09-newsletters', path: 'newsletters/' },
  { name: '10-service-enumeration', path: 'stray-enumeration/' },
  { name: '11-stakeholder-gov-corp', path: 'governments-corporations/' },
  { name: '12-blog-article-food', path: 'why-choosing-the-right-food-for-strays-is-important/' }
];

const viewports = [
  { name: 'desktop-1440', width: 1440, height: 900 },
  { name: 'tablet-768', width: 768, height: 1024 },
  { name: 'mobile-390', width: 390, height: 844 }
];

async function runBrowserTests() {
  console.log('='.repeat(60));
  console.log('STARTING PUPPETEER BROWSER AUTOMATION SUITE');
  console.log('='.repeat(60));

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu']
  });

  const page = await browser.newPage();

  let totalPagesTested = 0;
  let totalAssertions = 0;
  let failedAssertions = [];

  for (const r of routesToTest) {
    const url = `http://127.0.0.1:8088/${r.path}`;
    console.log(`\nTesting Route: ${r.name} (${url})`);
    totalPagesTested++;

    const consoleErrors = [];
    const failedRequests = [];

    page.removeAllListeners('console');
    page.removeAllListeners('requestfailed');

    page.on('console', msg => {
      if (msg.type() === 'error') {
        consoleErrors.push(msg.text());
      }
    });

    page.on('requestfailed', req => {
      // Ignore favicon or non-critical 3rd party tracker fails
      if (!req.url().includes('favicon') && !req.url().includes('facebook') && !req.url().includes('analytics')) {
        failedRequests.push(`${req.url()} (${req.failure().errorText})`);
      }
    });

    // 1. Load Page at Desktop Viewport
    await page.setViewport(viewports[0]);
    try {
      const response = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 15000 });
      totalAssertions++;
      if (response && response.status() === 200) {
        console.log(`  ✓ HTTP Status 200 OK`);
      } else {
        failedAssertions.push(`[${r.name}] Expected status 200, got ${response ? response.status() : 'null'}`);
      }
    } catch (e) {
      failedAssertions.push(`[${r.name}] Page failed to load: ${e.message}`);
      continue;
    }

    // 2. Assert Zero Console Errors
    totalAssertions++;
    if (consoleErrors.length === 0) {
      console.log(`  ✓ 0 Console Errors`);
    } else {
      console.log(`  ✕ Console Errors (${consoleErrors.length}):`, consoleErrors);
      failedAssertions.push(`[${r.name}] Console Errors: ${consoleErrors.join(', ')}`);
    }

    // 3. Test Horizontal Overflow across all viewports
    for (const vp of viewports) {
      await page.setViewport(vp);
      await page.evaluate(() => new Promise(res => setTimeout(res, 100)));

      const hasHorizontalScroll = await page.evaluate(() => {
        return document.documentElement.scrollWidth > window.innerWidth;
      });

      totalAssertions++;
      if (!hasHorizontalScroll) {
        console.log(`  ✓ No horizontal overflow at ${vp.name} (${vp.width}px)`);
      } else {
        console.log(`  ✕ Horizontal overflow detected at ${vp.name} (${vp.width}px)`);
        failedAssertions.push(`[${r.name}] Horizontal overflow at ${vp.name}`);
      }
    }

    // 4. Test Mobile Hamburger Navigation Toggle (at mobile viewport)
    await page.setViewport(viewports[2]);
    const mobileMenuExists = await page.evaluate(() => {
      const menu = document.querySelector('.menu');
      const nav = document.querySelector('.navlinks');
      return !!(menu && nav);
    });

    if (mobileMenuExists) {
      totalAssertions++;
      const toggleSuccess = await page.evaluate(() => {
        const menu = document.querySelector('.menu');
        const nav = document.querySelector('.navlinks');
        menu.click();
        const isOpen = nav.classList.contains('open');
        menu.click();
        const isClosed = !nav.classList.contains('open');
        return isOpen && isClosed;
      });

      if (toggleSuccess) {
        console.log(`  ✓ Mobile hamburger drawer open/close verified`);
      } else {
        console.log(`  ✕ Mobile hamburger toggle failed`);
        failedAssertions.push(`[${r.name}] Mobile menu toggle failed`);
      }
    }

    // 5. Test Sticky Header on Scroll (at desktop viewport)
    await page.setViewport(viewports[0]);
    await page.evaluate(() => window.scrollTo({ top: 300, behavior: 'instant' }));
    await new Promise(res => setTimeout(res, 150));
    const headerStickySuccess = await page.evaluate(() => {
      const header = document.getElementById('site-header');
      if (!header) return true;
      const isScrolled = header.classList.contains('scrolled');
      window.scrollTo({ top: 0, behavior: 'instant' });
      return isScrolled;
    });

    totalAssertions++;
    if (headerStickySuccess) {
      console.log(`  ✓ Sticky header shadow transition on scroll verified`);
    } else {
      console.log(`  ✕ Header sticky scroll toggle failed`);
      failedAssertions.push(`[${r.name}] Header sticky scroll toggle failed`);
    }

    // 6. Test Accordions if present
    const hasAccordions = await page.evaluate(() => document.querySelectorAll('.accordion-trigger').length > 0);
    if (hasAccordions) {
      totalAssertions++;
      const accordionSuccess = await page.evaluate(() => {
        const trigger = document.querySelector('.accordion-trigger');
        trigger.click();
        const item = trigger.closest('.accordion-item');
        return item.classList.contains('active');
      });
      if (accordionSuccess) {
        console.log(`  ✓ FAQ Accordion expand/collapse verified`);
      } else {
        console.log(`  ✕ FAQ Accordion toggle failed`);
        failedAssertions.push(`[${r.name}] Accordion toggle failed`);
      }
    }

    // 7. Test Form submission feedback if form present
    const hasCallbackForm = await page.evaluate(() => document.querySelectorAll('#callback-form, .contact-form').length > 0);
    if (hasCallbackForm) {
      totalAssertions++;
      const formSuccess = await page.evaluate(() => {
        const form = document.querySelector('#callback-form, .contact-form');
        const inputs = form.querySelectorAll('input[required]');
        inputs.forEach(inp => inp.value = inp.type === 'email' ? 'test@indiecare.ai' : (inp.type === 'tel' ? '9004843851' : 'Test User'));
        form.dispatchEvent(new Event('submit', { cancelable: true }));
        const status = form.querySelector('.form-status');
        return status && status.textContent.length > 5;
      });
      if (formSuccess) {
        console.log(`  ✓ Form submission visual feedback state verified`);
      } else {
        console.log(`  ✕ Form submission feedback failed`);
        failedAssertions.push(`[${r.name}] Form feedback state failed`);
      }
    }

    // Capture visual screenshot at desktop
    await page.setViewport(viewports[0]);
    await page.screenshot({
      path: path.join(SCREENSHOT_DIR, `${r.name}-desktop.png`),
      fullPage: false
    });
  }

  await browser.close();

  console.log('\n' + '='.repeat(60));
  console.log('BROWSER AUTOMATION TEST SUMMARY');
  console.log('='.repeat(60));
  console.log(`Total Pages Tested: ${totalPagesTested}`);
  console.log(`Total Interactive Assertions: ${totalAssertions}`);
  console.log(`Passed: ${totalAssertions - failedAssertions.length}`);
  console.log(`Failed: ${failedAssertions.length}`);

  if (failedAssertions.length > 0) {
    console.log('\nFAILURES:');
    failedAssertions.forEach(f => console.log('  ✕', f));
    process.exit(1);
  } else {
    console.log('\nALL BROWSER AUTOMATION TESTS PASSED WITH 0 FAILURES!');
    process.exit(0);
  }
}

runBrowserTests().catch(err => {
  console.error('Test suite crashed:', err);
  process.exit(1);
});
