#!/usr/bin/env node
const { spawn } = require("node:child_process");
const { once } = require("node:events");
const fs = require("node:fs");
const net = require("node:net");
const path = require("node:path");
const { chromium } = require("playwright");

const rootDir = path.resolve(__dirname, "..");
const landingDir = path.join(rootDir, "CornerAssistantApp", "landing-page");
let port = Number(process.env.PEEK_LANDING_PORT || 0);
let baseURL = "";
const forbiddenCopy = ["Bing", "selected text", "Selected text", "选中文字", "macOS 14", "Sonoma"];
const siteURL = "https://cornerpeek.zhangshifeng.dev/";
const homepages = [
  { path: "", canonical: "ja/", lang: "ja", currency: "JPY" },
  { path: "ja/", canonical: "ja/", lang: "ja", currency: "JPY" },
  { path: "en/", canonical: "en/", lang: "en", currency: "USD" },
  { path: "zh-hans/", canonical: "zh-hans/", lang: "zh-Hans", currency: "CNY" },
];
const expectedAlternates = {
  ja: `${siteURL}ja/`,
  en: `${siteURL}en/`,
  "zh-Hans": `${siteURL}zh-hans/`,
  "x-default": `${siteURL}ja/`,
};

const viewports = [
  { name: "desktop", width: 1440, height: 1000 },
  { name: "tablet", width: 1024, height: 900 },
  { name: "mobile", width: 390, height: 900 },
];

function fail(message) {
  throw new Error(message);
}

async function findAvailablePort() {
  const server = net.createServer();
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const address = server.address();
  const availablePort = typeof address === "object" && address ? address.port : 0;
  server.close();
  await once(server, "close");
  if (!availablePort) fail("could not allocate a local landing validation port");
  return availablePort;
}

function startServer() {
  const child = spawn("python3", ["-m", "http.server", String(port), "--bind", "127.0.0.1"], {
    cwd: landingDir,
    stdio: ["ignore", "pipe", "pipe"],
  });

  let stderr = "";
  child.stderr.on("data", (chunk) => {
    stderr += chunk.toString();
  });

  child.on("exit", (code) => {
    if (code !== 0 && code !== null) {
      console.error(`landing server exited with ${code}: ${stderr.trim()}`);
    }
  });

  return child;
}

async function waitForServer() {
  const deadline = Date.now() + 10000;
  while (Date.now() < deadline) {
    try {
      const response = await fetch(baseURL, { method: "HEAD" });
      if (response.ok) return;
    } catch {}
    await new Promise((resolve) => setTimeout(resolve, 200));
  }
  fail(`local landing server did not become ready at ${baseURL}`);
}

async function expectOK(page, url) {
  const response = await page.goto(url, { waitUntil: "domcontentloaded" });
  if (!response || response.status() !== 200) {
    fail(`${url} returned ${response ? response.status() : "no response"}`);
  }
}

async function validatePage(page, pageName, url) {
  const consoleErrors = [];
  page.on("console", (message) => {
    if (message.type() === "error") consoleErrors.push(message.text());
  });
  page.on("pageerror", (error) => {
    consoleErrors.push(error.message);
  });

  await expectOK(page, url);
  await page.evaluate(() => Promise.all([...document.images].map((image) => {
    image.loading = "eager";
    return image.decode().catch(() => {});
  })));

  const result = await page.evaluate((forbidden) => {
    const doc = document.documentElement;
    const bodyText = document.body.innerText || "";
    const imageStates = [...document.images].map((image) => ({
      src: image.getAttribute("src") || image.currentSrc,
      ok: image.complete && image.naturalWidth > 0,
      width: image.naturalWidth,
      height: image.naturalHeight,
    }));
    return {
      title: document.title,
      htmlLang: doc.lang,
      horizontalOverflow: doc.scrollWidth > doc.clientWidth + 1,
      missingImages: imageStates.filter((image) => !image.ok),
      forbiddenHits: forbidden.filter((term) => bodyText.includes(term)),
      h1: document.querySelector("h1")?.textContent?.trim() || "",
    };
  }, forbiddenCopy);

  if (!result.title) fail(`${pageName} has no title`);
  if (!result.htmlLang) fail(`${pageName} has no html lang`);
  if (result.horizontalOverflow) fail(`${pageName} has horizontal overflow`);
  if (result.missingImages.length > 0) {
    fail(`${pageName} has missing images: ${JSON.stringify(result.missingImages)}`);
  }
  if (result.forbiddenHits.length > 0) {
    fail(`${pageName} contains forbidden copy: ${result.forbiddenHits.join(", ")}`);
  }
  if (consoleErrors.length > 0) {
    fail(`${pageName} console errors: ${consoleErrors.join(" | ")}`);
  }

  return result;
}

