/**
 * QA helper: capture read-only comparison and history views of the user's
 * running Nota note. It opens the note in an isolated headless browser and
 * never edits or saves anything.
 */
import { spawn, spawnSync } from "node:child_process";
import fs from "node:fs/promises";
import path from "node:path";

const CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe";
const PORT = 9810 + Math.floor(Math.random() * 120);
const PROFILE = path.join(process.env.TEMP, `nota-ui-views-${Date.now()}`);
const NOTE_ID = "6325b13126a14cf1b2f80c114d3dc9e8";
const BASE = "http://127.0.0.1:7864/";
const QA = "C:/Users/22648/Documents/deepseek-harness/default-workspace/nota-product-brief/qa";
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

await fs.mkdir(QA, { recursive: true });
await fs.mkdir(PROFILE, { recursive: true });

const chrome = spawn(CHROME, [
  "--headless=new",
  "--disable-gpu",
  "--hide-scrollbars",
  "--force-device-scale-factor=1",
  "--window-size=1600,1000",
  `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${PROFILE}`,
  "--no-first-run",
  "--no-default-browser-check",
  "--disable-extensions",
  BASE,
], { stdio: "ignore" });

let ws;
let nextId = 1;
const pending = new Map();

function send(method, params = {}) {
  const id = nextId++;
  return new Promise((resolve, reject) => {
    pending.set(id, { resolve, reject });
    ws.send(JSON.stringify({ id, method, params }));
  });
}

async function evaluate(expression) {
  const result = await send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true, userGesture: true });
  if (result.exceptionDetails) throw new Error(result.exceptionDetails.text || "evaluation failed");
  return result.result?.value;
}

async function screenshot(name) {
  const shot = await send("Page.captureScreenshot", { format: "png", fromSurface: true, captureBeyondViewport: false });
  const target = path.join(QA, name);
  await fs.writeFile(target, Buffer.from(shot.data, "base64"));
  console.log("saved", target);
}

async function waitForChrome() {
  for (let i = 0; i < 120; i += 1) {
    try {
      const targets = await fetch(`http://127.0.0.1:${PORT}/json/list`).then((r) => r.json());
      const page = targets.find((target) => target.type === "page");
      if (page) return page;
    } catch {}
    await sleep(100);
  }
  throw new Error("Chrome DevTools endpoint did not start");
}

async function loadNote() {
  await evaluate(`localStorage.setItem('nota-note', ${JSON.stringify(NOTE_ID)}); localStorage.removeItem('nota-job'); true`);
  await send("Page.reload", { ignoreCache: true });
  await sleep(1800);
}

try {
  const target = await waitForChrome();
  ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => {
    ws.addEventListener("open", resolve, { once: true });
    ws.addEventListener("error", reject, { once: true });
  });
  ws.addEventListener("message", (event) => {
    const message = JSON.parse(event.data);
    if (!message.id) return;
    const waiter = pending.get(message.id);
    if (!waiter) return;
    pending.delete(message.id);
    if (message.error) waiter.reject(new Error(message.error.message));
    else waiter.resolve(message.result);
  });

  await send("Page.enable");
  await send("Runtime.enable");
  await sleep(1000);
  await loadNote();

  console.log("note", await evaluate(`(() => ({ title: document.title, compare: !document.getElementById('compare-toggle').hidden }))()`));
  await evaluate(`document.getElementById('compare-toggle').click(); true`);
  await sleep(1300);
  console.log("compare", await evaluate(`(() => ({
    visibleDialogs: [...document.querySelectorAll('dialog, [role=dialog], .compare, #compare, [id*=compare]')].filter(e => e.offsetParent !== null || getComputedStyle(e).position === 'fixed').map(e => ({id:e.id, cls:e.className, text:e.textContent.trim().slice(0,80)})).slice(0,20),
    bodyClass: document.body.className
  }))()`));
  await screenshot("nota-compare.png");

  await loadNote();
  await evaluate(`document.getElementById('open-history').click(); true`);
  await sleep(1000);
  console.log("history", await evaluate(`(() => ({
    visibleDialogs: [...document.querySelectorAll('dialog')].filter(d => d.open).map(d => ({id:d.id, text:d.textContent.trim().slice(0,200)})),
    historyVisible: !document.getElementById('versions')?.hidden
  }))()`));
  await screenshot("nota-history.png");
} catch (error) {
  console.error(error);
} finally {
  try { if (ws && ws.readyState === WebSocket.OPEN) ws.close(); } catch {}
  if (chrome.pid) spawnSync("taskkill", ["/PID", String(chrome.pid), "/T", "/F"], { stdio: "ignore" });
}
