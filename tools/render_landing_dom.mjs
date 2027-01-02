#!/usr/bin/env node
// Render a landing URL in headless Chrome and print the DOM.
// A fresh profile is used. Optional language is stored as ia-lang before load.
import { spawn } from "node:child_process";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const url = process.argv[2];
const width = Number(process.argv[3] || 1280);
const height = Number(process.argv[4] || 1800);
const lang = process.argv[5] || "en";
if (!url) {
  console.error("usage: render_landing_dom.mjs URL [width] [height] [lang]");
  process.exit(2);
}

const chrome = process.env.CHROME || "google-chrome";
const profile = mkdtempSync(join(tmpdir(), "landing-chrome-"));
const port = 9200 + Math.floor(Math.random() * 500);
const child = spawn(chrome, [
  "--headless=new",
  "--disable-gpu",
  "--no-sandbox",
  `--user-data-dir=${profile}`,
  "--lang=en-US",
  `--window-size=${width},${height}`,
  `--remote-debugging-port=${port}`,
  "about:blank",
], { stdio: ["ignore", "ignore", "pipe"] });

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function waitForDebugger() {
  for (let i = 0; i < 40; i++) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/json/version`);
      if (res.ok) return await res.json();
    } catch {}
    await sleep(150);
  }
  throw new Error("Chrome debugger did not start");
}

function cdp(ws, method, params = {}, sessionId) {
  const id = cdp.next++;
  return new Promise((resolve, reject) => {
    const onMessage = (event) => {
      const msg = JSON.parse(event.data);
      if (msg.id !== id) return;
      ws.removeEventListener("message", onMessage);
      if (msg.error) reject(new Error(JSON.stringify(msg.error)));
      else resolve(msg.result || {});
    };
    ws.addEventListener("message", onMessage);
    const payload = { id, method, params };
    if (sessionId) payload.sessionId = sessionId;
    ws.send(JSON.stringify(payload));
  });
}
cdp.next = 1;

try {
  const version = await waitForDebugger();
  const ws = new WebSocket(version.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => {
    ws.addEventListener("open", resolve);
    ws.addEventListener("error", reject);
  });
  const target = await cdp(ws, "Target.createTarget", { url: "about:blank" });
  const attached = await cdp(ws, "Target.attachToTarget", { targetId: target.targetId, flatten: true });
  const sessionId = attached.sessionId;
  await cdp(ws, "Page.enable", {}, sessionId);
  await cdp(ws, "Runtime.enable", {}, sessionId);
  await cdp(ws, "Emulation.setDeviceMetricsOverride", {
    width, height, deviceScaleFactor: 1, mobile: width < 800,
  }, sessionId);
  const origin = new URL(url).origin;
  await cdp(ws, "Page.navigate", { url: origin + "/" }, sessionId);
  await sleep(800);
  await cdp(ws, "Runtime.evaluate", {
    expression: `localStorage.setItem('ia-lang-v6','1'); localStorage.setItem('ia-lang', ${JSON.stringify(lang)});`,
  }, sessionId);
  await cdp(ws, "Page.navigate", { url }, sessionId);
  await sleep(lang === "en" ? 2500 : 4500);
  const dumped = await cdp(ws, "Runtime.evaluate", {
    expression: "document.documentElement.outerHTML",
    returnByValue: true,
  }, sessionId);
  const html = dumped.result && dumped.result.value;
  if (!html || !String(html).toLowerCase().includes("<html")) {
    throw new Error("Chrome returned no HTML");
  }
  process.stdout.write(html);
  ws.close();
} catch (err) {
  console.error(String(err && err.stack || err));
  process.exitCode = 1;
} finally {
  child.kill("SIGKILL");
  try {
    rmSync(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 100 });
  } catch {}
}
