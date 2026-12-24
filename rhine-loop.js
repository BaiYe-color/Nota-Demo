/* Rhine-inspired folded ribbon loop, adapted for the Nota Harness deck.
 * Geometry and folding maths are migrated from CET-V2.0's src/visuals/rhineLoop.ts.
 * The CET brand symbols and caption are deliberately removed; the loop itself is kept.
 */
(() => {
  "use strict";

  const PI2 = 2 * Math.PI;
  const cycleMs = 12_500;
  const radius = 130;
  const centre = 195;
  const halfWidth = 29;
  const tangentLength = Math.sqrt(centre ** 2 - radius ** 2);
  const arc = Math.acos(-radius / centre);
  const lobe = 2 * (tangentLength + radius * arc);
  const length = 2 * lobe;
  const sections = 232;
  const vertices = sections * 4;

  function sample(distance) {
    const sign = distance < lobe ? 1 : -1;
    const s = distance % lobe;
    if (s < tangentLength || s > lobe - tangentLength) {
      const dir = s < tangentLength ? 1 : -1;
      const u = dir === 1 ? s : lobe - s;
      return {
        x: sign * u * tangentLength / centre,
        y: -dir * u * radius / centre,
        nx: radius / centre,
        ny: sign * dir * tangentLength / centre,
      };
    }
    const a = (s - tangentLength) / radius - arc;
    return {
      x: sign * (centre + radius * Math.cos(a)),
      y: radius * Math.sin(a),
      nx: -Math.cos(a),
      ny: -sign * Math.sin(a),
    };
  }

  const track = Array.from({ length: sections }, (_, i) => {
    const angle = PI2 * i / sections;
    return {
      ...sample(i * length / sections),
      roll: 0.36 * Math.sin(angle + 0.65) + 0.09 * Math.sin(3 * angle),
      lift: Math.cos(angle),
      ridge: i % 2 === 0 ? 1 : -1,
    };
  });

  function ease(start, end, t) {
    const x = Math.min(1, Math.max(0, (t - start) / (end - start)));
    return x * x * (3 - 2 * x);
  }

  function loopPose(elapsed) {
    const t = elapsed % cycleMs / cycleMs;
    const reopen = ease(0.875, 1, t);
    const flat = ease(0.325, 0.445, t) - reopen;
    const roll = PI2 * Math.min(1, t / 0.34);
    const gap = 56 * (ease(0.445, 0.47, t) - ease(0.85, 0.875, t));
    return { flat, roll, gap, offset: length * (t - 0.445) / 0.43 };
  }

  function foldedPose(elapsed, duration = 18000, phase = 0.5) {
    const t = ((elapsed / duration + phase) % 1 + 1) % 1;
    return { flat: 0, roll: PI2 * t, gap: 0, offset: 0 };
  }

  function palette(from, to) {
    return Array.from({ length: 256 }, (_, i) =>
      "rgb(" + from.map((v, j) => Math.round(v + (to[j] - v) * i / 255)).join(",") + ")");
  }
  const paper = palette([39, 37, 28], [238, 234, 219]);
  // Warm ivory sampled from the left cover panel, with enough shading to keep the fold readable.
  const ivory = palette([247, 243, 234], [198, 186, 167]);

  function createLoopPainter(ctx, options = {}) {
    const outline = new Path2D();
    outline.moveTo(0, 0);
    for (const station of track) outline.lineTo(station.x, station.y);
    outline.closePath();

    const points = Array.from({ length: vertices }, () => ({ x: 0, y: 0, z: 0 }));
    const mesh = points.map((a, i) => {
      const side = i % 4 === 3 ? i - 3 : i + 1;
      return {
        a,
        b: points[(i + 4) % vertices],
        c: points[(side + 4) % vertices],
        d: points[side],
        depth: 0,
        light: 0,
      };
    });
    const visible = [];

    function fold(pose, colors) {
      const relief = 1 - pose.flat;
      for (let i = 0; i < sections; i++) {
        const station = track[i];
        const angle = pose.roll + station.roll * relief;
        const sin = Math.sin(angle);
        const cos = Math.cos(angle);
        const span = halfWidth + 2.45 * station.ridge * relief;
        const thickness = (10 + 5.6 * station.ridge) * relief;
        for (let j = 0; j < 4; j++) {
          const width = j === 0 || j === 3 ? -span : span;
          const height = j < 2 ? thickness : -thickness;
          const shift = width * cos - height * sin;
          const z = width * sin + height * cos + 9 * station.lift * relief;
          const p = points[i * 4 + j];
          p.x = station.x + station.nx * shift + 0.13 * z;
          p.y = station.y + station.ny * shift - 0.37 * z;
          p.z = z;
        }
      }

      visible.length = 0;
      const shade = 1 - ease(0.2, 1, pose.flat);
      for (let i = 0; i < vertices; i++) {
        const face = mesh[i];
        const { a, b, c, d } = face;
        const u = c.x - a.x;
        const v = c.y - a.y;
        const w = c.z - a.z;
        const x = d.x - b.x;
        const y = d.y - b.y;
        const z = d.z - b.z;
        const facing = u * y - v * x;
        if (facing < 0.001) continue;
        const nx = v * z - w * y;
        const ny = w * x - u * z;
        const nz = facing + 0.13 * nx - 0.37 * ny;
        const diffuse = (-0.57 * nx - 0.68 * ny + 0.46 * nz) / Math.hypot(nx, ny, nz);
        const intensity = 0.22 + 0.66 * Math.max(0, diffuse) + 0.1 * Math.max(0, diffuse) ** 8;
        const station = track[i >> 2];
        const under = station.lift < 0 ? 1 - ease(26, 76, Math.abs(station.x)) : 0;
        const brightness = intensity * (1 - 0.48 * under);
        face.light = shade * (colors === paper ? brightness : 1 - brightness);
        face.depth = a.z + b.z + c.z + d.z + (station.lift > 0 ? 320 : 0);
        visible.push(face);
      }
      visible.sort((a, b) => a.depth - b.depth);
      ctx.lineWidth = 0.85;
      ctx.lineJoin = "round";
      for (const { a, b, c, d, light } of visible) {
        ctx.fillStyle = ctx.strokeStyle = colors[Math.round(255 * light)];
        ctx.beginPath();
        ctx.moveTo(a.x, a.y);
        ctx.lineTo(b.x, b.y);
        ctx.lineTo(c.x, c.y);
        ctx.lineTo(d.x, d.y);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
      }
    }

    function mark(pose, ink) {
      ctx.fillStyle = ink;
      if (pose.flat === 1) {
        ctx.save();
        ctx.strokeStyle = ink;
        ctx.lineWidth = 2 * halfWidth;
        ctx.lineJoin = "round";
        ctx.setLineDash([length - pose.gap, pose.gap]);
        ctx.lineDashOffset = -pose.offset;
        ctx.stroke(outline);
        ctx.restore();
      }
    }

    return (elapsed, dark) => {
      const { width, height } = ctx.canvas;
      if (!width || !height) return;
      const pose = options.folded
        ? foldedPose(elapsed, options.duration, options.phase)
        : loopPose(elapsed);
      const colors = dark ? ivory : paper;
      ctx.save();
      ctx.clearRect(0, 0, width, height);
      const scale = Math.min(width / 760, height / 454);
      ctx.translate(width / 2, height / 2 - 34 * scale);
      ctx.scale(scale, scale);
      if (pose.flat < 1) fold(pose, colors);
      mark(pose, colors[0]);
      ctx.restore();
    };
  }

  function mountCanvas(canvas) {
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const width = 1520;
    const height = 908;
    canvas.width = width;
    canvas.height = height;

    const duration = Number(canvas.dataset.duration) || 18000;
    const phase = canvas.dataset.phase === undefined ? 0.5 : Number(canvas.dataset.phase);
    const painter = createLoopPainter(ctx, { folded: true, duration, phase });
    const query = new URLSearchParams(window.location.search);
    const still = query.get("motion") === "off" ||
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    const started = performance.now();
    const paint = (now) => painter(now, true);
    paint(0);
    if (still) return;

    let previous = 0;
    const tick = (now) => {
      const visible = canvas.offsetParent !== null && canvas.getClientRects().length > 0;
      if (visible && !document.hidden) {
        if (!previous) previous = now;
        if (now - previous >= 1000 / 30 - 1) {
          paint(now - started);
          previous = now;
        }
      } else {
        previous = 0;
      }
      window.requestAnimationFrame(tick);
    };
    window.requestAnimationFrame(tick);
  }

  const mountAll = () => {
    document.querySelectorAll("canvas.rhine-loop").forEach(mountCanvas);
  };

  window.NotaRhine = { cycleMs, loopPose, createLoopPainter, mountCanvas, mountAll };
  mountAll();
})();
