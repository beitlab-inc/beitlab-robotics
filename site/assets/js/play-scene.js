// Browser renderer for the public, articulated Balance Robot model.
// The course uses X-forward / Z-up. Only the rendering layer changes axes.
import * as T from "./vendor/three.module.min.js";
import { buildRobot, environment, shadowTexture } from "./robot3d.js?v=play1";

const BLUE = 0x1263ef, INK = 0x233854, GREEN = 0x078573;
const clamp = T.MathUtils.clamp;
const pos = (x, y, z) => new T.Vector3(x, z, -y);
const block = new T.BoxGeometry();
const paint = (color, map = null) => new T.MeshStandardMaterial({ color, map, roughness: 0.76, envMapIntensity: 0.23 });
const panel = (color, map = null) => new T.MeshBasicMaterial({ color, map });
function texture(w, h, draw) {
  const canvas = document.createElement("canvas");
  canvas.width = w;
  canvas.height = h;
  draw(canvas.getContext("2d"), w, h);
  const map = new T.CanvasTexture(canvas);
  map.colorSpace = T.SRGBColorSpace;
  map.anisotropy = 4;
  return map;
}

function addBox(parent, material, x, y, z, w, d, h) {
  const mesh = new T.Mesh(block, material);
  mesh.position.copy(pos(x, y, z));
  mesh.scale.set(w, h, d);
  mesh.receiveShadow = true;
  mesh.castShadow = true;
  parent.add(mesh);
  return mesh;
}

// Floor paint is a single textured surface, including the lines between gates.
function floorMap(world) {
  const { xMin, yMax } = world.bounds;
  return texture(2048, 1536, (g, w, h) => {
    g.fillStyle = "#e3ebf3";
    g.fillRect(0, 0, w, h);
    const u = x => (x - xMin) * 256, v = y => (yMax - y) * 256;
    for (let i = -12; i <= 26; i++) {
      g.fillStyle = i % 4 ? "#d7e1ed" : "#c5d1de";
      g.fillRect(u(i / 4), 0, i % 4 ? 1 : 2, h);
      g.fillRect(0, v(i / 4), w, i % 4 ? 1 : 2);
    }
    g.fillStyle = "#94a7ba";
    for (let x = -1; x <= 6; x++) for (let y = -2; y <= 2; y++) {
      g.fillRect(u(x) - 5, v(y), 12, 2);
      g.fillRect(u(x), v(y) - 5, 2, 12);
    }
    g.strokeStyle = "#879fbb";
    g.lineWidth = 3;
    g.strokeRect(40, 40, w - 80, h - 80);
    for (const side of [1, -1]) {
      g.save();
      g.translate(w / 2, h / 2);
      g.scale(side, side);
      g.fillStyle = "#768eae";
      g.font = "bold 29px monospace";
      g.fillText("BEITLAB    /    TEST FLOOR      01", -865, -686);
      for (let i = 0; i < 27; i++) g.fillRect(100 + i * 31, -710, 3, i % 5 ? 12 : 26);
      g.restore();
    }
    for (const wall of world.walls) {
      g.shadowColor = "#132b5090";
      g.shadowBlur = 18;
      g.fillStyle = "#77879b";
      g.fillRect(u(wall.x - wall.w / 2), v(wall.y + wall.d / 2), wall.w * 256, wall.d * 256);
      g.shadowBlur = 0;
    }
    let from = {x:0, y:0, yaw:0};
    for (const [i, gate] of world.gates.entries()) {
      const lead = Math.hypot(gate.x - from.x, gate.y - from.y) * 0.38;
      g.beginPath();
      g.moveTo(u(from.x), v(from.y));
      g.bezierCurveTo(u(from.x + lead * Math.cos(from.yaw)), v(from.y + lead * Math.sin(from.yaw)),
        u(gate.x - lead * Math.cos(gate.yaw)), v(gate.y - lead * Math.sin(gate.yaw)), u(gate.x), v(gate.y));
      g.setLineDash([24, 17]);
      g.lineWidth = 6;
      g.strokeStyle = "#608fda";
      g.stroke();
      g.setLineDash([]);
      g.save();
      g.translate(u(gate.x),v(gate.y));
      g.rotate(-gate.yaw);
      for (const x of [-75,-54]) {
        g.beginPath();
        g.moveTo(x - 16, -26); g.lineTo(x, 0); g.lineTo(x - 16, 26);
        g.lineWidth = 9; g.strokeStyle = "#225cd0"; g.stroke();
      }
      g.fillStyle = "#637e9b";
      g.font = "bold 31px monospace";
      g.translate(-23, -gate.width * 92);
      g.rotate(Math.PI / 2);
      g.fillText("0" + (i + 1), -28, 0);
      g.restore();
      from = gate;
    }
    // The docking circle leaves a gap facing the first gate.
    g.lineWidth = 6;
    g.strokeStyle = "#3576e7";
    g.beginPath();
    g.arc(u(0), v(0), 63, 0.59, Math.PI * 2 - 0.59);
    g.stroke();
    g.fillStyle = "#4266a7";
    g.font = "bold 18px monospace";
    g.translate(u(-0.29), v(0));
    g.rotate(Math.PI / 2);
    g.textAlign = "center";
    g.fillText("START", 0, 0);
  });
}

