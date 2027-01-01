// Renders tools/og.html to assets/og.png with Playwright from e2e/ (cd e2e && npm ci).
import { createRequire } from "node:module";
const require = createRequire(new URL("../../../e2e/package.json", import.meta.url));
const { chromium } = require("@playwright/test");
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
await page.goto(new URL("og.html", import.meta.url).href);
await page.screenshot({ path: new URL("../assets/og.png", import.meta.url).pathname });
await browser.close();
