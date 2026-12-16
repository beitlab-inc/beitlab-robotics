// Public, reduced-order playground model. X is forward, Y left, Z up.
// The browser drives a planar axle and an inverted pendulum. The articulated
// hips follow the rendered pose and are outside the dynamics model.
const RADIUS = 0.0424191, HALF_TRACK = 0.098, BUMPER = 0.118;
const STEP = 1 / 240, PUSH_PERIOD = 0.5, PUSH_DURATION = 0.075;
const clamp = (n, limit) => Math.max(-limit, Math.min(n, limit));
const approach = (value, target, rate) => value + clamp(target - value, rate * STEP);

// Keep the visual state independent of the simulation engine. This also keeps
// the wheel angles continuous across turns instead of deriving them from yaw.
function simulation(world, engine) {
  const state = { engine: engine.name, boxes: world.boxes.map(() => ({ q: [0, 0, 0, 1] })) };
  let carry, pushTime;
  function reset() {
    carry = pushTime = 0;
    Object.assign(state, {
      x: 0, y: 0, yaw: 0, pitch: 0, speed: 0, hip: 24 * Math.PI / 180,
      leftWheel: 0, rightWheel: 0, fallen: false,
    });
    world.boxes.forEach(({ x, y, h }, i) => {
      Object.assign(state.boxes[i], { x, y, z: h / 2, q: [0, 0, 0, 1] });
    });
    engine.reset();
  }
  function step(dt, drive = 0, turn = 0, crouch = false) {
    carry += Math.min(dt, 0.1);
    while (carry >= STEP) {
      const { x, y, yaw } = state;
      state.hip = approach(state.hip, (crouch ? 54 : 24) * Math.PI / 180, 1.5);
      engine.tick(state, clamp(drive, 1) * 0.85, clamp(turn, 1) * 2.25, pushTime > PUSH_PERIOD - PUSH_DURATION);
      const angle = (yaw + state.yaw) / 2;
      const travel = (state.x - x) * Math.cos(angle) + (state.y - y) * Math.sin(angle);
      const offset = (state.yaw - yaw) * HALF_TRACK;
      state.leftWheel += (travel - offset) / RADIUS;
      state.rightWheel += (travel + offset) / RADIUS;
      pushTime = Math.max(0, pushTime - STEP);
      carry -= STEP;
    }
  }
  reset();
  // Keep repeated key events from turning a brief nudge into a continuous load.
  function push() { if (pushTime === 0) pushTime = PUSH_PERIOD; }
  return { state, step, reset, push, dispose: engine.dispose };
}

// A local fallback for browsers with WebAssembly disabled. Project overlapping
// shapes apart, allowing the robot to push boxes up to (but not through) walls.
export function createSimple(world) {
  let yawRate, pitchRate;
  function constrainBox(box, shape, obstacle, obstacleShape) {
    const dx = box.x - obstacle.x, dy = box.y - obstacle.y;
    const mx = (shape.w + obstacleShape.w) / 2 - Math.abs(dx);
    const my = (shape.d + obstacleShape.d) / 2 - Math.abs(dy);
    if (mx <= 0 || my <= 0) return;
    if (mx < my) box.x += (dx < 0 ? -mx : mx);
    else box.y += (dy < 0 ? -my : my);
  }
  function contact(robot, b, shape, canMove = false) {
    const x = robot.x - b.x, y = robot.y - b.y;
    const dx = x - clamp(x, shape.w / 2), dy = y - clamp(y, shape.d / 2);
    const distance = Math.hypot(dx, dy);
    if (distance >= BUMPER || distance === 0) return;
    const shift = (BUMPER - distance) / distance;
    const bx = b.x, by = b.y;
    if (canMove) {
      b.x -= dx * shift;
      b.y -= dy * shift;
      for (const wall of world.walls) constrainBox(b, shape, wall, wall);
      robot.boxes.forEach((other, i) => {
        if (other !== b) constrainBox(b, shape, other, world.boxes[i]);
      });
    }
    robot.x += dx * shift + (b.x - bx);
    robot.y += dy * shift + (b.y - by);
  }
  return simulation(world, {
    name: 'Simple',
    reset() { yawRate = pitchRate = 0; },
    dispose() {},
    tick(s, target, turn, push) {
      yawRate = approach(yawRate, turn, 14);
      s.yaw += yawRate * STEP;
      const { x, y } = s;
      const c = Math.cos(s.yaw), sn = Math.sin(s.yaw);
      const speed = approach(s.speed, target, push ? 4 : 1.3) + (push ? 7 * STEP : 0);
      s.x += speed * c * STEP;
      s.y += speed * sn * STEP;
      s.boxes.forEach((b, i) => contact(s, b, world.boxes[i], true));
      for (const wall of world.walls) contact(s, wall, wall);
      s.speed = ((s.x - x) * c + (s.y - y) * sn) / STEP;
      const lean = clamp((target - s.speed) * 0.4, 0.17);
      pitchRate += ((lean - s.pitch) * 150 - 18 * pitchRate + (push ? 52 : 0)) * STEP;
      s.pitch += pitchRate * STEP;
    },
  });
}