function arena(scene, world) {
  const white = paint(0xf7faff), graphite = paint(INK), steel = paint(0x7089a7);
  const floor = new T.Mesh(new T.PlaneGeometry(8, 6), paint(0xffffff, floorMap(world)));
  floor.rotation.x = -Math.PI / 2;
  floor.position.x = 2.55;
  floor.receiveShadow = true;
  scene.add(floor);
  addBox(scene, white, 2.55, 0, -0.04, 8.02, 6.02, 0.075);
  const base = new T.Mesh(new T.PlaneGeometry(120, 120), panel(0xc9d5e3));
  base.rotation.x = -Math.PI / 2;
  base.position.y = -0.12;
  scene.add(base);
  const band = paint(0x2b67dc);
  const label = panel(0xffffff, texture(512, 64, g => {
    g.fillStyle = "#273d5a";
    g.fillRect(0, 0, 512, 64);
    g.fillStyle = "#fbfdff";
    g.font = "bold 38px monospace";
    g.fillText("BEITLAB", 20, 46);
    g.fillStyle = "#79abff";
    for (let i = 0; i < 6; i++) {
      const x = 328 + i * 26;
      g.beginPath(); g.moveTo(x,46); g.lineTo(x+14,16); g.lineTo(x+28,16);
      g.lineTo(x+14,46); g.fill();
    }
  }));
  for (const {x, y, w, d, h, kind} of world.walls) {
    if (kind === "post") continue;
    const rail = kind === "rail";
    addBox(scene, graphite, x, y, 0.023, w, d, 0.046);
    addBox(scene, rail ? white : steel, x, y, h / 2 + 0.022, w, d, h - 0.044);
    const along = w > d;
    const length = Math.max(w, d);
    if (!rail && length > 1) {
      const sign = new T.Mesh(new T.PlaneGeometry(0.65, 0.081), label);
      sign.position.copy(pos(x, y, h + 0.001));
      sign.rotation.x = -Math.PI / 2;
      sign.rotateZ(along ? Math.PI : Math.PI / 2);
      scene.add(sign);
    }
    const segments = rail ? Math.round(length / 0.8) : 2;
    for (let i = 0; i < segments; i++) {
      const offset = (i / (segments - 1) - 0.5) * (length - 0.13);
      addBox(scene, rail ? steel : white, x + (along ? offset : 0), y + (along ? 0 : offset),
        h / 2 + 0.021, along ? 0.041 : w + 0.006, along ? d + 0.006 : 0.041, h - 0.038);
    }
    if (rail) addBox(scene, band, x, y, h - 0.03, w + 0.002, d + 0.002, 0.018);
  }

  // Numbered pylons have open tops, so the camera can follow through a gate.
  const posts = [];
  const highlights = world.gates.map((gate, i) => {
    const frame = new T.Group();
    frame.position.copy(pos(gate.x, gate.y, 0));
    frame.rotation.y = gate.yaw;
    scene.add(frame);
    const color = panel(BLUE);
    const number = panel(0xffffff, texture(160, 160, (c, w, h) => {
      c.fillStyle = "#ffffff";
      c.font = "bold 88px monospace";
      c.textAlign = "center";
      c.fillText("0" + (i + 1), w / 2, 111);
    }));
    number.transparent = true;
    const strip = addBox(frame, color, 0, 0, 0.001, 0.045, gate.width, 0.001);
    strip.castShadow = false;
    for (const side of [-1,1]) {
      const offset = side * (gate.width / 2 + 0.04);
      addBox(frame, graphite, 0, offset, 0.026, 0.118, 0.118, 0.052);
      const post = new T.Group();
      frame.add(post);
      posts.push({ post, x: gate.x - Math.sin(gate.yaw) * offset, y: gate.y + Math.cos(gate.yaw) * offset });
      addBox(post, white, 0, offset, 0.247, 0.08, 0.08, 0.39);
      addBox(post, color, 0, offset, 0.23, 0.082, 0.04, 0.326);
      addBox(post, color, 0, offset, 0.456, 0.091, 0.139, 0.139);
      addBox(post, graphite, 0, offset, 0.526, 0.091, 0.139, 0.009);
      for (const dir of [-1, 1]) {
        const sign = new T.Mesh(new T.PlaneGeometry(0.14, 0.14), number);
        sign.rotation.y = dir * Math.PI / 2;
        sign.position.copy(pos(0.046 * dir, offset, 0.456));
        post.add(sign);
      }
    }
    return color;
  });

  const decal = texture(256, 256, c => {
    c.fillStyle = "#edaa43"; c.fillRect(0,0,256,256);
    c.fillStyle = "#263344";
    for (const x of [0, 224]) for (const y of [0, 224]) c.fillRect(x,y,32,32);
    c.strokeStyle = "#a76816"; c.lineWidth = 6;
    c.strokeRect(32,32,192,192);
    c.strokeStyle = "#ffe2a2"; c.lineWidth = 10;
    c.beginPath(); c.moveTo(36,217); c.lineTo(217,36);
    c.moveTo(36,36); c.lineTo(217,217); c.stroke();
    c.fillStyle = "#edaa43"; c.fillRect(83,98,90,60);
    c.fillStyle = "#4d3925"; c.font = "bold 33px monospace";
    c.fillText("BL",109,139);
  });
  const cargo = paint(0xffffff, decal);
  const crates = world.boxes.map(b => addBox(scene, cargo, b.x, b.y, b.h / 2, b.w, b.d, b.h));
  return { highlights, crates, posts };
}

