/* One-off live animation check for the Rhine loop canvases. */
import { spawn, spawnSync } from "node:child_process";
import fs from "node:fs/promises";
import path from "node:path";

const CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe";
const ROOT = "C:/Users/22648/Documents/deepseek-harness/default-workspace/nota-product-brief";
const PORT = 9650 + Math.floor(Math.random() * 150);
const PROFILE = path.join(process.env.TEMP, `rhine-live-${Date.now()}`);
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
await fs.mkdir(PROFILE, { recursive: true });

const chrome = spawn(CHROME, [
  "--headless=new", "--disable-gpu", "--hide-scrollbars",
  "--force-device-scale-factor=1", "--window-size=1440,810",
  `--remote-debugging-port=${PORT}`, `--user-data-dir=${PROFILE}`,
  "--no-first-run", "--no-default-browser-check", "--disable-extensions",
  "about:blank",
], { stdio: "ignore" });

let ws;
let nextId = 1;
const pending = new Map();
const send = (method, params = {}) => new Promise((resolve, reject) => {
  const id = nextId++;
  pending.set(id, { resolve, reject });
  ws.send(JSON.stringify({ id, method, params }));
});
const evaluate = async (expression) => {
  const result = await send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
  if (result.exceptionDetails) throw new Error(result.exceptionDetails.text || "evaluation failed");
  return result.result?.value;
};
async function target() {
  for (let i = 0; i < 150; i += 1) {
    try {
      const list = await fetch(`http://127.0.0.1:${PORT}/json/list`).then((r) => r.json());
      const page = list.find((item) => item.type === "page");
      if (page) return page;
    } catch {}
    await sleep(100);
  }
  throw new Error("Chrome did not start");
}
try {
  const page = await target();
  ws = new WebSocket(page.webSocketDebuggerUrl);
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
  await send("Emulation.setDeviceMetricsOverride", { width: 1440, height: 810, deviceScaleFactor: 1, mobile: false });
  await send("Page.navigate", { url: `file:///${ROOT}/index.html?motion=on` });
  await sleep(1800);
  const signature = `(() => {
    const canvas = document.querySelector('canvas.rhine-loop');
    if (!canvas) return null;
    const data = canvas.getContext('2d').getImageData(540, 270, 440, 400).data;
    let hash = 0, lit = 0;
    for (let i = 0; i < data.length; i += 29) {
      hash = (hash * 33 + data[i]) >>> 0;
      if (data[i] > 18) lit += 1;
    }
    return { hover: canvas.offsetParent !== null, hash, lit, width: canvas.width };
  })()`;
  const first = await evaluate(signature);
  await sleep(900);
  const second = await evaluate(signature);
  console.log("first", first);
  console.log("second", second);
  console.log("animated", Boolean(first && second && (first.hash !== second.hash || first.lit !== second.lit)));
} catch (error) {
  console.error(error);
  process.exitCode = 1;
} finally {
  try { if (ws && ws.readyState === WebSocket.OPEN) ws.close(); } catch {}
  if (chrome.pid) spawnSync("taskkill", ["/PID", String(chrome.pid), "/T", "/F"], { stdio: "ignore" });
}
