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

2. Choose **Build manually**. Keep **beitlab CAD** in **Start from**, name the project `Pan–tilt pen — manual`, then choose **Create**.

   ![The New robot dialog shows beitlab CAD selected for the manual course project.](assets/pan-tilt/bc-new-project.jpg)

3. Open **CAD**. Look for **beitlab CAD** above the grid. The Model tools include **Sketch** and **Extrude**; the timeline below the grid records your operations in order.

   ![beitlab CAD shows the CAD tools, viewport and feature timeline.](assets/pan-tilt/bc-empty.jpg)

4. Open **Files** through the stage bar or **All tools**. Identify the project tree, editor, Change note and Save action; return to CAD.

   ![The Files tab shows the saved beitlab CAD source and its project commit action.](assets/pan-tilt/bc-files.jpg)

5. Return to **My robots** and repeat step 2 with **beitlab CAD** selected. Name this project `Pan–tilt pen — AI`. Open its chat and enter the brief below. Each copy has its own project history.

   ![The beitlab CAD project brief is ready in chat before sending.](assets/pan-tilt/bc-ai-brief.jpg)

## Repeat with Beitlab AI

In the AI project, paste the brief below into chat. Choose Learn for explanation
or Build for me for a complete proposed source. Sending is an explicit action.

> Help me build the Studio two-MG90S pan–tilt pen course in beitlab CAD. Read
> cad/bettercad.json and use cad_edit for timeline changes. Preserve a
> base → pan_yoke → pen_holder tree. The pen draws on upright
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
