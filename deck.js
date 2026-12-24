/* Nota product brief — local presentation runtime, no dependencies. */
(() => {
  "use strict";

  const STAGE_W = 1440;
  const STAGE_H = 810;
  const slides = Array.from(document.querySelectorAll(".slide"));
  const frame = document.getElementById("stage-frame");
  const progressFill = document.getElementById("progress-fill");
  const notesDrawer = document.getElementById("notes-drawer");
  const notesTitle = document.getElementById("notes-title");
  const notesBody = document.getElementById("notes-body");
  const notesPage = document.getElementById("notes-page");
  const overviewDialog = document.getElementById("overview-dialog");
  const overviewGrid = document.getElementById("overview-grid");
  const blackout = document.getElementById("blackout");
  const toast = document.getElementById("toast");
  const params = new URLSearchParams(window.location.search);
  const capture = params.has("capture");

  let current = 0;
  let notesOpen = false;
  let toastTimer = 0;
  let touchStart = null;

  if (capture) document.documentElement.classList.add("capture");

  const pad = (n) => String(n).padStart(2, "0");
  const clampIndex = (n) => Math.max(0, Math.min(slides.length - 1, n));
  const slideTitle = (slide) => slide.dataset.title || slide.querySelector("h1, h2")?.textContent?.trim() || "未命名页面";

  function showToast(message, duration = 2800) {
    if (!toast) return;
    window.clearTimeout(toastTimer);
    toast.textContent = message;
    toast.classList.add("is-visible");
    toastTimer = window.setTimeout(() => toast.classList.remove("is-visible"), duration);
  }

  function fit() {
    const scale = Math.min(window.innerWidth / STAGE_W, window.innerHeight / STAGE_H);
    frame.style.transform = `translate(-50%, -50%) scale(${scale})`;
    if (overviewDialog && overviewDialog.open) window.requestAnimationFrame(fitThumbs);
  }

  function updateProgress() {
    if (progressFill) progressFill.style.width = `${((current + 1) / slides.length) * 100}%`;
  }

  function updateNotes() {
    const notes = slides[current].querySelector(".slide-notes");
    notesTitle.textContent = slideTitle(slides[current]);
    notesBody.innerHTML = notes ? notes.innerHTML : "<p>这一页没有单独讲稿。</p>";
    notesPage.textContent = `${pad(current + 1)} / ${pad(slides.length)}`;
    notesDrawer.scrollTop = 0;
  }

  function setNotes(open) {
    notesOpen = open;
    notesDrawer.hidden = !open;
    const button = document.getElementById("btn-notes");
    if (button) button.setAttribute("aria-expanded", String(open));
    if (open) updateNotes();
  }

  function toggleNotes() {
    setNotes(!notesOpen);
  }

  function show(index, options = {}) {
    const next = clampIndex(index);
    current = next;
    slides.forEach((slide, i) => {
      const active = i === next;
      slide.hidden = !active;
      slide.inert = !active;
      slide.setAttribute("aria-hidden", String(!active));
    });
    updateProgress();
    if (notesOpen) updateNotes();
    updateOverviewCurrent();
    if (!capture && options.hash !== false) {
      try {
        const url = new URL(window.location.href);
        url.hash = `slide-${next + 1}`;
        window.history.replaceState(null, "", url.toString());
      } catch {
        window.location.hash = `slide-${next + 1}`;
      }
    }
    document.title = `${pad(next + 1)} / ${pad(slides.length)} · Nota Harness 产品与技术汇报`;
    if (!capture && options.focus !== false) {
      const active = slides[next];
      if (active && document.activeElement && active.contains(document.activeElement)) {
        document.activeElement.blur();
      }
    }
  }

  function go(delta) {
    const next = current + delta;
    if (next < 0) {
      showToast("已经是第一页");
      return;
    }
    if (next >= slides.length) {
      showToast("已经是最后一页");
      return;
    }
    show(next);
  }

  function toggleBlackout(force) {
    const open = typeof force === "boolean" ? force : blackout.hidden;
    blackout.hidden = !open;
    blackout.setAttribute("aria-hidden", String(!open));
    if (open) {
      showToast("按 B 或 Esc 返回", 3000);
    } else if (toast) {
      window.clearTimeout(toastTimer);
      toast.classList.remove("is-visible");
    }
  }

  function toggleFullscreen() {
    if (document.fullscreenElement) {
      document.exitFullscreen?.().catch(() => {});
      return;
    }
    if (!document.documentElement.requestFullscreen) {
      showToast("当前浏览器不支持全屏");
      return;
    }
    document.documentElement.requestFullscreen().catch(() => {
      showToast("浏览器未允许进入全屏，请按 F11");
    });
  }

  function buildOverview() {
    if (!overviewGrid) return;
    overviewGrid.innerHTML = "";
    slides.forEach((slide, i) => {
      const title = slideTitle(slide);
      const item = document.createElement("button");
      item.type = "button";
      item.className = "overview-item";
      item.dataset.index = String(i);
      item.setAttribute("aria-label", `第 ${i + 1} 页，共 ${slides.length} 页：${title}`);

      const thumb = document.createElement("span");
      thumb.className = "overview-item__thumb";

      const canvas = document.createElement("span");
      canvas.className = "overview-item__canvas";

      const clone = slide.cloneNode(true);
      clone.hidden = false;
      clone.removeAttribute("hidden");
      clone.removeAttribute("aria-hidden");
      clone.inert = true;
      clone.setAttribute("aria-hidden", "true");
      clone.querySelectorAll(".slide-notes").forEach((node) => node.remove());
      clone.querySelectorAll("[id]").forEach((node) => node.removeAttribute("id"));
      clone.querySelectorAll("button, a, input, select, textarea, summary").forEach((node) => {
        const replacement = document.createElement("span");
        for (const attr of Array.from(node.attributes)) {
          if (["id", "type", "href", "tabindex", "aria-controls", "aria-pressed", "aria-expanded"].includes(attr.name)) continue;
          replacement.setAttribute(attr.name, attr.value);
        }
        replacement.innerHTML = node.innerHTML;
        node.replaceWith(replacement);
      });
      const sourceCanvases = slide.querySelectorAll("canvas.rhine-loop");
      const clonedCanvases = clone.querySelectorAll("canvas.rhine-loop");
      clonedCanvases.forEach((target, index) => {
        const source = sourceCanvases[index];
        if (!source) return;
        const context = target.getContext("2d");
        if (!context) return;
        target.width = source.width;
        target.height = source.height;
        context.drawImage(source, 0, 0);
      });
      canvas.append(clone);

      const meta = document.createElement("span");
      meta.className = "overview-item__meta";
      meta.innerHTML = `<b>${pad(i + 1)}</b><span>${title}</span>`;

      thumb.append(canvas);
      item.append(thumb, meta);
      item.addEventListener("click", () => {
        if (overviewDialog.open) overviewDialog.close();
        show(i);
      });
      overviewGrid.append(item);
    });
    updateOverviewCurrent();
  }

  function fitThumbs() {
    if (!overviewGrid) return;
    overviewGrid.querySelectorAll(".overview-item").forEach((item) => {
      const thumb = item.querySelector(".overview-item__thumb");
      const canvas = item.querySelector(".overview-item__canvas");
      if (!thumb || !canvas) return;
      const width = thumb.clientWidth;
      if (width > 0) canvas.style.transform = `scale(${width / STAGE_W})`;
    });
  }

  function updateOverviewCurrent() {
    if (!overviewGrid) return;
    overviewGrid.querySelectorAll(".overview-item").forEach((item) => {
      item.setAttribute("aria-current", String(Number(item.dataset.index) === current));
    });
  }

  function openOverview() {
    if (!overviewDialog || overviewDialog.open) return;
    if (notesOpen) setNotes(false);
    overviewDialog.showModal();
    window.requestAnimationFrame(fitThumbs);
  }

  function bindEvidence() {
    const requested = params.get("source");
    document.querySelectorAll("[data-evidence]").forEach((demo) => {
      const buttons = Array.from(demo.querySelectorAll(".cite[data-ref]"));
      const views = Array.from(demo.querySelectorAll("[data-source-view]"));
      const select = (ref) => {
        const valid = buttons.some((button) => button.dataset.ref === ref);
        if (!valid) return;
        buttons.forEach((button) => button.setAttribute("aria-pressed", String(button.dataset.ref === ref)));
        views.forEach((view) => {
          view.hidden = view.dataset.sourceView !== ref;
        });
      };
      buttons.forEach((button) => {
        button.addEventListener("click", () => select(button.dataset.ref));
      });
      if (requested) select(requested);
    });
  }

  function isTextInput(target) {
    return Boolean(target.closest("input, textarea, select, [contenteditable='true']"));
  }

  function isSpaceActivated(target) {
    return Boolean(target.closest("button, a, summary, input, select, textarea"));
  }

  function initialIndex() {
    const match = window.location.hash.match(/^#slide-(\d+)$/);
    if (match) return clampIndex(Number.parseInt(match[1], 10) - 1);
    const raw = params.get("slide");
    if (raw) {
      const n = Number.parseInt(raw, 10);
      if (Number.isFinite(n)) return clampIndex(n - 1);
    }
    return 0;
  }

  function bindControls() {
    const map = {
      "btn-prev": () => go(-1),
      "btn-next": () => go(1),
      "btn-overview": openOverview,
      "btn-notes": toggleNotes,
      "btn-fullscreen": toggleFullscreen,
    };
    Object.entries(map).forEach(([id, action]) => {
      const button = document.getElementById(id);
      if (button) button.addEventListener("click", action);
    });

    const overviewClose = document.getElementById("overview-close");
    if (overviewClose) overviewClose.addEventListener("click", () => overviewDialog.close());

    const notesClose = document.getElementById("notes-close");
    if (notesClose) notesClose.addEventListener("click", () => setNotes(false));

    if (overviewDialog) {
      overviewDialog.addEventListener("click", (event) => {
        if (event.target === overviewDialog) overviewDialog.close();
      });
      overviewDialog.addEventListener("close", fitThumbs);
      overviewDialog.addEventListener("cancel", () => {});
    }

    if (blackout) blackout.addEventListener("click", () => toggleBlackout(false));

    document.addEventListener("fullscreenchange", () => {
      const button = document.getElementById("btn-fullscreen");
      if (!button) return;
      const label = document.fullscreenElement ? "退出全屏" : "进入全屏";
      button.setAttribute("aria-label", label);
      button.setAttribute("title", `${label} (F)`);
    });
  }

  function onKeyDown(event) {
    if (event.defaultPrevented || event.altKey || event.ctrlKey || event.metaKey) return;
    const key = event.key;
    const lower = key.toLowerCase();
    const target = event.target instanceof Element ? event.target : document.body;
    const openDialog = document.querySelector("dialog[open]");

    if (openDialog) {
      if (lower === "o" && openDialog === overviewDialog) {
        event.preventDefault();
        overviewDialog.close();
      }
      return;
    }

    if (!blackout.hidden) {
      if (!["Shift", "Control", "Alt", "Meta"].includes(key)) {
        event.preventDefault();
        toggleBlackout(false);
      }
      return;
    }

    if (isTextInput(target)) return;

    if ((key === " " || key === "Enter") && isSpaceActivated(target)) return;

    switch (key) {
      case "ArrowRight":
      case "ArrowDown":
      case "PageDown":
        event.preventDefault();
        go(1);
        break;
      case "ArrowLeft":
      case "ArrowUp":
      case "PageUp":
        event.preventDefault();
        go(-1);
        break;
      case " ":
        event.preventDefault();
        go(1);
        break;
      case "Home":
        event.preventDefault();
        show(0);
        break;
      case "End":
        event.preventDefault();
        show(slides.length - 1);
        break;
      default:
        if (lower === "n") {
          event.preventDefault();
          toggleNotes();
        } else if (lower === "o") {
          event.preventDefault();
          openOverview();
        } else if (lower === "f") {
          event.preventDefault();
          toggleFullscreen();
        } else if (lower === "b") {
          event.preventDefault();
          toggleBlackout();
        } else if (key === "Escape") {
          if (notesOpen) {
            event.preventDefault();
            setNotes(false);
          }
        } else if (key === "?") {
          event.preventDefault();
          showToast("← → 翻页 · N 讲稿 · O 目录 · F 全屏 · B 黑屏", 4000);
        }
        break;
    }
  }

  function onPointerDown(event) {
    if (event.pointerType === "mouse") return;
    if (event.target instanceof Element && event.target.closest("button, a, input, select, textarea, .notes-drawer, dialog")) return;
    touchStart = { x: event.clientX, y: event.clientY, id: event.pointerId };
  }

  function onPointerUp(event) {
    if (!touchStart || touchStart.id !== event.pointerId) return;
    const dx = event.clientX - touchStart.x;
    const dy = event.clientY - touchStart.y;
    touchStart = null;
    if (Math.abs(dx) < 58 || Math.abs(dx) < Math.abs(dy) * 1.25) return;
    go(dx < 0 ? 1 : -1);
  }

  function init() {
    buildOverview();
    bindControls();
    bindEvidence();

    window.addEventListener("resize", fit);
    window.addEventListener("orientationchange", () => window.setTimeout(fit, 80));
    document.addEventListener("keydown", onKeyDown);
    document.addEventListener("pointerdown", onPointerDown, { passive: true });
    document.addEventListener("pointerup", onPointerUp, { passive: true });
    window.addEventListener("hashchange", () => {
      const match = window.location.hash.match(/^#slide-(\d+)$/);
      if (match) show(Number.parseInt(match[1], 10) - 1, { hash: false });
    });

    fit();
    show(initialIndex(), { hash: false, focus: false });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
})();
