# 1. Start two pan–tilt pen projects

**Goal:** make two private copies of the same brief and find the tools you will
use. You can finish the complete software course with no AI messages and no
physical hardware connected.

## State what we are building

Two positional MG90S servos steer a pen towards upright paper. Pan turns around
a vertical axis; tilt raises/lowers its direction. A passive axial slide keeps
the tip against the paper. There is no third motor for pen lifting. We draw one
continuous closed shape at a time and lift the pen manually between strokes.
The Studio baseline contains three authored parts and two revolute joints.

## Do it yourself
1. Sign in at the Studio address in your invitation. On **My robots**, identify the idea box and **Build manually**. Typing in the idea box does not send an AI request.

   ![My robots offers manual authoring without an AI request.](assets/pan-tilt/home.jpg)

2. Choose **Build manually**, name the project `Pan–tilt pen — manual`, and choose **Create**.

   ![The new private project has an explicit manual-route name.](assets/pan-tilt/new-project.jpg)

3. Read the empty **Part workshop**. Parts hold solid features; Joints connect different moving bodies. Nothing has been built yet.

   ![Parts and Joints are separate concepts in the workshop.](assets/pan-tilt/workspace.jpg)

4. Open **Files** through the stage bar or **All tools**. Identify the project tree, editor, Change note and Save action; return to CAD.

   ![Files exposes the saved project sources and explicit commit action.](assets/pan-tilt/files-start.jpg)

5. Return to My robots and create `Pan–tilt pen — AI` as another blank private project. Keep this project separate even if you will initially work without an AI allowance.

   ![A second private project gives the AI route its own history.](assets/pan-tilt/ai-project.jpg)

## Repeat with Beitlab AI

In the AI project, paste the brief below into chat. Choose Learn for explanation
or Build for me for a complete proposed source. Sending is an explicit action.

> Help me build the Studio two-MG90S pan–tilt pen course. Use the supplied exact
> feature source and a base → pan_yoke → pen_holder tree. The pen draws on upright
> paper with a passive axial spring holder and manual pen lift. Do not assume a
> board, invent physical feedback or claim that the teaching bracket is qualified.
> Explain one stage at a time. Propose edits for my review before saving them.

Do not apply a large unrelated project replacement. Each later lesson provides
a narrower brief. The same acceptance checklist applies with and without AI.

## If AI usage is exhausted

Each refused AI-spending attempt opens the credit-options modal again. You may
open credit options or choose Continue manually. The refused message is retained.
The local Paddle sandbox uses test purchases; those test credits cannot pay for
AI usage. A teacher/account owner may need to review an account budget.

![The AI allowance dialog explains credit options and keeps manual work available](assets/ai-credit-limit.png)

## Check your result

You have two private, differently named projects and can reopen each from My robots.
No sketch or servo motion is implied by creating a project.

Next: [design the three parts](02-cad.md).
