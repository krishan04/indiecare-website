/**
 * Standalone Automated Audit Script: Media Cropping & Spacing Scanner
 * 
 * Scans all IndieCare pages for:
 * 1. Horizontal viewport overflow (unwanted horizontal scrollbar).
 * 2. Media cropping / face decapitation risk (aspect ratio mismatch with center-crop).
 * 3. Excessive vertical dead space between sections (>140px).
 * 4. Broken or unrendered image elements.
 * 
 * Usage:
 *   node scripts/audit_media_and_spacing.mjs
 */

import fs from 'fs';
import path from 'path';
import puppeteer from 'puppeteer-core';

const PORT = 8088;
const BASE_URL = `http://localhost:${PORT}`;

// System Chrome path on macOS
const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

function findHtmlPages(dir, fileList = []) {
  const items = fs.readdirSync(dir);
  for (const item of items) {
    if (item.startsWith('.') || item === 'node_modules' || item === 'screenshots' || item === 'data') continue;
    const fullPath = path.join(dir, item);
    const stat = fs.statSync(fullPath);
    if (stat.isDirectory()) {
      findHtmlPages(fullPath, fileList);
    } else if (item === 'index.html' || (item.endsWith('.html') && !item.includes('preview') && !item.includes('dashboard') && !item.includes('Reference'))) {
      fileList.push(path.relative(process.cwd(), fullPath));
    }
  }
  return fileList;
}

async function runAudit() {
  console.log('='.repeat(70));
  console.log('INDIECARE AI: MEDIA CROPPING & SPACING AUDIT SCANNER');
  console.log('='.repeat(70));

  const pages = findHtmlPages(process.cwd());
  console.log(`Discovered ${pages.length} pages to audit across Mobile & Desktop viewports.\n`);

  if (!fs.existsSync(CHROME_PATH)) {
    console.error(`Chrome executable not found at: ${CHROME_PATH}`);
    process.exit(1);
  }

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const findings = {
    horizontalOverflow: [],
    croppedMedia: [],
    verticalSpacingIssues: [],
    brokenImages: []
  };

  const page = await browser.newPage();

  const viewports = [
    { name: 'Mobile', width: 390, height: 844 },
    { name: 'Desktop', width: 1440, height: 900 }
  ];

  for (let i = 0; i < pages.length; i++) {
    const relPage = pages[i];
    const pageUrl = `${BASE_URL}/${relPage.replace(/index\.html$/, '')}`;
    process.stdout.write(`[${i + 1}/${pages.length}] Auditing: ${relPage.padEnd(55)} `);

    let pageHasIssue = false;

    for (const vp of viewports) {
      await page.setViewport(vp);
      try {
        await page.goto(pageUrl, { waitUntil: 'domcontentloaded', timeout: 10000 });
      } catch (e) {
        continue;
      }

      const evalData = await page.evaluate((vpName) => {
        const issues = {
          overflow: false,
          cropped: [],
          gaps: [],
          broken: []
        };

        // 1. Horizontal overflow check
        const docWidth = document.documentElement.scrollWidth;
        const winWidth = window.innerWidth;
        if (docWidth > winWidth + 2) {
          issues.overflow = { docWidth, winWidth, diff: docWidth - winWidth };
        }

        // 2. Images audit
        const imgs = Array.from(document.querySelectorAll('img'));
        for (const img of imgs) {
          if (!img.src || img.getAttribute('aria-hidden') === 'true') continue;

          // Broken image check
          if (img.complete && img.naturalWidth === 0) {
            issues.broken.push({ src: img.src, alt: img.alt || 'no alt' });
            continue;
          }

          // Cropping analysis
          const rect = img.getBoundingClientRect();
          if (rect.width > 50 && rect.height > 50 && img.naturalWidth > 0 && img.naturalHeight > 0) {
            const renderedAspect = rect.width / rect.height;
            const naturalAspect = img.naturalWidth / img.naturalHeight;
            const style = window.getComputedStyle(img);

            if (style.objectFit === 'cover') {
              const aspectDiff = Math.abs(renderedAspect - naturalAspect) / naturalAspect;
              // If natural image is square/portrait (<=1.1) and rendered is landscape (>=1.5),
              // center-crop slices off >= 30-45% of vertical content (heads/faces).
              if (naturalAspect <= 1.15 && renderedAspect >= 1.45 && (style.objectPosition === '50% 50%' || style.objectPosition === 'center center')) {
                issues.cropped.push({
                  src: img.src.split('/').pop(),
                  class: img.className || img.parentElement?.className || 'unclassed',
                  naturalDim: `${img.naturalWidth}x${img.naturalHeight}`,
                  renderedDim: `${Math.round(rect.width)}x${Math.round(rect.height)}`,
                  aspectDiffPercent: Math.round(aspectDiff * 100),
                  risk: 'Head/Face Decapitation (Center-Cover on Square/Portrait)'
                });
              }
            }
          }
        }

        // 3. Excessive vertical spacing between consecutive sections
        const sections = Array.from(document.querySelectorAll('.section, section, footer, header'));
        for (let j = 0; j < sections.length - 1; j++) {
          const r1 = sections[j].getBoundingClientRect();
          const r2 = sections[j + 1].getBoundingClientRect();
          const gap = r2.top - r1.bottom;
          if (gap > 140) {
            issues.gaps.push({ gap: Math.round(gap), between: `${sections[j].tagName} & ${sections[j + 1].tagName}` });
          }
        }

        return issues;
      }, vp.name);

      if (evalData.overflow) {
        findings.horizontalOverflow.push({ page: relPage, viewport: vp.name, ...evalData.overflow });
        pageHasIssue = true;
      }
      if (evalData.cropped.length > 0) {
        findings.croppedMedia.push({ page: relPage, viewport: vp.name, items: evalData.cropped });
        pageHasIssue = true;
      }
      if (evalData.gaps.length > 0) {
        findings.verticalSpacingIssues.push({ page: relPage, viewport: vp.name, items: evalData.gaps });
        pageHasIssue = true;
      }
      if (evalData.broken.length > 0) {
        findings.brokenImages.push({ page: relPage, viewport: vp.name, items: evalData.broken });
        pageHasIssue = true;
      }
    }

    if (pageHasIssue) {
      console.log('⚠️  ISSUES FOUND');
    } else {
      console.log('✓ CLEAN');
    }
  }

  await browser.close();

  console.log('\n' + '='.repeat(70));
  console.log('AUDIT SUMMARY REPORT');
  console.log('='.repeat(70));
  console.log(`1. Horizontal Overflow Defects:   ${findings.horizontalOverflow.length}`);
  console.log(`2. Cropped Media / Head Cuts:      ${findings.croppedMedia.reduce((acc, c) => acc + c.items.length, 0)} instances`);
  console.log(`3. Excessive Vertical Dead Space:  ${findings.verticalSpacingIssues.reduce((acc, g) => acc + g.items.length, 0)} instances`);
  console.log(`4. Broken / Unloaded Images:       ${findings.brokenImages.reduce((acc, b) => acc + b.items.length, 0)} instances`);

  const outDir = path.join(process.cwd(), 'scripts');
  fs.writeFileSync(path.join(outDir, 'audit_summary.json'), JSON.stringify(findings, null, 2));
  console.log(`\nDetailed report written to: ${path.join(outDir, 'audit_summary.json')}`);
}

runAudit().catch(err => {
  console.error('Audit run error:', err);
  process.exit(1);
});