export async function createScene(canvas, world) {
  const renderer = new T.WebGLRenderer({ canvas, antialias: true, alpha: false });
  const scene = new T.Scene();
  const [model, bin] = await Promise.all(["robot.json", "robot.bin"].map(async file => {
    const res = await fetch(new URL("../robot/" + file, import.meta.url));
    if (!res.ok) throw new Error("Missing robot display asset");
    return file.endsWith("json") ? res.json() : res.arrayBuffer();
  }));
  scene.background = new T.Color(0xdde6f1);
  scene.fog = new T.FogExp2(0xdde6f1, 0.163);
  scene.environment = environment(renderer);
  scene.add(new T.HemisphereLight(0xf4f8ff, 0xb8c7e1, 0.55));
  const sunlight = new T.DirectionalLight(0xfff6e8, 1.69);
  sunlight.position.set(0.1, 6, 3.5);
  sunlight.target.position.x = 2.55;
  sunlight.castShadow = true;
  Object.assign(sunlight.shadow.camera, { left:-5.3, right:5.3, top:5.3, bottom:-5.3, near:0.1, far:15 });
  sunlight.shadow.camera.updateProjectionMatrix();
  sunlight.shadow.mapSize.set(1536,1536);
  sunlight.shadow.normalBias = 0.003;
  sunlight.shadow.bias = -0.00012;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T.PCFSoftShadowMap;
  scene.add(sunlight, sunlight.target);
  const { highlights, crates, posts } = arena(scene, world);
  const robot = buildRobot(model, bin);
  let detail = 1;
  let slowFrames = 0;
  robot.root.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; m.material.envMapIntensity = 0.71; } });
  // Illuminated display faces on the two round visor apertures.
  const eyeFace = panel(0xffffff, texture(128, 128, g => {
    g.fillStyle = "#0a1b30";
    g.fillRect(0, 0, 128, 128);
    g.beginPath(); g.arc(64, 64, 33, 0, Math.PI * 2);
    g.lineWidth = 13; g.strokeStyle = "#5edaef"; g.stroke();
    g.fillStyle = "#ffffff";
    g.beginPath(); g.arc(48, 42, 9, 0, Math.PI * 2); g.fill();
  }));
  const display = new T.CircleGeometry(0.0156, 32);
  for (const side of [-1, 1]) {
    const eye = new T.Mesh(display, eyeFace);
    eye.position.set(0.0319, side * 0.029, 0.01);
    eye.rotation.set(0, Math.PI / 2, 0);
    robot.link.head_tilt.add(eye);
  }
  const axle = new T.Group(), body = new T.Group();
  body.add(robot.root);
  axle.add(body);
  scene.add(axle);
  const shadow = new T.Mesh(new T.PlaneGeometry(0.36, 0.43),
    new T.MeshBasicMaterial({ map: shadowTexture(), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2;
  axle.add(shadow);
  shadow.position.y = 0.003 - model.wheel_radius;
  const camera = new T.PerspectiveCamera(43, 1, 0.018, 35);
  const wheelCenter = new T.Vector3();
  const rotation = new T.Quaternion().setFromAxisAngle(new T.Vector3(1,0,0), -Math.PI / 2);
  const unrotate = rotation.clone().invert();
  const tmp = new T.Quaternion();
  let azimuth, elevation, range, steering, orbit, lastHip, previousProgress;
  function center(start = false) {
    azimuth = start ? 0.29 : 0;
    range = start ? 1.38 : 1.5;
    elevation = start ? 0.33 : 0.47;
    orbit = false;
    steering = 0;
  }
  center(true);
  const viewAngle = () => clamp((camera.aspect - 0.75) / 1.2, 0, 1);
  function draw(s, passed, dt, turn) {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (!w || !h) return;
    // Slow software GL and phones can miss the physics tick budget. Reduce
    // pixel cost after consecutive slow frames, never the simulation rate.
    if (dt >= 0.075 && detail > 0.61) {
      if (++slowFrames >= 6) {
        detail *= 0.76;
        slowFrames = 0;
      }
    } else slowFrames = 0;
    const ratio = Math.min(window.devicePixelRatio, 1.65, Math.sqrt(1800000 / (w * h))) * detail;
    if (canvas.width !== Math.floor(w * ratio) || canvas.height !== Math.floor(h * ratio)) {
      renderer.setPixelRatio(ratio);
      renderer.setSize(w,h,false);
      camera.aspect = w / h;
      camera.fov = 46 + 13 * clamp((1.3 - camera.aspect) / 0.77, 0, 1);
      camera.updateProjectionMatrix();
    }
    if (passed !== previousProgress) {
      highlights.forEach((m, i) => m.color.setHex(i < passed ? GREEN : i === passed ? BLUE : INK));
      previousProgress = passed;
    }
    s.boxes.forEach(({ x, y, z, q }, i) => {
      crates[i].position.set(x,z,-y);
      crates[i].quaternion.copy(rotation).multiply(tmp.fromArray(q)).multiply(unrotate);
    });
    steering = T.MathUtils.damp(steering, turn, 8, dt);
    robot.pose({
      l_hip_joint: s.hip, r_hip_joint: s.hip,
      l_wheel_joint: s.leftWheel - s.hip - s.pitch, r_wheel_joint: s.rightWheel - s.hip - s.pitch,
      head_pan_joint: steering * 0.48, head_tilt_joint: s.pitch * 0.5,
    });
    // Rebase the URDF at the axle, keeping both tyre contact patches on the
    // ground through the full four-bar linkage stroke and body tilt.
    if (s.hip !== lastHip) {
      robot.link.r_wheel.getWorldPosition(wheelCenter);
      robot.root.worldToLocal(wheelCenter);
      robot.root.position.set(-wheelCenter.x, -wheelCenter.z, 0);
      lastHip = s.hip;
    }
    axle.position.set(s.x, model.wheel_radius, -s.y);
    axle.rotation.y = s.yaw;
    body.rotation.z = -s.pitch;
    if (!orbit && (Math.abs(s.speed) > 0.04 || turn)) {
      azimuth = T.MathUtils.damp(azimuth, 0, 3.6, dt);
      elevation = T.MathUtils.damp(elevation, 0.47, 3.6, dt);
    }
    const bearing = s.yaw + azimuth * (orbit ? 1 : viewAngle());
    const radius = range * Math.cos(elevation);
    const aim = pos(s.x + 0.21 * Math.cos(bearing), s.y + 0.21 * Math.sin(bearing), 0.15);
    camera.position.copy(aim).add(pos(-radius * Math.cos(bearing), -radius * Math.sin(bearing), range * Math.sin(elevation)));
    camera.lookAt(aim);
    // A tall marker between the axle and follow camera obscures the controls
    // and model. Leave its base in place so that the obstacle is still visible.
    for (const {post, x, y} of posts) {
      const dx = s.x - x, dy = s.y - y;
      const behind = dx * Math.cos(bearing) + dy * Math.sin(bearing);
      const side = dx * Math.sin(bearing) - dy * Math.cos(bearing);
      post.visible = behind < 0.02 || behind > radius || Math.abs(side) > 0.23 + behind;
    }
    renderer.render(scene, camera);
  }
  return {
    draw, center,
    drag(dx,dy) {
      if (!orbit) azimuth *= viewAngle();
      orbit = true;
      azimuth += dx * 0.007;
      elevation = clamp(elevation + dy * 0.006, 0.16, 1.39);
    },
    zoom(delta) { range = clamp(range * Math.exp(delta * 0.001), 0.81, 3.35); },
  };
}
