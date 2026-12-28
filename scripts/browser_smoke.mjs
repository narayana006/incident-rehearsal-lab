// Optional development check. Supply a fresh loopback server via REHEARSAL_URL.
// npm install --prefix /tmp/rehearsal-browser playwright @axe-core/playwright
// PLAYWRIGHT_MODULE=/tmp/rehearsal-browser/node_modules/playwright \
// AXE_MODULE=/tmp/rehearsal-browser/node_modules/@axe-core/playwright \
// REHEARSAL_URL=http://127.0.0.1:8765 node scripts/browser_smoke.mjs
import { createRequire } from "node:module";
import { mkdir, writeFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
import assert from "node:assert/strict";
const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || "playwright");
const { default: AxeBuilder } = require(
  process.env.AXE_MODULE || "@axe-core/playwright",
);
const url = process.env.REHEARSAL_URL;
assert(
  url && /^http:\/\/127\.0\.0\.1:\d+$/.test(url),
  "Provide a fresh local REHEARSAL_URL",
);
const out = resolve(process.env.REHEARSAL_SCREENSHOTS || "docs/screenshots");
await mkdir(out, { recursive: true });
const browser = await chromium.launch({
  headless: true,
  ...(process.env.CHROME_PATH
    ? { executablePath: process.env.CHROME_PATH }
    : {}),
});
try {
  const context = await browser.newContext({
    viewport: { width: 1440, height: 1000 },
  });
  const page = await context.newPage();
  const errors = [];
  page.on("pageerror", (error) => errors.push(error.message));
  if (process.env.REHEARSAL_BEFORE_URL) {
    await page.goto(process.env.REHEARSAL_BEFORE_URL);
    await page
      .locator("#title")
      .filter({ hasText: "Lag is a symptom" })
      .waitFor();
    await page.screenshot({
      path: resolve(out, "before-v0.1.png"),
      fullPage: true,
    });
  }
  await page.goto(url);
  await page
    .locator("#title")
    .filter({ hasText: "Lag is a symptom" })
    .waitFor();
  await page
    .locator("#catalog-results .catalog-card")
    .first()
    .waitFor({ state: "attached" });
  assert.equal(await page.getByRole("checkbox").count(), 1);
  await page.keyboard.press("Tab");
  assert.equal(
    await page.locator(":focus").textContent(),
    "Skip to incident workspace",
  );
  await page.locator(":focus").evaluate((element) => element.blur());
  const initialAxe = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21aa"])
    .analyze();
  assert.deepEqual(
    initialAxe.violations.map((v) => ({ id: v.id, impact: v.impact })),
    [],
  );
  await page.screenshot({
    path: resolve(out, "after-v0.2.png"),
    fullPage: true,
  });
  await page.getByRole("button", { name: "+5 minutes", exact: true }).click();
  await page
    .getByRole("checkbox", { name: "Cite db-latency", exact: true })
    .check();
  await page
    .getByRole("checkbox", { name: "Cite rollback-ready", exact: true })
    .check();
  await page.locator("#action").selectOption("rollback-api");
  await page.locator("#approval").selectOption("service_owner");
  await page
    .locator("#rationale")
    .fill(
      "The deployment and write latency correlate; restore the schema-compatible prior version and verify independent customer signals.",
    );
  await page
    .getByRole("button", { name: "Record proposal", exact: true })
    .click();
  await page.locator("#decision-count").filter({ hasText: "1" }).waitFor();
  await page.getByRole("button", { name: "+5 minutes", exact: true }).click();
  await page
    .getByRole("checkbox", { name: "Cite rollback-verified", exact: true })
    .check();
  await page.locator("#action").selectOption("declare-recovery");
  await page
    .locator("#rationale")
    .fill(
      "Fresh customer checks and event age match the baseline; the recovery evidence is now available.",
    );
  await page
    .getByRole("button", { name: "Record proposal", exact: true })
    .click();
  await page.locator("#decision-count").filter({ hasText: "2" }).waitFor();
  await page
    .getByRole("button", { name: "Finish & debrief", exact: true })
    .click();
  await page.locator("#points").filter({ hasText: "100 / 100" }).waitFor();
  assert(await page.locator("#advance1").isDisabled());
  for (const format of ["json", "csv", "html", "md"]) {
    const response = await page.request.get(`${url}/api/export.${format}`);
    assert.equal(response.status(), 200);
    assert((await response.text()).includes("rollback-verified"));
  }
  const finishedAxe = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21aa"])
    .analyze();
  assert.deepEqual(
    finishedAxe.violations.map((v) => ({ id: v.id, impact: v.impact })),
    [],
  );
  await page.screenshot({
    path: resolve(out, "debrief-v0.2.png"),
    fullPage: true,
  });
  await page.setViewportSize({ width: 390, height: 844 });
  assert(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  );
  await page.screenshot({
    path: resolve(out, "mobile-v0.2.png"),
    fullPage: true,
  });
  await context.setOffline(true);
  const sample = await context.newPage();
  await sample.goto(pathToFileURL(resolve("site/index.html")).href);
  await sample.locator("#title").filter({ hasText: "The dashboard is green, but is it fresh?" }).waitFor();
  for (let step = 0; step < 100 && !(await sample.locator("#next").isDisabled()); step++) {
    await sample.locator("#next").click();
  }
  assert(await sample.locator("#next").isDisabled());
  assert((await sample.locator("#points").textContent()).includes("100 / 100"));
  await sample.screenshot({ path: resolve(out, "static-demo.png"), fullPage: true });
  assert.deepEqual(errors, []);
  const result = {
    checked:
      "keyboard skip link, initial/final axe WCAG A/AA scan, rollback/recovery/finish, four exports, mobile overflow, offline static walkthrough, browser errors",
    axe_initial_violations: initialAxe.violations.length,
    axe_finished_violations: finishedAxe.violations.length,
    limitation:
      "Automated scans and a scripted keyboard path are not a full manual accessibility audit.",
  };
  await writeFile(
    resolve(out, "browser-validation.json"),
    JSON.stringify(result, null, 2) + "\n",
  );
  console.log(JSON.stringify(result));
} finally {
  await browser.close();
}
