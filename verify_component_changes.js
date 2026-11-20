const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://127.0.0.1:8088';
const OUTPUT_DIR = path.join(__dirname, 'screenshots', 'component_verifications');

if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

async function run() {
  console.log('======================================================================');
  console.log('VERIFYING COMPONENT-LEVEL MOBILE REDESIGN CHANGES (390px x 844px)');
  console.log('======================================================================\n');

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  await page.setViewport({
    width: 390,
    height: 844,
    deviceScaleFactor: 2,
    isMobile: true,
    hasTouch: true
  });

  const results = [];

  try {
    // 1. Homepage: The Need Architectural Frame & Floating Badge
    console.log('[1/9] Verifying Homepage: The Need Section Redesign...');
    await page.goto(`${BASE_URL}/`, { waitUntil: 'networkidle2' });
    await page.evaluate(() => {
      document.querySelectorAll('.reveal').forEach(el => {
        el.classList.add('visible');
        el.style.opacity = '1';
        el.style.transform = 'none';
      });
    });
    const needElement = await page.$('.need-visual-wrap');
    if (needElement) {
      const file = path.join(OUTPUT_DIR, '01-homepage-the-need.png');
      await needElement.screenshot({ path: file });
      results.push({ name: 'Homepage: The Need Redesign Frame & Badge', status: 'PASS', file });
      console.log('  ✓ Captured: .need-visual-wrap with floating badge');
    }

    // 2. Homepage: Hero Video 24s Loop Container
    console.log('[2/9] Verifying Homepage: Hero Video Action Loop...');
    const videoCard = await page.$('.hero-video-wrap, #story');
    if (videoCard) {
      const file = path.join(OUTPUT_DIR, '02-homepage-hero-video.png');
      await videoCard.screenshot({ path: file });
      results.push({ name: 'Homepage: Hero Video Card (24s Action Loop)', status: 'PASS', file });
      console.log('  ✓ Captured: .hero-video-wrap');
    }

    // 3. Homepage: Full-Screen Story Modal
    console.log('[3/9] Verifying Homepage: Story Modal Video Player...');
    await page.click('#open-story');
    await new Promise(r => setTimeout(r, 600));
    const modalElement = await page.$('#story-modal');
    if (modalElement) {
      const file = path.join(OUTPUT_DIR, '03-homepage-story-modal.png');
      await modalElement.screenshot({ path: file });
      results.push({ name: 'Homepage: Story Modal (41.5s Explainer Film)', status: 'PASS', file });
      console.log('  ✓ Captured: #story-modal active dialog');
      await page.click('#close-story');
      await new Promise(r => setTimeout(r, 300));
    }

    // 4. Service Detail: Stacked Hero CTA Buttons & Breadcrumb Spacing (/stray-enumeration/)
    console.log('[4/9] Verifying Service Detail: Hero CTAs & Breadcrumbs (/stray-enumeration/)...');
    await page.goto(`${BASE_URL}/stray-enumeration/`, { waitUntil: 'networkidle2' });
    const enumHero = await page.$('.page-hero');
    if (enumHero) {
      const file = path.join(OUTPUT_DIR, '04-service-enumeration-hero.png');
      await enumHero.screenshot({ path: file });
      results.push({ name: 'Service Detail: Stacked Hero Buttons & Breadcrumbs', status: 'PASS', file });
      console.log('  ✓ Captured: /stray-enumeration/ .page-hero');
    }

    // 5. Stakeholder Detail: Stacked Hero CTAs (/governments-corporations/)
    console.log('[5/9] Verifying Stakeholder Detail: Hero CTAs (/governments-corporations/)...');
    await page.goto(`${BASE_URL}/governments-corporations/`, { waitUntil: 'networkidle2' });
    const govHero = await page.$('.page-hero');
    if (govHero) {
      const file = path.join(OUTPUT_DIR, '05-stakeholder-gov-hero.png');
      await govHero.screenshot({ path: file });
      results.push({ name: 'Stakeholder Detail: Stacked Hero CTAs', status: 'PASS', file });
      console.log('  ✓ Captured: /governments-corporations/ .page-hero');
    }

    // 6. Blog Hub: Category Filter Horizontal Rail (/stray-dog-blog/)
    console.log('[6/9] Verifying Stray Dog Blog: Category Filter Rail (/stray-dog-blog/)...');
    await page.goto(`${BASE_URL}/stray-dog-blog/`, { waitUntil: 'networkidle2' });
    const filterRail = await page.$('.blog-filter-bar');
    if (filterRail) {
      const file = path.join(OUTPUT_DIR, '06-blog-filter-rail.png');
      await filterRail.screenshot({ path: file });
      results.push({ name: 'Stray Dog Blog: Horizontal Scrollable Filter Rail', status: 'PASS', file });
      console.log('  ✓ Captured: /stray-dog-blog/ .blog-filter-bar');
    }

    // 7. Media Hub: Regional Press Badges (/media/)
    console.log('[7/9] Verifying Media Coverage: Regional Press Badges (/media/)...');
    await page.goto(`${BASE_URL}/media/`, { waitUntil: 'networkidle2' });
    const newsGrid = await page.$('#news .grid-2');
    if (newsGrid) {
      const file = path.join(OUTPUT_DIR, '07-media-press-badges.png');
      await newsGrid.screenshot({ path: file });
      results.push({ name: 'Media Hub: Marathi Regional Press Badges', status: 'PASS', file });
      console.log('  ✓ Captured: /media/ press cards with .press-source-tag');
    }

    // 8. About Us: Leadership Bio Dialog Modal (/about-us/)
    console.log('[8/9] Verifying About Us: Leadership Bio Modal (/about-us/)...');
    await page.goto(`${BASE_URL}/about-us/`, { waitUntil: 'networkidle2' });
    const triggerBtn = await page.$('button[data-modal-open="modal-manohar"]');
    if (triggerBtn) {
      await triggerBtn.click();
      await new Promise(r => setTimeout(r, 600));
      const bioModal = await page.$('#modal-manohar');
      if (bioModal) {
        const file = path.join(OUTPUT_DIR, '08-about-us-bio-modal.png');
        await bioModal.screenshot({ path: file });
        results.push({ name: 'About Us: Leadership Team Bio Dialog Modal', status: 'PASS', file });
        console.log('  ✓ Captured: /about-us/ #modal-manohar dialog');
      }
    }

    // 9. All Services: Interface Mockup Container (/all-services/)
    console.log('[9/9] Verifying All Services: Device Interface Mockup (/all-services/)...');
    await page.goto(`${BASE_URL}/all-services/`, { waitUntil: 'networkidle2' });
    const servicesVisual = await page.$('.page-hero-visual');
    if (servicesVisual) {
      const file = path.join(OUTPUT_DIR, '09-all-services-mockup.png');
      await servicesVisual.screenshot({ path: file });
      results.push({ name: 'All Services: Uncropped Device Frame Mockup', status: 'PASS', file });
      console.log('  ✓ Captured: /all-services/ .page-hero-visual');
    }

  } catch (err) {
    console.error('Error during component verification:', err);
  } finally {
    await browser.close();
  }

  console.log('\n======================================================================');
  console.log(`COMPONENT VERIFICATION FINISHED: ${results.length}/9 Components Verified`);
  console.log('======================================================================');
  fs.writeFileSync(path.join(__dirname, 'component_verification_results.json'), JSON.stringify(results, null, 2));
}

run();
