import puppeteer from 'puppeteer-core';
import fs from 'fs';
import path from 'path';

const CHROME_PATH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const BASE_URL = 'http://localhost:8088';
const OUT_DIR = path.join(process.cwd(), 'screenshots', 'cropping_and_whitespace_verifications');

if (!fs.existsSync(OUT_DIR)) {
  fs.mkdirSync(OUT_DIR, { recursive: true });
}

async function capture() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // 1. Desktop Homepage Insights
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto(`${BASE_URL}/`, { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    const hdr = document.querySelector('.header');
    if (hdr) hdr.style.position = 'static';
  });
  const insightsSection = await page.$('.insights');
  if (insightsSection) {
    await insightsSection.screenshot({ path: path.join(OUT_DIR, '01-desktop-insights-section.png') });
  }

  // 2. Desktop Projects Hero
  await page.goto(`${BASE_URL}/projects/`, { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    const hdr = document.querySelector('.header');
    if (hdr) hdr.style.position = 'static';
  });
  const projectsHero = await page.$('.page-hero');
  if (projectsHero) {
    await projectsHero.screenshot({ path: path.join(OUT_DIR, '02-desktop-projects-hero.png') });
  }

  // 3. Desktop Blog Article Featured Image
  await page.goto(`${BASE_URL}/animal-care-jobs-in-india-join-indiecare-ai-in-mumbai/`, { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    const hdr = document.querySelector('.header');
    if (hdr) hdr.style.position = 'static';
  });
  const articleImg = await page.$('.article-featured-img');
  if (articleImg) {
    await articleImg.screenshot({ path: path.join(OUT_DIR, '03-desktop-article-featured-img.png') });
  }

  // 4. Mobile Homepage Insights
  await page.setViewport({ width: 390, height: 844 });
  await page.goto(`${BASE_URL}/`, { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    const hdr = document.querySelector('.header');
    if (hdr) hdr.style.position = 'static';
  });
  const mobileInsights = await page.$('.insights');
  if (mobileInsights) {
    await mobileInsights.screenshot({ path: path.join(OUT_DIR, '04-mobile-insights-section.png') });
  }

  // 5. Mobile Projects Hero
  await page.goto(`${BASE_URL}/projects/`, { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    const hdr = document.querySelector('.header');
    if (hdr) hdr.style.position = 'static';
  });
  const mobileHero = await page.$('.page-hero');
  if (mobileHero) {
    await mobileHero.screenshot({ path: path.join(OUT_DIR, '05-mobile-projects-hero.png') });
  }

  await browser.close();
  console.log('Screenshots captured cleanly in:', OUT_DIR);
}

capture().catch(console.error);