// Homepages are checked with JavaScript disabled: all their content must be in the HTML.
async function validateHomepage(browser, homepage) {
  const label = `homepage /${homepage.path}`;
  const context = await browser.newContext({ javaScriptEnabled: false, viewport: viewports[0] });
  const page = await context.newPage();
  await expectOK(page, `${baseURL}${homepage.path}`);

  const attributes = (selector, name) => page.locator(selector).evaluateAll(
    (elements, attribute) => elements.map((element) => element.getAttribute(attribute)), name,
  );

  if ((await attributes("html", "lang"))[0] !== homepage.lang) fail(`${label} has the wrong html lang`);
  if ((await attributes("link[rel=canonical]", "href"))[0] !== `${siteURL}${homepage.canonical}`) {
    fail(`${label} has the wrong canonical URL`);
  }

  const alternates = await page.locator("link[rel=alternate][hreflang]").evaluateAll(
    (links) => Object.fromEntries(links.map((link) => [link.getAttribute("hreflang"), link.getAttribute("href")])),
  );
  if (Object.keys(alternates).length !== Object.keys(expectedAlternates).length
    || Object.entries(expectedAlternates).some(([lang, href]) => alternates[lang] !== href)) {
    fail(`${label} hreflang links do not match: ${JSON.stringify(alternates)}`);
  }

  const storeLinks = await attributes("a.store-button", "href");
  if (storeLinks.length < 2) fail(`${label} needs a download button at the top and the bottom`);
  for (const href of storeLinks) {
    const url = new URL(href);
    if (url.host !== "apps.apple.com" || !/\/app\/id\d+$/.test(url.pathname)
      || url.searchParams.get("pt") !== "128653551" || url.searchParams.get("ct") !== "website"
      || url.searchParams.get("mt") !== "8") {
      fail(`${label} has an invalid App Store link: ${href}`);
    }
  }

  const data = JSON.parse(await page.locator('script[type="application/ld+json"]').textContent());
  if (data["@type"] !== "SoftwareApplication" || !data.operatingSystem.startsWith("macOS")) {
    fail(`${label} structured data is not a macOS SoftwareApplication`);
  }
  if (data.aggregateRating || data.review) fail(`${label} structured data must not contain ratings`);
  if (data.offers.priceCurrency !== homepage.currency || data.installUrl !== storeLinks[0]) {
    fail(`${label} structured data does not match the page`);
  }
  if (await page.locator("meta[name=apple-itunes-app]").count()) fail(`${label} has the iPhone Smart App Banner`);
  if (await page.locator('script:not([type="application/ld+json"])').count()) fail(`${label} loads a script`);

  const links = await page.locator("a[href]").evaluateAll((elements) => elements.map((element) => element.href));
  for (const link of new Set(links)) {
    if (!link.startsWith(baseURL)) continue;
    const response = await fetch(link);
    if (!response.ok) fail(`${label} has a broken link: ${link}`);
    const { hash } = new URL(link);
    if (hash && !(await response.text()).includes(`id="${decodeURIComponent(hash.slice(1))}"`)) {
      fail(`${label} links to a missing section: ${link}`);
    }
  }
  await context.close();
}

