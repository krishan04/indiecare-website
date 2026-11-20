import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://localhost:8088';
const OUT_DIR = path.join(process.cwd(), 'screenshots', 'cropping_and_whitespace_verifications');

async function capture() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // Desktop Homepage Insights
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto(`${BASE_URL}/`, { waitUntil: 'networkidle0' });
  await page.evaluate(async () => {
    const el = document.querySelector('.insights');
    if (el) {
      el.scrollIntoView();
      // Force all lazy images inside to load
      const imgs = el.querySelectorAll('img');
      imgs.forEach(img => {
        img.removeAttribute('loading');
      });
    }
    const hdr = document.querySelector('.header');
    if (hdr) hdr.style.visibility = 'hidden';
  });
  await new Promise(r => setTimeout(r, 1500));
  const insightsSection = await page.$('.insights');
  if (insightsSection) {
    await insightsSection.screenshot({ path: path.join(OUT_DIR, '01-desktop-insights-section.png') });
  }

  // Mobile Homepage Insights
  await page.setViewport({ width: 390, height: 844 });
  await page.goto(`${BASE_URL}/`, { waitUntil: 'networkidle0' });
  await page.evaluate(async () => {
    const el = document.querySelector('.insights');
    if (el) {
      el.scrollIntoView();
      const imgs = el.querySelectorAll('img');
      imgs.forEach(img => {
        img.removeAttribute('loading');
      });
    }
    const hdr = document.querySelector('.header');
    if (hdr) hdr.style.visibility = 'hidden';
  });
  await new Promise(r => setTimeout(r, 1500));
  const mobileInsights = await page.$('.insights');
  if (mobileInsights) {
    await mobileInsights.screenshot({ path: path.join(OUT_DIR, '04-mobile-insights-section.png') });
  }

  await browser.close();
  console.log('Finished capturing scrolled insights.');
}

capture().catch(console.error);
