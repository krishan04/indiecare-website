import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://localhost:8088';
const OUT_DIR = path.join(process.cwd(), 'screenshots', 'homepage_overlap_audit');

if (!fs.existsSync(OUT_DIR)) {
  fs.mkdirSync(OUT_DIR, { recursive: true });
}

async function auditOverlap() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  const viewports = [
    { name: 'desktop-1440', width: 1440, height: 900 },
    { name: 'desktop-1280', width: 1280, height: 800 },
    { name: 'tablet-768', width: 768, height: 1024 },
    { name: 'mobile-390', width: 390, height: 844 },
    { name: 'mobile-375', width: 375, height: 667 }
  ];

  for (const vp of viewports) {
    console.log(`\nAuditing viewport: ${vp.name} (${vp.width}x${vp.height})...`);
    await page.setViewport({ width: vp.width, height: vp.height });
    await page.goto(`${BASE_URL}/`, { waitUntil: 'networkidle0' });

    // 1. Check Horizontal Overflow
    const overflowInfo = await page.evaluate(() => {
      const docWidth = document.documentElement.clientWidth;
      const scrollWidth = document.documentElement.scrollWidth;
      const bodyScrollWidth = document.body.scrollWidth;
      const overflowingElements = [];

      document.querySelectorAll('*').forEach(el => {
        const rect = el.getBoundingClientRect();
        if (rect.right > docWidth + 1) {
          overflowingElements.push({
            tag: el.tagName,
            id: el.id,
            className: el.className,
            right: rect.right,
            docWidth
          });
        }
      });

      return {
        hasOverflow: scrollWidth > docWidth || bodyScrollWidth > docWidth,
        docWidth,
        scrollWidth,
        bodyScrollWidth,
        overflowingElements: overflowingElements.slice(0, 10)
      };
    });

    console.log(`[${vp.name}] Horizontal Overflow:`, overflowInfo.hasOverflow ? 'DETECTED!' : 'NONE');
    if (overflowInfo.hasOverflow) {
      console.log('Overflowing details:', JSON.stringify(overflowInfo, null, 2));
    }

    // 2. Check for Specific Overlaps (Header vs Hero, Badges vs Text, Floating elements)
    const overlapFindings = await page.evaluate(() => {
      const issues = [];
      
      // Check sticky header collision with hero content
      const header = document.getElementById('site-header');
      const announcement = document.querySelector('.announcement');
      const hero = document.querySelector('.hero, .home-hero, section:first-of-type');

      if (header && announcement) {
        const hRect = header.getBoundingClientRect();
        const aRect = announcement.getBoundingClientRect();
        // Check if header is covering announcement or vice versa
      }

      // Check all section headings and text blocks for overlapping bounding boxes with adjacent cards
      const sections = document.querySelectorAll('section');
      sections.forEach((sec, sIdx) => {
        const cards = sec.querySelectorAll('.feature-card, .card, .insight-card, .trust-item, .training-card');
        for (let i = 0; i < cards.length; i++) {
          for (let j = i + 1; j < cards.length; j++) {
            const r1 = cards[i].getBoundingClientRect();
            const r2 = cards[j].getBoundingClientRect();
            // check intersection
            const xOverlap = Math.max(0, Math.min(r1.right, r2.right) - Math.max(r1.left, r2.left));
            const yOverlap = Math.max(0, Math.min(r1.bottom, r2.bottom) - Math.max(r1.top, r2.top));
            if (xOverlap > 5 && yOverlap > 5) {
              issues.push({
                type: 'CARD_OVERLAP',
                section: sec.className || `section-${sIdx}`,
                card1: cards[i].className,
                card2: cards[j].className,
                xOverlap,
                yOverlap
              });
            }
          }
        }
      });

      // Check for floating badges overlapping text or buttons
      const badges = document.querySelectorAll('.need-floating-badge, .floating-badge, .pill');
      badges.forEach(b => {
        const bRect = b.getBoundingClientRect();
        const parent = b.parentElement;
        if (parent) {
          const siblings = parent.querySelectorAll('h1, h2, h3, p, button, a:not(.need-floating-badge)');
          siblings.forEach(s => {
            const sRect = s.getBoundingClientRect();
            const xOverlap = Math.max(0, Math.min(bRect.right, sRect.right) - Math.max(bRect.left, sRect.left));
            const yOverlap = Math.max(0, Math.min(bRect.bottom, sRect.bottom) - Math.max(bRect.top, sRect.top));
            if (xOverlap > 10 && yOverlap > 10) {
              issues.push({
                type: 'BADGE_TEXT_OVERLAP',
                badgeText: b.textContent.trim().slice(0, 30),
                siblingText: s.textContent.trim().slice(0, 30),
                xOverlap,
                yOverlap
              });
            }
          });
        }
      });

      return issues;
    });

    console.log(`[${vp.name}] Layout Overlap Findings:`, overlapFindings.length > 0 ? overlapFindings : 'NONE DETECTED');

    // 3. Capture section screenshots for visual review
    if (vp.name === 'desktop-1440' || vp.name === 'mobile-390') {
      // Top Hero area
      await page.screenshot({
        path: path.join(OUT_DIR, `${vp.name}-01-hero.png`),
        clip: { x: 0, y: 0, width: vp.width, height: 750 }
      });
      // Middle area (Training & Feeding)
      await page.evaluate(() => window.scrollTo(0, 1500));
      await new Promise(r => setTimeout(r, 200));
      await page.screenshot({
        path: path.join(OUT_DIR, `${vp.name}-02-training-feeding.png`),
        clip: { x: 0, y: 0, width: vp.width, height: 750 }
      });
      // Bottom area (Insights & Footer)
      await page.evaluate(() => window.scrollTo(0, 3200));
      await new Promise(r => setTimeout(r, 200));
      await page.screenshot({
        path: path.join(OUT_DIR, `${vp.name}-03-insights-footer.png`),
        clip: { x: 0, y: 0, width: vp.width, height: 750 }
      });
    }
  }

  await browser.close();
  console.log('\nAudit completed! Screenshots saved to:', OUT_DIR);
}

auditOverlap().catch(err => {
  console.error('Audit failed:', err);
  process.exit(1);
});
