// Course overview. X points up, Y left. On wide screens the entire map turns clockwise.
const TAU = 2 * Math.PI;
const blue = "#1f63e0", teal = "#088472";
const clamp = (n, min, max) => Math.max(min, Math.min(n, max));

function plate(ctx, w, h, radius, fill, dy = 0) {
  ctx.beginPath();
  ctx.roundRect(-w / 2, dy - h / 2, w, h, radius);
  ctx.fillStyle = fill;
  ctx.fill();
}

function disc(ctx, x, y, r, color) {
  ctx.beginPath();
  ctx.arc(x, y, r, 0, TAU);
  ctx.fillStyle = color;
  ctx.fill();
}

function block(ctx, w, h, kind) {
  const crate = kind === "crate", rail = kind === "rail";
  const size = Math.min(w, h), edge = Math.min(2, size / 8);
  const radius = rail ? 0 : Math.min(5, size / 4);
  const face = w >= h ? ctx.createLinearGradient(0, -h / 2, 0, h / 2)
    : ctx.createLinearGradient(-w / 2, 0, w / 2, 0);
  face.addColorStop(0, crate ? "#ffd491" : rail ? "#bdcada" : "#91a2b9");
  face.addColorStop(1, crate ? "#ed912f" : rail ? "#95a8bf" : "#53657f");
  plate(ctx, w, h, radius, "#112b4920", edge * 2);
  plate(ctx, w, h + edge, radius, crate ? "#b76322" : rail ? "#6a809a" : "#32465f", edge / 2);
  plate(ctx, w - edge, h - edge, radius, face, -edge / 2);
  if (crate) {
    plate(ctx, w * .75, h * .75, edge, "#e08024");
    plate(ctx, w * .58, h * .58, edge, "#ffb34e");
    ctx.fillStyle = "#ffdc94";
    ctx.fillRect(-w * .08, -h * .44, w * .16, h * .78);
  } else if (!rail && size > 4) {
    const vertical = w < h;
    if (vertical) ctx.rotate(Math.PI / 2);
    const length = Math.max(w, h);
    ctx.fillStyle = "#d6e2f3";
    for (const end of [-1, 1]) {
      ctx.fillRect(end * length * .38 - edge, -size * .3, edge * 2, size * .6);
    }
  }
}

function robot(ctx, state, size) {
  const accent = state.fallen ? "#c02939" : blue;
  ctx.rotate(-state.yaw);
  ctx.scale(size / 28, size / 28);
  const fade = ctx.createLinearGradient(0, -16, 0, -52);
  fade.addColorStop(0, accent + "55");
  fade.addColorStop(1, accent + "00");
  ctx.beginPath();
  ctx.moveTo(0, 0);
  ctx.lineTo(-22, -52);
  ctx.lineTo(22, -52);
  ctx.fillStyle = fade;
  ctx.fill();
  disc(ctx, 0, 0, 19, accent + "3b");
  disc(ctx, 0, 0, 16, "#ffffffec");
  ctx.strokeStyle = accent;
  ctx.lineWidth = 1.5;
  ctx.stroke();
  // Heading arrow, with a white edge so it stays distinct over the gates.
  ctx.beginPath();
  ctx.moveTo(0, -31);
  ctx.lineTo(-8, -14);
  ctx.lineTo(0, -18);
  ctx.lineTo(8, -14);
  ctx.closePath();
  ctx.fillStyle = accent;
  ctx.fill();
  ctx.strokeStyle = "#fff";
  ctx.stroke();
  plate(ctx, 24, 5, 2, "#74879d");
  for (const side of [-1, 1]) {
    ctx.save();
    ctx.translate(side * 11, 0);
    plate(ctx, 5.5, 13, 2, "#162337");
    ctx.fillStyle = "#49596c";
    for (const y of [-4, -1.5, 1, 3.5]) ctx.fillRect(-2.2, y, 4.4, 1);
    ctx.restore();
  }
  ctx.translate(0, -Math.sin(state.pitch) * 4);
  plate(ctx, 17, 21, 4, "#32435b", .7);
  plate(ctx, 15, 18, 3, "#d7e4f2");
  plate(ctx, 15, 13, 3, "#ffffff", -2);
  plate(ctx, 13, 6, 2.5, "#132138", -5);
  for (const x of [-3, 3]) disc(ctx, x, -5, 1.4, "#83dfff");
  disc(ctx, 0, 3, 2.1, "#e44d4b");
}

