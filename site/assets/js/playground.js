import { course, crossed } from "./play-course.js";
import { createSimulation, createSimple } from "./play-physics.js";
import { createMap } from "./play-map.js";

const byId = id => document.getElementById(id);
const play = byId("play"), arena = play.querySelector(".arena");
const guide = byId("guide"), canvas = byId("perspective-screen"), map = byId("map-screen");
const drawMap = createMap(map, course);
const pad = [...play.querySelectorAll("[data-drive]")];
const bars = course.gates.map(() => byId("progress").appendChild(document.createElement("span")));
const keys = new Map(), fingers = new Map();
const keymap = {
  KeyW: "up", ArrowUp: "up", KeyS: "down", ArrowDown: "down",
  KeyA: "left", ArrowLeft: "left", KeyD: "right", ArrowRight: "right",
};
const held = new Set();
const formatTime = t => Math.floor(t / 60) + ":" + (Math.floor(t * 10) % 600 / 10).toFixed(1).padStart(4, "0");
let sim, scene, pendingEngine, started = false, paused = false, crouch = false, passed = 0, elapsed = 0;
let dragging, messageTimer, dirty = true, last = 0, lastHud = 0, settle = 0;
const finished = () => passed === course.gates.length;
const active = () => sim && !paused && !guide.open && !finished();
function wake() { dirty = true; }
function notify(message) {
  const notice = byId("notice");
  notice.textContent = message;
  notice.hidden = false;
  clearTimeout(messageTimer);
  messageTimer = setTimeout(() => { notice.hidden = true; }, 1500);
}
function changeEngine(next) {
  sim?.dispose();
  sim = next;
  byId("engine").textContent = sim.state.engine === "MuJoCo" ? "· MuJoCo" : "· Basic motion";
  wake();
}
function camera(overhead) {
  const useMap = overhead || !scene;
  canvas.hidden = useMap;
  map.hidden = !useMap;
  arena.classList.toggle("is-map", useMap);
  byId("perspective").disabled = !scene;
  byId("perspective").setAttribute("aria-pressed", String(!useMap));
  byId("map").setAttribute("aria-pressed", String(useMap));
  byId("recenter").hidden = true;
  if (!useMap) scene.center(!started);
  wake();
}
function controls() {
  held.clear();
  for (const direction of [...keys.values(), ...fingers.values()]) held.add(direction);
  pad.forEach(button => button.classList.toggle("active", held.has(button.dataset.drive)));
}
function release() {
  fingers.clear();
  keys.clear();
  dragging = null;
  controls();
}
function pause(stop) {
  if (!sim || finished()) return;
  release();
  paused = stop;
  byId("stop").hidden = !paused;
  byId("pause").setAttribute("aria-label", paused ? "Resume" : "Pause");
  byId("pause").title = (paused ? "Resume" : "Pause") + " (P)";
  byId("pause").querySelector("path").setAttribute("d", paused ? "M8 5 18 12 8 19Z" : "M8 5v14M16 5v14");
  byId("stop-title").textContent = "Paused";
  byId("summary").textContent = "Drive between the blue posts to clear each gate.";
  byId("resume").textContent = "Resume";
  if (paused) byId("resume").focus({ preventScroll: true });
  last = 0;
  wake();
}
function setCrouch(next) {
  crouch = next;
  byId("crouch").setAttribute("aria-pressed", String(next));
  byId("crouch").querySelector("span").textContent = next ? "Stand" : "Crouch";
  settle = Math.max(settle, 0.6);
}
function restart() {
  if (!sim) return;
  if (pendingEngine) {
    changeEngine(pendingEngine);
    pendingEngine = null;
  }
  sim.reset();
  started = false;
  passed = elapsed = settle = 0;
  setCrouch(false);
  pause(false);
  scene?.center(true);
  byId("recenter").hidden = true;
  byId("notice").hidden = true;
  updateHud();
}
function complete() {
  release();
  updateHud();
  let best;
  try {
    const key = "bl-floor-01-" + sim.state.engine;
    best = Number(localStorage.getItem(key));
    if (!best || best > elapsed) localStorage.setItem(key, elapsed);
  } catch { /* a private window can still finish the course */ }
  byId("stop-title").textContent = "All five gates cleared";
  byId("summary").textContent = "Time " + formatTime(elapsed) + (best > 0 ?
    (elapsed < best ? " · New personal best" : " · Best " + formatTime(best)) : "");
  byId("resume").textContent = "Drive again";
  byId("stop").hidden = false;
  byId("resume").focus({ preventScroll:true });
}
function updateHud() {
  const s = sim.state, gate = course.gates[passed];
  byId("speed").textContent = Math.abs(s.speed).toFixed(2);
  byId("pitch").textContent = (s.pitch * 180 / Math.PI).toFixed(1).replace("-0.0","0.0") + "°";
  byId("time").textContent = formatTime(elapsed);
  byId("gate").textContent = gate ? "Gate 0" + (passed + 1) : "Finished";
  bars.forEach((bar, i) => { bar.className = i === passed ? "next" : i < passed ? "done" : ""; });
  byId("range").textContent = gate ? Math.hypot(gate.x - s.x, gate.y - s.y).toFixed(1) + " m" : "";
  if (gate) {
    const angle = s.yaw - Math.atan2(gate.y - s.y, gate.x - s.x);
    byId("bearing").style.transform = "rotate(" + angle + "rad)";
  }
}
function frame(now) {
  const dt = last ? Math.min(0.25, (now - last) / 1000) : 0;
  last = now;
  const turn = Number(held.has("left")) - Number(held.has("right"));
  const drive = Number(held.has("up")) - Number(held.has("down"));
  if (active()) {
    if (turn || drive) { started = true; settle = 2.5; }
    if (started) elapsed += dt;
    if (settle > 0) {
      settle -= dt;
      const before = { x: sim.state.x, y: sim.state.y };
      // Physics stays on a fixed substep even on a slow software renderer.
      const steps = Math.max(1, Math.ceil(dt * 30));
      for (let i = 0; i < steps; i++) sim.step(dt / steps, drive, turn, crouch);
      if (crossed(course.gates[passed], before, sim.state)) {
        passed++;
        if (finished()) complete();
        else notify("Gate 0" + passed + " cleared");
        lastHud = 0;
      }
      wake();
    }
  }
  if (dirty) {
    if (!canvas.hidden) {
      try { scene.draw(sim.state, passed, dt, turn); }
      catch (error) {
        console.warn("Lost 3D view", error);
        useMapFallback();
      }
    }
    if (canvas.hidden) drawMap(sim.state, passed);
    dirty = false;
  }
  if (now - lastHud >= 90 && active() && (started || settle > 0)) {
    updateHud();
    lastHud = now;
  }
  requestAnimationFrame(frame);
}

