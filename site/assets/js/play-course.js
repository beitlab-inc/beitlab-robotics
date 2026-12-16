// Metres in the robot frame. X points forward, Y left and Z up.
// The 3D scene, map, navigation and both physics paths use the same course.
const bounds = { xMin: -1.45, xMax: 6.55, yMin: -3, yMax: 3 };
const gates = [
  { x: 1.35, y: 0, yaw: 0, width: 1.26 },
  { x: 4.15, y: 1.42, yaw: 0.35, width: 1.42 },
  { x: 5.25, y: -0.97, yaw: -1.95, width: 1.45 },
  { x: 2, y: -1.65, yaw: Math.PI, width: 1.3 },
  { x: -0.55, y: -1.21, yaw: 2.55, width: 1.26 },
];
const walls = [];
function wall(x, y, w, d, h, kind = "barrier") {
  walls.push({ x, y, w, d, h, kind });
}
for (const x of [bounds.xMin, bounds.xMax]) wall(x, 0, 0.1, 6, 0.16, "rail");
for (const y of [bounds.yMin, bounds.yMax]) wall(2.55, y, 8, 0.1, 0.16, "rail");
wall(2.95, -0.28, 1.38, 0.16, 0.2);
wall(0.41, 1.67, 0.16, 1.25, 0.18);
wall(4.6, 0.31, 0.16, 0.64, 0.16);
wall(3.38, -2.54, 1.12, 0.14, 0.18);
wall(2.47, 2.42, 1.6, 0.14, 0.18);
for (const gate of gates) {
  for (const side of [-1, 1]) {
    const offset = side * (gate.width / 2 + 0.04);
    wall(gate.x - offset * Math.sin(gate.yaw), gate.y + offset * Math.cos(gate.yaw),
      0.08, 0.08, 0.52, "post");
  }
}
const boxes = [[1.96, 1.62], [2.2, 1.82], [3.66, -0.7], [1.35, -2.34], [5.79, 2.12],
  [5.82, 1.81], [5.39, -2.29], [0.86, -0.94], [-0.7, 1.16]]
  .map(([x, y]) => ({ x, y, w: 0.19, d: 0.19, h: 0.19, kind: "crate" }));
export const course = { gates, bounds, walls, boxes };

// A gate is crossed only through the opening. Test the line segment between
// samples, so one slow frame cannot skip a narrow gate. Either direction counts.
export function crossed(gate, a, b) {
  const u = Math.cos(gate.yaw), v = Math.sin(gate.yaw);
  const ax = a.x - gate.x, ay = a.y - gate.y;
  const from = ax * u + ay * v, to = (b.x - gate.x) * u + (b.y - gate.y) * v;
  if ((from < 0) === (to < 0)) return false;
  const t = from / (from - to);
  const lateral = (ay + (b.y - a.y) * t) * u - (ax + (b.x - a.x) * t) * v;
  return Math.abs(lateral) < gate.width / 2;
}
