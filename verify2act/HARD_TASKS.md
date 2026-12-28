# Harder tasks H1-H4

Same blocks, bin and skills as the main evaluation. The goals of task1a, task2a, task2b and task3a are unchanged; the start
scenes are not: a block is in the way, so the obvious plan that solves the original task fails here.

| task | goal | what is in the way |
|---|---|---|
| h1 | Put the red block to the left of the blue block | green or yellow sits directly left of blue |
| h2 | Put the green block to the right of the yellow block | red or blue sits directly right of yellow |
| h3 | Stack the blue block on top of the yellow block | red or green already sits on yellow |
| h4 | Put the blue block and the yellow block into the bin | yellow sits on blue, so yellow must go first |

Run **h4 first, then h2**. Skip h3 and h1.

Layouts: `verify2act/hard_layouts/<H1|H2|H3|H4>/<id>.png` (a to-scale sheet) and `layouts.json`. L1-L10 are for the evaluation,
L11-L12 are spares. If a layout cannot be reached by the arm, replace it with the next spare **for every method** and note it.

## Before the first scene (bare table, no white sheet)

1. Everything is on `main`: `cd ~/echris/dofbot-controller && git pull`.
2. After every camera start, fix the exposure. The colour ranges hold at 50; at other values blocks go missing:

   ```bash
   rosservice call /camera/set_color_auto_exposure "data: false"
   rosservice call /camera/set_color_exposure "data: 50"
   ```
3. The layouts give positions in cm from the far and left edge of a US-Letter rectangle (21.6 cm wide, 27.9 cm deep). Lay a Letter
   sheet where its far corners appear at pixels (88, 71) and (501, 38) of the home-pose camera image, mark the two far corners and the
   left edge with tape, and take the sheet away (same marks as the Unveiler evaluation).
4. The plan server takes the camera pose from the arm's home pose, so the arm must be home when a plan is requested.

## 1. Check the skills first (no planner)

Keep a hand near the power switch: the arm has not been tried on these scenes.

```bash
# a. Can it take a block off a stack? Put red on yellow, then bin the red block. Try 5 times.
rostopic pub -1 /subtask_cmd std_msgs/String '{data: "{\"action\": \"pick_place\", \"color\": \"red\", \"held\": \"red\", \"target\": \"left_bin\"}"}'
# b. The usual stacking skill, on an empty yellow block
python3 verify2act/skill_test.py --top blue --base yellow --trials 5
# c. What does the direct plan really do on an H3 scene (red already on yellow)? Try 2-3 times and watch closely:
#    the held blue block may press into the red one.
python3 verify2act/skill_test.py --top blue --base yellow --trials 3
# d. H4 (yellow on blue): the wrong order starts by picking blue from under yellow. Try 2-3 times and watch closely.
rostopic pub -1 /subtask_cmd std_msgs/String '{data: "{\"action\": \"pick_place\", \"color\": \"blue\", \"held\": \"blue\", \"target\": \"left_bin\"}"}'
# e. H2 (set up H2-L1): the direct plan, green to the right of yellow with a block already there. Try 3 times on different layouts.
python3 verify2act/skill_test.py --top green --base yellow --relation right_of --trials 3
```

h4 and h3 need (a) to work in at least 4 of 5. h3 also needs (b), and the direct plan in (c) must fail. For h4, (d) must fail: if the
arm gets blue out and yellow can still be binned, the order does not matter on the real arm. h2 needs no
unstacking, but the direct plan in (e) must usually fail.

## 2. Start the plan server on the lab PC (regan)

```bash
cd ~/Projects/multi-object-manip/verify2act_hard
ral_revision/runs/robot_hard_server.sh ours          # or: rla | vlm | twin
```

The planner is Qwen3-VL-8B on csg1 through an SSH tunnel the script opens (`QWEN_HOST=csg2.cs.okstate.edu` for the other one).
Wait for `Ready: listening on /v2a/request`. One server runs one method; to switch, Ctrl-C and start the next.

## 3. Run

On the Jetson: roscore, the robot stack, `roslaunch rosbridge_server rosbridge_websocket.launch`, then

```bash
python3 verify2act/hard_session.py --method ours --task h4 --layouts 1 --dry_run    # plan only, the arm stays still
python3 verify2act/hard_session.py --method ours --task h4 --layouts 1-5
```

For each layout it prints the block positions, waits for Enter, runs one episode and asks whether the goal was
reached (on n also which steps failed, and a note).
`--method` must match the server: if not, or if the server has the wrong prompt or settings, it stops before moving a block.
Server errors do not count; run that layout again. Layouts already done are skipped, so it is safe to stop and restart.
Answer **y** only if the goal holds at the end and the other blocks were not knocked over.

Order, so that drift affects every method alike (all methods on layouts 1-5, then all on 6-10):

| layouts | method order |
|---|---|
| 1-5 | ours, vlm, rla, twin |
| 6-10 | twin, rla, vlm, ours |

## 4. Afterwards

Copy `verify2act/results/hard_*` to the research repo machine and run there:

```bash
MUJOCO_GL=egl python -m verify2act.twin.hard_real_sum --results <folder holding hard_*>
```

It gives success, planning failures vs execution failures, how often real2sim rebuilt the start scene, and paired tests.
