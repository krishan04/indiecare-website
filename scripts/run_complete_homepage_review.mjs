import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const REVIEW_DIR = path.join(process.cwd(), 'screenshots', 'complete_homepage_review');
if (!fs.existsSync(REVIEW_DIR)) fs.mkdirSync(REVIEW_DIR, { recursive: true });

async function runReview() {
  console.log('Starting automated comprehensive review of complete homepage...');
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  const consoleErrors = [];
  page.on('console', msg => {
    if (msg.type() === 'error') consoleErrors.push(msg.text());
  });
  page.on('pageerror', err => consoleErrors.push(err.toString()));

  // 1. Audit Viewports: 1440px (Desktop), 768px (Tablet), 390px (Mobile), 375px (Small Mobile)
  const viewports = [
    { name: 'Desktop (1440px)', width: 1440, height: 900 },
    { name: 'Tablet (768px)', width: 768, height: 1024 },
    { name: 'Mobile (390px)', width: 390, height: 844 },
    { name: 'Small Mobile (375px)', width: 375, height: 667 }
  ];

  const viewportResults = [];

  for (const vp of viewports) {
    await page.setViewport({ width: vp.width, height: vp.height });
    await page.goto('http://localhost:8088/', { waitUntil: 'domcontentloaded' });
    await new Promise(r => setTimeout(r, 600));

    const metrics = await page.evaluate(() => {
      const docW = document.documentElement.clientWidth;
      const docScrollW = document.documentElement.scrollWidth;
      const bodyScrollW = document.body.scrollWidth;
      const maxScroll = Math.max(docScrollW, bodyScrollW);
      return {
        clientWidth: docW,
        scrollWidth: maxScroll,
        hasHorizontalOverflow: maxScroll > docW
      };
    });

    viewportResults.push({ ...vp, ...metrics });
    console.log(`Viewport ${vp.name}: width=${metrics.clientWidth}, scrollWidth=${metrics.scrollWidth}, overflow=${metrics.hasHorizontalOverflow}`);
  }

  // 2. Section by Section Visual Capture & Semantic Audit (Desktop 1440px)
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://localhost:8088/', { waitUntil: 'domcontentloaded' });
  await new Promise(r => setTimeout(r, 800));

  // Reveal all animations so screenshots are full opacity
  await page.evaluate(() => {
    document.querySelectorAll('.reveal').forEach(el => el.classList.add('visible'));
  });

  const sectionSelectors = [
    { id: 'header', title: 'Top Announcement & Sticky Header Navigation', sel: '#site-header' },
    { id: 'hero', title: 'Hero Section (Headline, Story Video & Live Dog IDs Badge)', sel: 'section.hero' },
    { id: 'trust', title: 'Institutional Trust Strip (IIT, IIM, Wadhwani AI, AIC-RNTU)', sel: 'section.trust' },
    { id: 'problem', title: 'Problem & Need Matrix (Severity Coded Risk Cards)', sel: 'section.problem-section' },
    { id: 'platform', title: 'The IndieCare Platform Showcase (One Photo Digital ID Mockup)', sel: '.platform' },
    { id: 'solutions', title: 'Stakeholder Solutions Hub (Municipal, Corporate, NGO, Caregiver)', sel: 'section#solutions' },
    { id: 'process', title: 'Implementation Process (5-Step Action Framework)', sel: '.process-hub' },
    { id: 'impact', title: 'Impact Metrics & Live Enumeration Counters', sel: 'section#impact' },
    { id: 'training', title: 'Training Reels (Interactive Stage Player & Field Guides)', sel: 'section#training' },
    { id: 'feeding', title: 'Structured Feeding Drives & Ground Protocols', sel: 'section#feeding' },
    { id: 'milestones', title: 'Institutional Milestones & Validation Timeline', sel: 'section#milestones' },
    { id: 'insights', title: 'Latest Insights & Scientific Welfare Research', sel: 'section#insights' },
    { id: 'contact', title: 'Conversion & Callback Connect CTA', sel: 'section#contact' },
    { id: 'faq', title: 'Searchable FAQ Accordion with Live Instant Filter', sel: 'section#faq' },
    { id: 'footer', title: 'Site Footer & Back-to-Top Navigation', sel: 'footer.footer' }
  ];

  const sectionAudit = [];

  for (const s of sectionSelectors) {
    const el = await page.$(s.sel);
    if (el) {
      await el.scrollIntoView();
      await new Promise(r => setTimeout(r, 250));
      const shotFile = `${s.id}-section.png`;
      const shotPath = path.join(REVIEW_DIR, shotFile);
      await el.screenshot({ path: shotPath });

      const elInfo = await page.evaluate((selector) => {
        const target = document.querySelector(selector);
        if (!target) return null;
        const rect = target.getBoundingClientRect();
        return {
          width: Math.round(rect.width),
          height: Math.round(rect.height),
          interactiveElementsCount: target.querySelectorAll('a, button, input, select, textarea').length,
          imagesCount: target.querySelectorAll('img').length,
          headings: Array.from(target.querySelectorAll('h1, h2, h3, h4, h5, h6')).map(h => ({
            tag: h.tagName,
            text: h.innerText.replace(/\n/g, ' ').trim().slice(0, 70)
          }))
        };
      }, s.sel);

      sectionAudit.push({ ...s, ...elInfo, filename: shotFile });
      console.log(`Audited & Captured: ${s.title}`);
    } else {
      sectionAudit.push({ ...s, found: false });
      console.warn(`Section not found: ${s.sel}`);
    }
  }

  // 3. Interactive Component Testing
  // A. FAQ Live Search Test
  const faqSearchTest = await page.evaluate(() => {
    const searchInput = document.getElementById('faq-search');
    const faqItems = document.querySelectorAll('.faq details');
    if (!searchInput) return { supported: false };

    searchInput.value = 'bite';
    searchInput.dispatchEvent(new Event('input', { bubbles: true }));

    const visibleAfterSearch = Array.from(faqItems).filter(item => item.style.display !== 'none').length;

    const clearBtn = document.getElementById('faq-clear');
    if (clearBtn) clearBtn.click();
    const visibleAfterClear = Array.from(faqItems).filter(item => item.style.display !== 'none').length;

    return {
      supported: true,
      totalFaq: faqItems.length,
      visibleForBiteQuery: visibleAfterSearch,
      visibleAfterReset: visibleAfterClear
    };
  });

  // B. Platform Phone Tab Switch Test
  const platformTabsTest = await page.evaluate(() => {
    const tabs = document.querySelectorAll('.platform .feature');
    const results = [];
    tabs.forEach((tab, idx) => {
      tab.click();
      const activeScreen = document.querySelector('.phone-screen.active');
      const activeScreenIdx = activeScreen ? activeScreen.getAttribute('data-screen') : null;
      results.push({
        tabIdx: idx,
        tabName: tab.querySelector('strong') ? tab.querySelector('strong').innerText : '',
        activeScreenMatches: parseInt(activeScreenIdx) === idx
      });
    });
    if (tabs[0]) tabs[0].click();
    return results;
  });

  const fullReport = {
    timestamp: new Date().toISOString(),
    viewports: viewportResults,
    sections: sectionAudit,
    faqTest: faqSearchTest,
    platformTest: platformTabsTest,
    consoleErrors
  };

  fs.writeFileSync(path.join(REVIEW_DIR, 'audit_summary.json'), JSON.stringify(fullReport, null, 2));
  console.log('Automated comprehensive review completed successfully!');
  await browser.close();
}

runReview().catch(err => {
  console.error('Audit failed:', err);
  process.exit(1);
});
