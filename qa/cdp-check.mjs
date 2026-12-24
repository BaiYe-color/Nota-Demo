/**
 * QA-only Chrome DevTools check for the Nota product brief.
 * Run with: node qa/cdp-check.mjs
 */
import { spawn, spawnSync } from "node:child_process";
import fs from "node:fs/promises";
import path from "node:path";

const CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe";
const ROOT = "C:/Users/22648/Documents/deepseek-harness/default-workspace/nota-product-brief";
const DECK = `file:///${ROOT}/index.html?motion=off`;
const QA = path.join(ROOT, "qa");
const PORT = 9410 + Math.floor(Math.random() * 180);
const PROFILE = path.join(process.env.TEMP, `nota-deck-qa-${Date.now()}`);
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

await fs.mkdir(QA, { recursive: true });
await fs.mkdir(PROFILE, { recursive: true });

const chrome = spawn(CHROME, [
  "--headless=new",
  "--disable-gpu",
  "--hide-scrollbars",
  "--force-device-scale-factor=1",
  "--window-size=1440,810",
  `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${PROFILE}`,
  "--no-first-run",
  "--no-default-browser-check",
  "--disable-extensions",
  "--disable-background-networking",
  "about:blank",
], { stdio: "ignore" });

let ws;
let nextId = 1;
const pending = new Map();
const waits = new Map();
const report = { checks: [], errors: [], console: [], slides: [] };

function check(name, ok, detail = "") {
  report.checks.push({ name, ok: Boolean(ok), detail });
  console.log(`${ok ? "PASS" : "FAIL"}  ${name}${detail ? ` 鈥?${detail}` : ""}`);
}

function skip(name, detail = "") {
  report.checks.push({ name, ok: null, skipped: true, detail });
  console.log(`SKIP  ${name}${detail ? ` 鈥?${detail}` : ""}`);
}

function waitEvent(method, timeout = 8000) {
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error(`timeout waiting for ${method}`)), timeout);
    const list = waits.get(method) || [];
    list.push((payload) => {
      clearTimeout(timer);
      resolve(payload);
    });
    waits.set(method, list);
  });
}

function send(method, params = {}) {
  const id = nextId++;
  return new Promise((resolve, reject) => {
    pending.set(id, { resolve, reject });
    ws.send(JSON.stringify({ id, method, params }));
  });
}

async function evaluate(expression) {
  const result = await send("Runtime.evaluate", {
    expression,
    awaitPromise: true,
    returnByValue: true,
    userGesture: true,
  });
  if (result.exceptionDetails) {
    throw new Error(result.exceptionDetails.text || "evaluation failed");
  }
  return result.result?.value;
}

async function key(key, code, virtualKeyCode, text = "") {
  await send("Input.dispatchKeyEvent", {
    type: "keyDown",
    key,
    code,
    windowsVirtualKeyCode: virtualKeyCode,
    nativeVirtualKeyCode: virtualKeyCode,
    text,
    unmodifiedText: text,
  });
  await send("Input.dispatchKeyEvent", {
    type: "keyUp",
    key,
    code,
    windowsVirtualKeyCode: virtualKeyCode,
    nativeVirtualKeyCode: virtualKeyCode,
  });
  await sleep(380);
}

async function gotoSlide(n) {
  await evaluate(`location.hash = '#slide-${n}'; true`);
  await sleep(560);
}

async function screenshot(name) {
  const shot = await send("Page.captureScreenshot", { format: "png", fromSurface: true, captureBeyondViewport: false });
  await fs.writeFile(path.join(QA, name), Buffer.from(shot.data, "base64"));
}

