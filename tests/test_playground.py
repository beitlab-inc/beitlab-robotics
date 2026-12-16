"""Exercise the playground directly from the landing site's local JS assets."""
import http.server
from pathlib import Path
import threading
import unittest

JS = Path(__file__).resolve().parents[1] / 'site/assets/js'


class Assets(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=JS, **kwargs)

    def log_message(self, *args):
        pass


class Playground(unittest.TestCase):
    def test_local_runtime(self):
        runtime = JS / 'vendor/mujoco'
        for filename in ('LICENSE', 'NOTICE', '4.0.0/mujoco.js'):
            self.assertTrue((runtime / filename).is_file(), filename)
        with (runtime / '4.0.0/mujoco.wasm').open('rb') as module:
            self.assertEqual(module.read(8), b'\0asm\x01\0\0\0')

    def test_drive_course(self):
        try:
            from playwright.sync_api import Error, sync_playwright
        except ImportError:
            self.skipTest('Install Playwright and Chromium for browser physics tests')
        with sync_playwright() as pw:
            try:
                browser = pw.chromium.launch()
            except Error as error:
                if "Executable doesn't exist" in str(error):
                    self.skipTest('Install Playwright Chromium for browser physics tests')
                raise
            with http.server.ThreadingHTTPServer(('127.0.0.1', 0), Assets) as server:
                threading.Thread(target=server.serve_forever, daemon=True).start()
                try:
                    for engine in ('MuJoCo', 'Simple'):
                        with self.subTest(engine=engine):
                            page = browser.new_page()
                            if engine == 'Simple':
                                page.route('**/*.wasm', lambda route: route.abort())
                            page.goto(f'http://127.0.0.1:{server.server_port}/')
                            page.evaluate(DRIVE, engine)
                            page.close()
                finally:
                    server.shutdown()
                    browser.close()


DRIVE = """async expected => {
    const { course, crossed } = await import('/play-course.js');
    const { createSimulation } = await import('/play-physics.js');
    const check = (ok, message) => { if (!ok) throw new Error(message); };
    const sim = await createSimulation(course), s = sim.state;
    check(s.engine === expected, 'Unexpected engine ' + s.engine);
    check(course.gates.length === 5, 'Expected five gates');
    const first = course.gates[0], y = first.y + first.width;
    check(!crossed(first, {x:first.x-1, y}, {x:first.x+1, y}), 'Miss counted as a crossing');

    // Steer toward each opening with the same normalized inputs as a player.
    for (const [i, gate] of course.gates.entries()) {
        let passed = false;
        for (let frame = 0; frame < 180; frame++) {
            const {x, y, yaw} = s;
            const angle = Math.atan2(gate.y - y, gate.x - x) - yaw;
            const error = Math.atan2(Math.sin(angle), Math.cos(angle));
            sim.step(1/30, Math.abs(error) < 1 ? 1 : 0, Math.max(-1, Math.min(1, 1.5 * error)));
            if (crossed(gate, {x, y}, s)) { passed = true; break; }
        }
        check(passed, 'Missed gate ' + (i + 1));
    }
    sim.reset();
    check(s.x === 0 && s.y === 0 && s.yaw === 0 && s.speed === 0, 'Pose after reset');
    for (let i = 0; i < 20; i++) sim.step(1/30, 0, 1, true);
    check(s.yaw > 1 && s.leftWheel < 0 && s.rightWheel > 0 && s.hip > 0.9, 'Turn and crouch');
    sim.reset();
    sim.push();
    for (let i = 0; i < 4; i++) sim.step(1/30);
    check(Math.abs(s.pitch) > 0.002 || s.x > 0.02, 'No push response');
    for (let i = 0; i < 75; i++) sim.step(1/30);
    check(Math.abs(s.pitch) < 0.01 && Math.abs(s.speed) < 0.01, 'Failed to recover');
    sim.dispose();

    const cargo = await createSimulation({
        walls: [{x:2, y:0, w:0.1, d:4, h:0.1}], boxes: [{x:0.9, y:0, w:0.19, d:0.19, h:0.19}]
    });
    check(cargo.state.engine === expected, "Unexpected cargo engine");
    for (let i = 0; i < 85; i++) cargo.step(1/30, 1);
    const box = cargo.state.boxes[0];
    check(box.x > 1.7 && box.x < 1.87 && cargo.state.x < 1.7, 'Crate contact at wall');
    cargo.reset();
    check(box.x === 0.9, 'Crate position after reset');
    cargo.dispose();
}"""