export function createMap(canvas, world) {
  const ctx = canvas.getContext("2d");
  const floor = document.createElement("canvas");
  const bg = floor.getContext("2d");
  const { xMin, xMax, yMin, yMax } = world.bounds;
  const postWidth = world.walls.find(wall => wall.kind === "post")?.w || 0;
  let width, height, ratio, scale, lastPassed, wide;
  const u = y => width / 2 + ((yMin + yMax) / 2 - y) * scale;
  const v = x => height / 2 + ((xMin + xMax) / 2 - x) * scale;

  function orient(c) {
    if (wide) c.setTransform(0, ratio, -ratio, 0, canvas.width, 0);
    else c.setTransform(ratio, 0, 0, ratio, 0, 0);
  }

  function drawFloor() {
    const sky = bg.createRadialGradient(width / 2, height / 2, 0,
      width / 2, height / 2, Math.hypot(width, height) / 2);
    sky.addColorStop(0, "#e6edf7");
    sky.addColorStop(1, "#d5e1f0");
    bg.fillStyle = sky;
    bg.fillRect(0, 0, width, height);
    bg.fillStyle = "#f7faff";
    bg.fillRect(u(yMax), v(xMax), (yMax - yMin) * scale, (xMax - xMin) * scale);
    const step = scale > 62 ? .25 : .5;
    const halfW = Math.ceil(width / scale / 2) + 1;
    const halfH = Math.ceil(height / scale / 2) + Math.ceil(Math.abs(xMin + xMax) / 2) + 1;
    bg.lineWidth = 1;
    for (const large of [false, true]) {
      bg.strokeStyle = large ? "#7f9cc638" : "#7f9cc619";
      bg.beginPath();
      for (let y = -halfW; y <= halfW; y += step) {
        if (Number.isInteger(y) !== large) continue;
        bg.moveTo(u(y), 0);
        bg.lineTo(u(y), height);
      }
      for (let x = -halfH; x <= halfH; x += step) {
        if (Number.isInteger(x) !== large) continue;
        bg.moveTo(0, v(x));
        bg.lineTo(width, v(x));
      }
      bg.stroke();
    }
    for (let x = -halfH; x <= halfH; x++) {
      for (let y = -halfW; y <= halfW; y++) disc(bg, u(y), v(x), 1.25, "#86a2c75c");
    }
  }

  function route(passed) {
    let from = { x: 0, y: 0, yaw: 0 };
    bg.lineCap = "round";
    world.gates.forEach((gate, i) => {
      const lead = Math.hypot(gate.x - from.x, gate.y - from.y) * scale / 3;
      bg.beginPath();
      bg.moveTo(u(from.y), v(from.x));
      bg.bezierCurveTo(u(from.y) - lead * Math.sin(from.yaw), v(from.x) - lead * Math.cos(from.yaw),
        u(gate.y) + lead * Math.sin(gate.yaw), v(gate.x) + lead * Math.cos(gate.yaw), u(gate.y), v(gate.x));
      bg.strokeStyle = i < passed ? "#45ad9b" : i === passed ? blue : "#8caeea";
      bg.lineWidth = i === passed ? 3 : 2;
      bg.setLineDash([5, 6]);
      bg.stroke();
      from = gate;
    });
    bg.setLineDash([]);
  }

  function drawGate(gate, i, passed) {
    const { x, y, yaw } = gate;
    const span = (gate.width + postWidth) * scale, done = i < passed, active = i === passed;
    const ink = done ? teal : active ? blue : "#5485d9";
    bg.save();
    bg.translate(u(y), v(x));
    bg.rotate(-yaw);
    const post = clamp(scale * .058, 3, 7);
    plate(bg, span, 2 * post, 2, ink + "26");
    plate(bg, span, 2, 1, ink);
    for (const side of [-1, 1]) {
      const px = side * span / 2;
      disc(bg, px, 1, post + 1, "#334961");
      disc(bg, px, -1, post + 1, "#ffffff");
      disc(bg, px, -1, post, ink);
    }
    // Labels sit beyond the outer end of each gate, away from the driving line.
    const dir = (u(y) - width / 2) * Math.cos(yaw) - (v(x) - height / 2) * Math.sin(yaw);
    const r = clamp(scale * .16, 8, 14);
    bg.translate((dir <= 0 ? -1 : 1) * (span / 2 + r + post + 2), 0);
    bg.rotate(yaw - (wide ? Math.PI / 2 : 0));
    disc(bg, 0, 1, r + 1.5, "#31486c24");
    disc(bg, 0, 0, r + 1, active || done ? "#ffffff" : ink);
    disc(bg, 0, 0, r, active || done ? ink : "#ffffff");
    bg.fillStyle = active || done ? "#ffffff" : "#325fa9";
    bg.textAlign = "center";
    bg.textBaseline = "middle";
    bg.font = `bold ${Math.round(r * 1.21)}px system-ui, sans-serif`;
    bg.fillText(i + 1, 0, 0);
    bg.restore();
  }

  // Cache the static field until a gate is passed or the viewport changes.
  return function draw(state, passed) {
    const w = canvas.clientWidth, h = canvas.clientHeight, dpr = Math.min(2, window.devicePixelRatio || 1);
    if (!w || !h) return;
    const landscape = w > 1.26 * h;
    const frameW = landscape ? h : w, frameH = landscape ? w : h;
    if (width !== frameW || height !== frameH || wide !== landscape || ratio !== dpr) {
      wide = landscape;
      width = frameW;
      height = frameH;
      ratio = dpr;
      canvas.width = floor.width = Math.round(w * ratio);
      canvas.height = floor.height = Math.round(h * ratio);
      // On wide screens the side controls occupy the ends of the rotated frame.
      const length = wide ? height * .70 : height - 36;
      scale = Math.max(1, Math.min((width - 36) / (yMax - yMin), length / (xMax - xMin)));
      orient(bg);
      lastPassed = -1;
    }
    if (lastPassed !== passed) {
      drawFloor();
      route(passed);
      for (const wall of world.walls) {
        if (wall.kind === "post") continue;
        bg.save();
        bg.translate(u(wall.y), v(wall.x));
        block(bg, wall.d * scale, wall.w * scale, wall.kind);
        bg.restore();
      }
      world.gates.forEach((gate, i) => drawGate(gate, i, passed));
      lastPassed = passed;
    }
    ctx.resetTransform();
    ctx.drawImage(floor, 0, 0);
    orient(ctx);
    state.boxes.forEach(({ x, y, q }, i) => {
      const { w, d } = world.boxes[i];
      const [qx, qy, qz, qw] = q;
      ctx.save();
      ctx.translate(u(y), v(x));
      ctx.rotate(-Math.atan2(2 * (qw * qz + qx * qy), 1 - 2 * (qy * qy + qz * qz)));
      block(ctx, d * scale, w * scale, "crate");
      ctx.restore();
    });
    ctx.save();
    ctx.translate(u(state.y), v(state.x));
    robot(ctx, state, clamp(scale * .39, 21, 48));
    ctx.restore();
  };
}
