# Teach the pan–tilt pen in Studio

<h2 id="current-tutorials">Give both routes the same task</h2>

Ask each learner to build the same three-part pen mechanism twice, first by hand and then with Beitlab AI. Provide the same reference dimensions, paper coordinates and baseline controller. Treat the assistant's wording as context. Assess the saved project, model motion and recorded results. [Class exercise and rubric](../12-teaching.md).

<h2 id="read">Read a student's design</h2>

Use the teacher's project list to open the student's copy in read-only mode. Compare the manual and assisted versions at the same milestone. Inspect the built solids, timeline and generated joints. In the assisted project, read the proposal and the saved change to see which choices the learner accepted. [Review example](../README.md#review-an-ai-proposal).

<h2 id="progress">Check understanding and progress</h2>

| Ask the learner | Evidence to inspect |
| --- | --- |
| Which body moves when pan changes? What stays fixed? | CAD relationships and the built model in CAD with only pan displaced |
| What is different between the STEP and URDF imports? | The import report, proposed or declared joints and the zero pose |
| Why did the slower case miss the path? | The single changed response parameter and the two saved traces under the same test |
| How can a flat sheet stay in contact with a rotating pen? | The paper distance, extra reach at a square corner, and a method for checking spring preload |

Use **Class progress** for built-in lessons, attempts, grades and hints. A project version or screenshot can supplement a class submission. A screenshot alone cannot certify a run. Use **Hints only** when the applicable lesson should permit explanation while protecting the graded changes. [Illustrated assessment walkthrough](../12-teaching.md).

![The experiment comparison is one piece of evidence a learner can explain.](../assets/pan-tilt/current-experiment-compare.jpg)

<h2 id="boards">Boards and the pen fixture</h2>

Review the declared board, external servo supply, grounding, signal channels, centre calibration, stroke limits and stand before introducing motion. The tutorial intentionally leaves board pins and pulse endpoints for measurement on the real setup. [Physical setup and calibration](../11-hardware.md).

![The paper fixture worksheet records the centre, paper distance and pen setup.](../assets/pan-tilt/current-paper-fixture.jpg)

<h2 id="deploy">Real-robot deployment</h2>

Studio's deploy path requires a teacher, a checked board, robot mode, a passed evaluation for that design and current stand confirmation. Use the appropriate carrier inspection or the generated self-test for the custom configuration. Passing the course's component model tests does not qualify a robot for deploy. Browser flashing has separate prerequisites and a flash can cause motion at start-up. The course's physical pen is **not verified on hardware**.

<h2 id="data">Accounts and AI use</h2>

Give learners their own invited accounts and separate projects. Keep login details and personal information out of project prompts. Show learners where they can review changes before accepting them and how to continue manually if a spending attempt opens the credit-options dialog. [Getting started](getting-started.md#limits).