// A planar axle with a pitch hinge. The wheel contact patch is modeled by
// traction forces and yaw torque. The collision envelope keeps wheels and
// moving links clear of obstacles. Loose cargo has six degrees of freedom.
function scene({ walls, boxes }) {
  const box = ({ w, d, h }) => 'size="' + [w / 2, d / 2, h / 2].join(' ') + '"';
  const at = ({ x, y, h }) => 'pos="' + [x, y, h / 2].join(' ') + '"';
  return `<mujoco>
    <option timestep="${STEP}" iterations="12" integrator="implicitfast"/>
    <default><geom friction="0.55 0.004 0.0001" solref="0.009 1"/></default>
    <worldbody>
      <geom type="plane" size="0 0 0.1" contype="0" conaffinity="1"/>
      ${walls.map(w => `<geom type="box" ${box(w)} ${at(w)}/>`).join('')}
      <body pos="0 0 ${RADIUS}">
        <joint type="slide" axis="1 0 0"/>
        <joint type="slide" axis="0 1 0"/>
        <joint type="hinge" axis="0 0 1"/>
        <inertial pos="0 0 0" mass="0.2" diaginertia="0.002 0.001 0.002"/>
        <geom type="sphere" size="${BUMPER}" pos="0 0 0.035" contype="2"
              priority="1" friction="0.08 0.0002 0.00001"/>
        <body>
          <joint type="hinge" axis="0 1 0"/>
          <inertial pos="0 0 0.16" mass="1" diaginertia="0.012 0.0124 0.006"/>
        </body>
      </body>
      ${boxes.map(b => `<body ${at(b)}><freejoint/>
        <geom type="box" mass="0.09" ${box(b)}/></body>`).join('')}
    </worldbody>
  </mujoco>`;
}

function dynamics(mj, world) {
  const vfs = new mj.MjVFS();
  let spec, model;
  try {
    spec = mj.parseXMLString(scene(world), vfs);
    model = mj.mj_compile(spec, vfs);
  } finally {
    spec?.delete();
    vfs.delete();
  }
  const data = new mj.MjData(model);
  let speedRef, contactTime;
  return simulation(world, {
    name: 'MuJoCo',
    dispose() { data.delete(); model.delete(); },
    reset() {
      mj.mj_resetData(model, data);
      speedRef = contactTime = 0;
    },
    tick(s, target, turn, push) {
      const p = data.qpos, v = data.qvel, f = data.qfrc_applied;
      const c = Math.cos(p[2]), sn = Math.sin(p[2]);
      const forward = v[0] * c + v[1] * sn;
      const lateral = -v[0] * sn + v[1] * c;
      const hit = Math.hypot(data.qfrc_constraint[0], data.qfrc_constraint[1]) > 0.1;
      if (hit || Math.abs(p[3]) > 0.3) contactTime = 0.18;
      else contactTime -= STEP;

      let force, torque;
      if (contactTime > 0) {
        // A blocked wheel cannot catch a forward fall. Provide a compliant
        // virtual support at the hinge until the load on the bumper clears.
        speedRef = forward;
        force = clamp((target - forward) * 7, 2.9);
        torque = -10 * p[3] - v[3] + 0.2 * force;
      } else {
        // State feedback around vertical, with poles near -5, -12, -28 /s.
        // Traction applies an equal reaction torque to the body at the axle.
        speedRef = approach(speedRef, target, 1.7);
        force = clamp(21.4 * (forward - speedRef) + 59.76 * p[3] + 8.81 * v[3], 8);
        torque = -RADIUS * force;
      }
      const side = clamp(-55 * lateral + 1.2 * forward * v[2], 7);
      f[0] = force * c - side * sn;
      f[1] = force * sn + side * c;
      f[2] = clamp(0.2 * (turn - v[2]), 0.22);
      f[3] = torque + (push ? 0.58 : 0);
      mj.mj_step(model, data);
      s.x = p[0]; s.y = p[1]; s.yaw = p[2]; s.pitch = p[3];
      s.speed = v[0] * Math.cos(p[2]) + v[1] * Math.sin(p[2]);
      for (let i = 0; i < s.boxes.length; i++) {
        const b = s.boxes[i], j = 4 + 7 * i;
        b.x = p[j]; b.y = p[j + 1]; b.z = p[j + 2];
        b.q[0] = p[j + 4]; b.q[1] = p[j + 5]; b.q[2] = p[j + 6]; b.q[3] = p[j + 3];
      }
    },
  });
}

let runtime;
export async function createSimulation(world) {
  try {
    runtime ??= import('./vendor/mujoco/4.0.0/mujoco.js').then(m => m.default());
    return dynamics(await runtime, world);
  } catch (error) {
    console.warn('MuJoCo unavailable. Using simplified motion.', error);
    return createSimple(world);
  }
}