async function validateLanguageSwitching(page) {
  const expectations = [
    { lang: "zh", htmlLang: "zh-CN", h1: "技术支持", home: "zh-hans/" },
    { lang: "en", htmlLang: "en", h1: "Support", home: "en/" },
    { lang: "ja", htmlLang: "ja", h1: "サポート", home: "ja/" },
  ];

  const check = async ({ lang, htmlLang, h1, home }, how) => {
    const state = await page.evaluate(() => ({
      htmlLang: document.documentElement.lang,
      h1: document.querySelector("h1")?.textContent?.trim() || "",
      activeLanguage: document.querySelector(".language-switcher button[aria-pressed='true']")?.getAttribute("data-lang"),
      home: document.querySelector(".brand")?.getAttribute("href"),
    }));
    if (state.htmlLang !== htmlLang || state.h1 !== h1 || state.activeLanguage !== lang || state.home !== home) {
      fail(`support page language ${lang} by ${how} is wrong: ${JSON.stringify(state)}`);
    }
  };

  await expectOK(page, `${baseURL}support.html`);
  for (const expectation of expectations) {
    await page.click(`button[data-lang="${expectation.lang}"]`);
    await check(expectation, "button");
  }
  for (const expectation of expectations) {
    await expectOK(page, `${baseURL}support.html?lang=${expectation.lang}`);
    await check(expectation, "URL");
  }
  await page.click('button[data-lang="en"]');
  await page.reload({ waitUntil: "domcontentloaded" });
  await check(expectations[1], "button after a ?lang= link, then reload");
}

async function validateStaticAssets(page) {
  for (const relativePath of ["robots.txt", "sitemap.xml", "site.webmanifest", "assets/icon.png", "assets/social-preview.png", "404.html"]) {
    const response = await page.goto(`${baseURL}${relativePath}`, { waitUntil: "domcontentloaded" });
    if (!response || response.status() !== 200) {
      fail(`${relativePath} returned ${response ? response.status() : "no response"}`);
    }
  }

  const manifest = JSON.parse(fs.readFileSync(path.join(landingDir, "site.webmanifest"), "utf8"));
  if (manifest.name !== "Corner Peek") fail("site.webmanifest name is not Corner Peek");
}

async function main() {
  if (!port) port = await findAvailablePort();
  baseURL = `http://127.0.0.1:${port}/`;

  const server = startServer();
  try {
    await waitForServer();

    const browser = await chromium.launch({
      headless: true,
      executablePath: process.env.PEEK_CHROME_PATH || undefined,
    });
    try {
      const pageResults = [];
      await Promise.all(homepages.map((homepage) => validateHomepage(browser, homepage)));
      pageResults.push(...await Promise.all(homepages.flatMap((homepage) => viewports.map(async (viewport) => {
        const page = await browser.newPage({ viewport });
        const home = await validatePage(page, `homepage /${homepage.path} ${viewport.name}`, `${baseURL}${homepage.path}`);
        await page.close();
        return { viewport: viewport.name, home };
      }))));

      const detailPage = await browser.newPage({ viewport: viewports[0] });
      pageResults.push({
        viewport: "desktop",
        privacy: await validatePage(detailPage, "privacy desktop", `${baseURL}privacy.html`),
      });
      await detailPage.close();

      const supportPage = await browser.newPage({ viewport: viewports[0] });
      pageResults.push({
        viewport: "desktop",
        support: await validatePage(supportPage, "support desktop", `${baseURL}support.html`),
      });
      await supportPage.close();

      const languagePage = await browser.newPage({ viewport: viewports[0] });
      await validateLanguageSwitching(languagePage);
      await validateStaticAssets(languagePage);
      await languagePage.close();

      for (const result of pageResults) {
        console.log(`landing.local.${result.viewport}: ${JSON.stringify(result)}`);
      }
      console.log("Landing local validation passed");
    } finally {
      await browser.close();
    }
  } finally {
    server.kill();
    await Promise.race([
      once(server, "exit"),
      new Promise((resolve) => setTimeout(resolve, 1000)),
    ]);
  }
}

main().catch((error) => {
  console.error(`Landing local validation failed: ${error.message}`);
  process.exit(1);
});