for (const button of pad) {
  button.addEventListener("pointerdown", e => {
    if (!active() || e.button !== 0) return;
    e.preventDefault();
    button.setPointerCapture(e.pointerId);
    fingers.set(e.pointerId, button.dataset.drive);
    controls();
  });
  for (const type of ["lostpointercapture","pointercancel","pointerup"]) {
    button.addEventListener(type, e => { fingers.delete(e.pointerId); controls(); });
  }
  // Keyboard and assistive technology can activate a button without a pointer.
  button.addEventListener("click", e => {
    if (e.detail !== 0 || !active()) return;
    const key = Symbol();
    keys.set(key, button.dataset.drive);
    controls();
    setTimeout(() => { keys.delete(key); controls(); }, 280);
  });
}
byId("perspective").onclick = () => camera(false);
byId("map").onclick = () => camera(true);
byId("recenter").onclick = () => camera(false);
byId("restart").onclick = restart;
byId("pause").onclick = () => pause(!paused);
byId("resume").onclick = () => finished() ? restart() : pause(false);
byId("instructions").onclick = () => { release(); guide.showModal(); };
byId("crouch").onclick = () => { if (active()) setCrouch(!crouch); };
byId("push").onclick = () => {
  if (!active()) return;
  started = true;
  sim.push();
  settle = 2.5;
  notify("Push applied");
};
function fullLabel() {
  const full = document.fullscreenElement || play.classList.contains("expanded");
  const text = full ? "Exit full screen" : "Enter full screen";
  byId("expand").setAttribute("aria-label", text);
  byId("expand").title = text + " (F)";
  byId("expand").querySelector("path").setAttribute("d", full ?
    "M9 4v5H4m11-5v5h5m-5 11v-5h5M9 20v-5H4" : "M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5");
  wake();
}
document.addEventListener("fullscreenchange", fullLabel);
byId("expand").onclick = async () => {
  if (document.fullscreenElement) return document.exitFullscreen();
  if (document.fullscreenEnabled) {
    try { await play.requestFullscreen(); return; } catch { /* use the entire viewport */ }
  }
  const expanded = play.classList.toggle("expanded");
  if (window.frameElement) window.frameElement.classList.toggle("play-max", expanded);
  fullLabel();
};
const actions = {KeyP: "pause", KeyR:"restart", KeyC:"crouch", Space:"push", KeyF:"expand", Slash:"instructions"};
window.addEventListener("keydown", e => {
  if (guide.open || e.altKey || e.metaKey || e.ctrlKey || !sim) return;
  if (e.code === "Escape" && play.classList.contains("expanded")) return byId("expand").click();
  if (e.code === "Space" && e.target.closest("button, a") && e.target.matches(":focus-visible")) return;
  if (keymap[e.code]) {
    e.preventDefault();
    if (active()) { keys.set(e.code, keymap[e.code]); controls(); }
  } else if (e.code === "KeyV" || actions[e.code]) {
    e.preventDefault();
    if (e.repeat) return;
    if (e.code === "KeyV") camera(map.hidden);
    else byId(actions[e.code]).click();
  }
});
window.addEventListener("keyup", e => { keys.delete(e.code); controls(); });
window.addEventListener("blur", release);
document.addEventListener("visibilitychange", () => {
  if (document.hidden && started && active()) pause(true);
});
new IntersectionObserver(([entry]) => {
  if (!entry.isIntersecting && active() && started) pause(true);
}).observe(play);
canvas.addEventListener("pointerdown", e => {
  if (e.button !== 0 || !scene) return;
  canvas.setPointerCapture(e.pointerId);
  dragging = e;
});
canvas.addEventListener("pointermove", e => {
  if (dragging?.pointerId !== e.pointerId) return;
  scene.drag(e.clientX - dragging.clientX, e.clientY - dragging.clientY);
  dragging = e;
  byId("recenter").hidden = false;
  wake();
});
canvas.addEventListener("lostpointercapture", () => { dragging = null; });
canvas.addEventListener("wheel", e => {
  if (!scene || e.ctrlKey || (window.self !== window.top && !document.fullscreenElement)) return;
  e.preventDefault();
  scene.zoom(e.deltaY * (e.deltaMode ? 16 : 1));
  byId("recenter").hidden = false;
  wake();
}, { passive: false });
function useMapFallback() {
  scene = null;
  camera(true);
  notify("3D unavailable · Map controls active");
}
canvas.addEventListener("webglcontextlost", useMapFallback);
new ResizeObserver(wake).observe(arena);

// Start the map and lightweight engine even on slow connections. A late
// physics download must never teleport a robot already on the course.
changeEngine(createSimple(course));
createSimulation(course).then(next => {
  if (next.state.engine === sim.state.engine) { next.dispose(); return; }
  if (started || crouch || settle > 0) pendingEngine = next;
  else changeEngine(next);
});
camera(true);
updateHud();
byId("loading").hidden = true;
requestAnimationFrame(frame);
let requestedMap = false;
byId("map").addEventListener("click", () => { requestedMap = true; });
import("./play-scene.js").then(m => m.createScene(canvas, course)).then(view => {
  scene = view;
  camera(requestedMap);
}).catch(useMapFallback);