async function waitForChrome() {
  for (let i = 0; i < 120; i += 1) {
    try {
      const targets = await fetch(`http://127.0.0.1:${PORT}/json/list`).then((response) => response.json());
      const page = targets.find((target) => target.type === "page");
      if (page) return page;
    } catch {
      // Chrome is still starting.
    }
    await sleep(100);
  }
  throw new Error("Chrome DevTools endpoint did not start");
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
    if (message.id) {
      const waiter = pending.get(message.id);
      if (!waiter) return;
      pending.delete(message.id);
      if (message.error) waiter.reject(new Error(message.error.message));
      else waiter.resolve(message.result);
      return;
    }
    if (message.method === "Runtime.exceptionThrown") {
      report.errors.push(message.params.exceptionDetails?.text || "runtime exception");
    }
    if (message.method === "Log.entryAdded" && message.params.entry.level === "error") {
      report.console.push(message.params.entry.text);
    }
    if (message.method) {
      const list = waits.get(message.method);
      if (list && list.length) list.shift()(message.params);
    }
  });

  await send("Page.enable");
  await send("Runtime.enable");
  await send("Log.enable");
  await send("Emulation.setDeviceMetricsOverride", {
    width: 1440,
    height: 810,
    deviceScaleFactor: 1,
    mobile: false,
  });

  const loaded = waitEvent("Page.loadEventFired");
  await send("Page.navigate", { url: DECK });
  await loaded;
  await evaluate("document.fonts.ready.then(() => true)");
  await sleep(450);

  const initial = await evaluate(`(() => ({
    count: document.querySelectorAll('#stage > .slide').length,
    active: [...document.querySelectorAll('#stage > .slide')].findIndex((s) => !s.hidden),
    title: document.title,
    progress: document.getElementById('progress-fill').style.width,
    fonts: {
      serif: document.fonts.check('600 60px "Noto Serif SC"'),
      sans: document.fonts.check('400 20px "Noto Sans SC"'),
      montserrat: document.fonts.check('600 20px Montserrat')
    },
    missingImages: [...document.images].filter((img) => !img.complete || !img.naturalWidth).map((img) => img.src),
    internalHash: location.hash
  }))()`);
  report.initial = initial;
  check("11 slides detected", initial.count === 11, String(initial.count));
  check("cover is the initial slide", initial.active === 0, String(initial.active));
  check("all local images loaded", initial.missingImages.length === 0, initial.missingImages.join(", "));
  check("Noto Serif SC available", initial.fonts.serif);
  check("Noto Sans SC available", initial.fonts.sans);
  check("Montserrat available", initial.fonts.montserrat);

  await key("ArrowRight", "ArrowRight", 39);
  const afterRight = await evaluate(`(() => ({
    active: [...document.querySelectorAll('#stage > .slide')].findIndex((s) => !s.hidden),
    hash: location.hash
  }))()`);
  check("ArrowRight advances one slide", afterRight.active === 1, JSON.stringify(afterRight));
  await key("ArrowLeft", "ArrowLeft", 37);
  const afterLeft = await evaluate(`(() => ({ active: [...document.querySelectorAll('#stage > .slide')].findIndex((s) => !s.hidden) }))()`);
  check("ArrowLeft returns one slide", afterLeft.active === 0, String(afterLeft.active));

  await gotoSlide(8);
  const liveSlide = await evaluate(`(() => ({
    active: [...document.querySelectorAll('#stage > .slide')].findIndex((s) => !s.hidden),
    title: document.querySelectorAll('#stage > .slide')[7].dataset.title
  }))()`);
  check("hash navigation reaches slide 8", liveSlide.active === 7, String(liveSlide.active));

  await key("o", "KeyO", 79, "o");
  const overview = await evaluate(`(() => ({
    open: document.getElementById('overview-dialog').open,
    count: document.querySelectorAll('.overview-item').length,
    current: [...document.querySelectorAll('.overview-item')].findIndex((n) => n.getAttribute('aria-current') === 'true'),
    firstTransform: document.querySelector('.overview-item__canvas').style.transform
  }))()`);
  check("O opens the overview dialog", overview.open, JSON.stringify(overview));
  check("overview lists all slides", overview.count === 11, String(overview.count));
  check("overview highlights the active slide", overview.current === 7, String(overview.current));
  check("overview thumbnails are scaled", /scale\(/.test(overview.firstTransform), overview.firstTransform || "none");
  await screenshot("qa-overview.png");
  await key("o", "KeyO", 79, "o");
  check("O closes the overview dialog", !(await evaluate("document.getElementById('overview-dialog').open")));

  await key("n", "KeyN", 78, "n");
  const notes = await evaluate(`(() => ({
    open: !document.getElementById('notes-drawer').hidden,
    title: document.getElementById('notes-title').textContent,
    page: document.getElementById('notes-page').textContent,
    bodyLength: document.getElementById('notes-body').textContent.trim().length
  }))()`);
  check("N opens presenter notes", notes.open && notes.bodyLength > 20, JSON.stringify(notes));
  await screenshot("qa-notes.png");
  await key("ArrowRight", "ArrowRight", 39);
  const notesAfterNav = await evaluate(`(() => ({
    active: [...document.querySelectorAll('#stage > .slide')].findIndex((s) => !s.hidden),
    title: document.getElementById('notes-title').textContent,
    page: document.getElementById('notes-page').textContent
  }))()`);
  check("notes stay in sync while navigating", notesAfterNav.active === 8 && notesAfterNav.page === "09 / 11", JSON.stringify(notesAfterNav));
  await key("n", "KeyN", 78, "n");
  check("N closes presenter notes", await evaluate("document.getElementById('notes-drawer').hidden"));

  await key("b", "KeyB", 66, "b");
  check("B opens blackout", await evaluate("!document.getElementById('blackout').hidden"));
  await key("b", "KeyB", 66, "b");
  check("B closes blackout", await evaluate("document.getElementById('blackout').hidden"));

  await key("End", "End", 35);
  const endState = await evaluate(`(() => ({ active: [...document.querySelectorAll('#stage > .slide')].findIndex((s) => !s.hidden), count: document.querySelectorAll('#stage > .slide').length, hash: location.hash }))()`);
  check("End reaches the last slide", endState.active === endState.count - 1, JSON.stringify(endState));
  await key("Home", "Home", 36);
  check("Home returns to the first slide", await evaluate("[...document.querySelectorAll('#stage > .slide')].findIndex((s) => !s.hidden) === 0"));

  const overflowScript = `(() => {
    const slide = [...document.querySelectorAll('#stage > .slide')].find((s) => !s.hidden);
    const slideRect = slide.getBoundingClientRect();
    const textTags = new Set(['H1','H2','H3','H4','H5','H6','P','LI','SPAN','CODE','B','STRONG','SMALL','BUTTON','A','LABEL']);
    const outer = [];
    for (const el of slide.querySelectorAll('*')) {
      if (el.closest('.slide-notes') || el.closest('[hidden]')) continue;
      if (!textTags.has(el.tagName)) continue;
      const style = getComputedStyle(el);
      if (style.display === 'none' || style.visibility === 'hidden') continue;
      const rect = el.getBoundingClientRect();
      if (rect.width === 0 || rect.height === 0) continue;
      const overflow = {
        left: slideRect.left - rect.left,
        top: slideRect.top - rect.top,
        right: rect.right - slideRect.right,
        bottom: rect.bottom - slideRect.bottom
      };
      if (Math.max(overflow.left, overflow.top, overflow.right, overflow.bottom) > 2) {
        outer.push({
          tag: el.tagName,
          cls: typeof el.className === 'string' ? el.className : '',
          text: (el.textContent || '').trim().slice(0, 50),
          overflow
        });
      }
    }
    const containers = [...slide.querySelectorAll('.control-panel, .source-panel, .receipt, .rag-node, .graph-panel, .route-map, .asset, .compare-card, .assistant-item, .judge-label, .draft-panel, .version-panel, .io-panel, .note-sheet, .source-view, .arch-node, .arch-state, .arch-provider, .agent-node, .agent-cluster, .ctx-panel, .ctx-assembler, .ctx-scope, .ctx-rule, .agents-state, .metric, .lifecycle-actions, .next-steps')];
    const clipped = [];
    for (const box of containers) {
      if (box.closest('[hidden]')) continue;
      const boxRect = box.getBoundingClientRect();
      for (const el of box.querySelectorAll('*')) {
        if (el.closest('[hidden]') || el.closest('.slide-notes')) continue;
        if (!textTags.has(el.tagName)) continue;
        const style = getComputedStyle(el);
        if (style.display === 'none' || style.visibility === 'hidden') continue;
        const rect = el.getBoundingClientRect();
        if (rect.width === 0 || rect.height === 0) continue;
        const overflow = {
          left: boxRect.left - rect.left,
          top: boxRect.top - rect.top,
          right: rect.right - boxRect.right,
          bottom: rect.bottom - boxRect.bottom
        };
        if (Math.max(overflow.left, overflow.top, overflow.right, overflow.bottom) > 3) {
          clipped.push({
            box: box.className,
            tag: el.tagName,
            cls: typeof el.className === 'string' ? el.className : '',
            text: (el.textContent || '').trim().slice(0, 50),
            overflow
          });
        }
      }
    }
    return {
      title: slide.dataset.title,
      outer: outer.slice(0, 8),
      clipped: clipped.slice(0, 12)
    };
  })()`;

  console.log("\nOverflow inspection:");
  for (let n = 1; n <= 11; n += 1) {
    await gotoSlide(n);
    const result = await evaluate(overflowScript);
    report.slides.push({ n, ...result });
    const status = result.outer.length === 0 && result.clipped.length === 0 ? "PASS" : "WARN";
    console.log(`${status}  ${String(n).padStart(2, "0")} ${result.title} 鈥?outer:${result.outer.length} clipped:${result.clipped.length}`);
    if (result.outer.length) console.log("      outer", JSON.stringify(result.outer));
    if (result.clipped.length) console.log("      clipped", JSON.stringify(result.clipped));
    if (n === 1) await screenshot("qa-slide-01-normal.png");
    await screenshot(`slide-${String(n).padStart(2, "0")}.png`);
    if (n === 10) await screenshot("qa-slide-10-normal.png");
    if (n === 11) await screenshot("qa-slide-11-normal.png");
  }

  await gotoSlide(1);
  await send("Emulation.setDeviceMetricsOverride", {
    width: 1280,
    height: 720,
    deviceScaleFactor: 1,
    mobile: false,
  });
  await sleep(250);
  const scaled = await evaluate(`(() => ({
    transform: document.getElementById('stage-frame').style.transform,
    inner: [innerWidth, innerHeight],
    stage: document.getElementById('stage-frame').getBoundingClientRect().toJSON()
  }))()`);
  report.scaled = scaled;
  check("stage scales down to a 1280脳720 viewport", /scale\(0\.888/.test(scaled.transform), JSON.stringify(scaled));
  await screenshot("qa-1280x720.png");
  await send("Emulation.clearDeviceMetricsOverride");

  await send("Emulation.setDeviceMetricsOverride", {
    width: 1024,
    height: 768,
    deviceScaleFactor: 1,
    mobile: false,
  });
  await sleep(250);
  const scaled2 = await evaluate(`(() => ({ transform: document.getElementById('stage-frame').style.transform, inner: [innerWidth, innerHeight] }))()`);
  report.scaled2 = scaled2;
  check("stage scales to fit a 1024脳768 viewport", /scale\(0\.711/.test(scaled2.transform), JSON.stringify(scaled2));
  await send("Emulation.clearDeviceMetricsOverride");

  await gotoSlide(1);
  const fullButton = await evaluate(`(() => {
    const rect = document.getElementById('btn-fullscreen').getBoundingClientRect();
    return { x: rect.left + rect.width / 2, y: rect.top + rect.height / 2 };
  })()`);
  await send("Input.dispatchMouseEvent", { type: "mouseMoved", x: fullButton.x, y: fullButton.y });
  await send("Input.dispatchMouseEvent", { type: "mousePressed", x: fullButton.x, y: fullButton.y, button: "left", clickCount: 1 });
  await send("Input.dispatchMouseEvent", { type: "mouseReleased", x: fullButton.x, y: fullButton.y, button: "left", clickCount: 1 });
  await sleep(500);
  const fullscreen = await evaluate(`(() => ({
    on: Boolean(document.fullscreenElement),
    label: document.getElementById('btn-fullscreen').getAttribute('aria-label'),
    inner: [innerWidth, innerHeight]
  }))()`);
  report.fullscreen = fullscreen;
  if (fullscreen.on) {
    check("fullscreen button enters fullscreen", true, JSON.stringify(fullscreen));
  } else {
    skip("fullscreen button enters fullscreen", "headless Chrome did not grant Fullscreen API" + ` ${JSON.stringify(fullscreen)}`);
  }
  if (fullscreen.on) {
    await key("f", "KeyF", 70, "f");
    await sleep(350);
    check("F exits fullscreen", !(await evaluate("Boolean(document.fullscreenElement)")));
  }

  check("no runtime exceptions", report.errors.length === 0, report.errors.join(" | "));
  check("no console errors", report.console.length === 0, report.console.join(" | "));

  await fs.writeFile(path.join(QA, "report.json"), JSON.stringify(report, null, 2), "utf8");
  console.log("\nReport:", path.join(QA, "report.json"));
} catch (error) {
  report.fatal = String(error && error.stack || error);
  console.error(report.fatal);
  await fs.writeFile(path.join(QA, "report.json"), JSON.stringify(report, null, 2), "utf8").catch(() => {});
  process.exitCode = 1;
} finally {
  try {
    if (ws && ws.readyState === WebSocket.OPEN) ws.close();
  } catch {
    // Ignore transport close errors.
  }
  if (chrome.pid) {
    spawnSync("taskkill", ["/PID", String(chrome.pid), "/T", "/F"], { stdio: "ignore" });
  }
}

