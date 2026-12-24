import { spawn, spawnSync } from "node:child_process";
import fs from "node:fs/promises";
import path from "node:path";
const CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe";
const ROOT = "C:/Users/22648/Documents/deepseek-harness/default-workspace/nota-product-brief";
const PORT = 9800 + Math.floor(Math.random() * 90);
const PROFILE = path.join(process.env.TEMP, `footer-rect-${Date.now()}`);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
await fs.mkdir(PROFILE, { recursive: true });
const chrome = spawn(CHROME, ["--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1440,810", `--remote-debugging-port=${PORT}`, `--user-data-dir=${PROFILE}`, "--no-first-run", "--no-default-browser-check", "--disable-extensions", "about:blank"], { stdio: "ignore" });
let ws, id = 1;
const pending = new Map();
const send = (method, params = {}) => new Promise((resolve, reject) => { const n = id++; pending.set(n, { resolve, reject }); ws.send(JSON.stringify({ id: n, method, params })); });
const evaluate = async (expression) => { const r = await send("Runtime.evaluate", { expression, returnByValue: true, awaitPromise: true }); return r.result?.value; };
try {
  let page;
  for (let i = 0; i < 150; i++) { try { const list = await fetch(`http://127.0.0.1:${PORT}/json/list`).then((r) => r.json()); page = list.find((x) => x.type === "page"); if (page) break; } catch {} await sleep(100); }
  ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => { ws.addEventListener("open", resolve, { once: true }); ws.addEventListener("error", reject, { once: true }); });
  ws.addEventListener("message", (event) => { const m = JSON.parse(event.data); if (!m.id) return; const p = pending.get(m.id); if (!p) return; pending.delete(m.id); if (m.error) p.reject(new Error(m.error.message)); else p.resolve(m.result); });
  await send("Page.enable"); await send("Runtime.enable"); await send("Emulation.setDeviceMetricsOverride", { width: 1440, height: 810, deviceScaleFactor: 1, mobile: false });
  await send("Page.navigate", { url: `file:///${ROOT}/index.html?motion=off#slide-11` }); await sleep(1300);
  console.log(JSON.stringify(await evaluate(`(() => { const f = document.querySelector('.slide--closing .cover-foot'); const kids = [...f.children].map((n) => { const r=n.getBoundingClientRect(); return { tag:n.tagName, cls:n.className, text:n.textContent, left:r.left, right:r.right, width:r.width, justify:getComputedStyle(n).justifySelf, marginLeft:getComputedStyle(n).marginLeft }; }); const fr=f.getBoundingClientRect(); return { display:getComputedStyle(f).display, cols:getComputedStyle(f).gridTemplateColumns, justify:getComputedStyle(f).justifyContent, footer:{left:fr.left,right:fr.right,width:fr.width}, kids }; })()`), null, 2));
} catch (e) { console.error(e); process.exitCode = 1; }
finally { try { if (ws && ws.readyState === WebSocket.OPEN) ws.close(); } catch {} if (chrome.pid) spawnSync("taskkill", ["/PID", String(chrome.pid), "/T", "/F"], { stdio: "ignore" }); }
