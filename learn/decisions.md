# The course: decisions and lineage

What the course agreed and rejected, and why, and where it came from. Moved out of
`curriculum-tree.md` on 2026-12-05 so the map a learning session reads stays short. A row is
added here when the course agrees something; the tree names the decision by its number.

## Lineage
- Previous version: astropix as a decision engine (this repo up to commit `36d7a43`, 2026-10-06).
  Harvest: `docs/harvest.md`, deleted on 2026-12-05 once its lineage and learned lines
  were in the tree; it is in git history up to commit `bf8d266`.
- Old goal: pick the best capture settings from measured evidence; done means the model passes
  a ranking test.
- New goal: understand the path from incoming photon to final image -- my sky, my rig, my
  software -- well enough to reason out why a setting or a processing step makes sense.
- What changed, and why: the machine passed the test, not Denis. "At some point along the way,
  I gave up on understanding and let you drive it until mission completion." After that he shot
  and processed by recipe. The image is the means; "shaping a better me" is the end.
  Processing, ruled out before, is now in.

## Dropped
- Old-archive index: a validation aid, not something to understand.
- Record and rules, as a subject: governance scaffolding. A single rule comes back only as a
  `learned:` line where a lesson needs it.
- The ranking test as the definition of done: it was passed by the machine.
- A better answer: gain 50 stays. The aim is to know why, not to improve it.

## Decisions
| # | Node | Decision | Rejected | Why | By | Capacity |
|---|------|----------|----------|-----|----|----------|
| 1 | Root | New tree, in this same folder. The old results are the lab. | Reopening one branch of the old project; a new folder. | The goal changed at the root, and the old work is the lesson material. | Denis | normal |
| 2 | Root | A part is in Denis's head when he predicts before he looks inside each lesson, and passes a short test written by Claude at the end of the part. | The old definition of done (the model passes a ranking test); prediction alone. | Last time the machine did the predicting. | Denis | normal |
| 3 | Root | No new nights and no new library code, unless a lesson cannot work without it. The product is course notes. | More measuring; more tooling. | The two projects before astropix were courses and died when the code outgrew one head. Notes without code avoid that. | Denis | normal |
| 4 | Root | Claude writes each lesson. Denis closes it with three to five lines in his own words, which Claude checks. | Claude writes all the notes. | Notes he writes stay in his head; notes Claude writes would be another recipe. | Denis | normal |
| 5 | Root | Optics, image scale, seeing and sampling are in, as the scope half of part 2. | Leaving them out (first draft); hanging them on Noise basics (Denis's first idea). | They are needed for the blown-stars question and a whole picture. Noise basics has not landed yet and should stay small; the scope comes before the camera on the photon's path. | Denis, on Claude's proposal | normal |
| 6 | Root | `MISSION.md` is replaced by a short new mission (goal, the three-part done rule, pace, what we do not do). The old one is kept whole as `docs/old-mission.md`. The parts are listed only in this tree. | Leaving the old mission in place; a full rewrite of `CLAUDE.md` at the same time. | Every session reads the mission first, and the old one would start Claude driving again. Rewriting the rulebook now would be Claude driving on a document Denis cannot yet judge. | Denis, on Claude's proposal | normal |
| 7 | Root | Ideas are the spine of the course. Denis's own frames are the lab. `results/` is the answer key a guess is checked against. | `results/` as the cornerstone (Claude's loose first wording, "the measurements are the lab"). | A course built around 42 result files becomes a tour of the old machinery, which is what Denis got lost in. Looking at his own frames teaches more than a table. | Denis, on Claude's proposal | normal |
| 8 | Root | `CLAUDE.md` gets four small patches: the boot order reads this tree; the section about Denis says go slow and do not run ahead; the measuring rules are marked frozen, not repealed; `docs/` is named in the document list and the layout. Every physics rule stays word for word. | A full rewrite of the rulebook. | A fresh session must not read the old habits. Each physics rule is revisited by Denis when the lesson that covers it is done. | Denis, on Claude's proposal | normal |
| 9 | 1. Noise basics | Three small lessons: what noise is, why averaging helps, how to measure it. | Adapting all twelve sections of notebook `00`; covering where the noise comes from here. | The part must stay small because it has not landed yet. The sources of noise belong to the camera and the exposure, later on the photon's path. | Denis, on Claude's proposal | low |
| 10 | 1. Noise basics | A lesson is a small notebook: Denis guesses first, then a cell shows the answer from his own frames, and his closing lines go in the last cell. It uses only code that already exists. On trial for lesson 1.1; then Denis judges. | Plain written notes with no code. | "Guess, then look" needs something to look at. Notes alone would be Claude telling the answer. | Denis, on Claude's proposal | low |
| 11 | Root | The rule "every notebook has a purpose, agreed before it is created" is deleted from `CLAUDE.md`. The old numbered notebooks keep their opening lines. | Keeping it; swapping it for one line, "a notebook exists only for a leaf agreed in the course tree" (Claude's pick). | It belonged to the previous iteration, where it guarded against artifacts made without a known purpose. The new mission and the top-down tree make it unneeded. | Denis | low |
| 12 | Root | Lesson notebooks live in their own folder, `lessons/`, at the top of the repo. `CLAUDE.md`'s layout list names it. | Keeping them in `notebooks/`, beside the old numbered ones (where Claude first put lesson 1.1). | Denis's call; he gave no reason. Claude's reading, not his words: it keeps the course apart from the 37 notebooks of the old project. | Denis | low |
| 13 | Root | The test that committed notebooks carry no outputs (`tests/test_record.py`) also looks in `lessons/`. | Leaving `lessons/` unchecked. | The stripped-outputs rule is still live, and the test only looked in `notebooks/`. Denis's guesses and notes are markdown, so stripping loses none of them. | Denis, on Claude's proposal | low |
| 14 | 1. Noise basics | The notebook form of a lesson stays, after the trial of decision 10. `CLAUDE.md` now states it, in place of the line that said the form was not settled. | Changing the form after lesson 1.1. | Denis did lesson 1.1 in it and called it "overall great lesson": he saw that noise is the spread "this clearly" for the first time. | Denis | low |
| 15 | Root | A lesson starts on the simplest frames that show its idea alone, and bias frames come first. Complications (light, exposure time, the sky) are added one at a time in later lessons. | Starting an idea on lights or darks, where several things vary at once. | Denis, after lesson 1.1: "great idea btw just to start with bias to eliminate further complexities - let's continue with this approach going forward." | Denis | low |
| 16 | 1.3 How to measure it | Step 4 shows the fixed pattern by averaging 400 bias frames: averaging cuts the noise 20 times (lesson 1.2), so what stays different across the averaged frame is the pattern. | Staying on one bias frame (the pattern stays an idea, a rule stated but not shown); adding one dark frame (Claude's first pick; brings in exposure time against decision 15). | Stays on bias, reuses lesson 1.2's frames and idea, and still shows something. To be checked headless before the lesson goes to Denis. | Denis, on Claude's proposal | normal |
| 17 | 1.3 How to measure it | The lesson stops at "subtract two frames, divide by root 2". | Including clipping, binning and the plane fit of `stats.diff_sigma`. | They are refinements; they wait for part 4. | Denis, on Claude's proposal | normal |
| 18 | 1.3 How to measure it | Revises 16: step 4 splits the 400 bias frames into two averages of 200 and shows them side by side. Denis guesses whether they will look alike; the same dots in both is what "fixed" means. The ratio to leftover noise (1.76 times) sits beside them as the number. | The ratio alone, as 16 planned (true but faint: half the contrast predicted); adding one dark frame (exposure time, against decision 15; unchecked). | The headless check found the pattern at 0.10 counts, not 0.22, but the two halves correlate at 0.51, so it shows in pictures better than in one number. Stays on bias and reuses lesson 1.2's frames. | Denis, on Claude's proposal | normal |
| 19 | Root | Initiatives run beside the course: one goal at a time, each stating its own questions, listed under *Initiatives*. Education stays in focus: guesses before a night, closing notes after it. Only an initiative may shoot new nights, each to a numbered protocol. It may change how a picture is exposed and processed, and bring gear it needs; the course keeps gain 50 and no new gear. `CLAUDE.md`'s frozen rules apply to its nights, and a measurement may name an initiative's question in place of an SNR term. Stars come first; narrowband may follow. | Running session 09 outside `MISSION.md` as written (the written rule and the practice would disagree); folding the star work into part 2 of the course (Claude's mention on 2026-12-02, not taken up); a mission section for a star project alone, with the Double Cluster in it (Claude's first draft, 2026-12-04; Denis: "double cluster is too small for the mission"). | Denis, 2026-12-04: "i hope the project will support me in my astrophotography development. we might start with stars to nail down sizes and color, move to narrowband at some point and do other crazy things" ... "education will definitely be aspect which should stay in focus" ... "double cluster is just one initiative to divide and conquer". | Denis, on Claude's draft | normal |
| 20 | Root | The repo takes three tracks, each in its own folder: the rig (`rig/`: gear, mount, guiding, focus, sky and software, with the camera's measurements), the course (`learn/`) and projects (`projects/`, numbered, each keeping its protocols, processing record, learnings and final picture). Initiatives become projects; mount, guiding, focus and new gear leave the course's not-in-scope for the rig track. `MISSION.md` merges into `CLAUDE.md`, rules are scoped by folder with one `CLAUDE.md` each, and this table and the lineage move out of the tree into this file. `DECISIONS.md` is closed and kept in `rig/`. | Claude's first layout: `rig/`, `learn/` and `projects/` beside the existing folders, `MISSION.md` kept, a project index file (Denis replaced it with his own folder-by-folder layout); keeping `DECISIONS.md` going as a log. | Denis, 2026-12-05: "astrophotography is a journey for me", across the rig, theory and projects "which i want to stay in repo to capture insights and learnings"; on `DECISIONS.md`, "not keen to track further decisions". | Denis, on Claude's plan | normal |

## Lessons done, in full

The leaves of lessons 1.1 and 1.2 as the tree held them when they were done, before the tree
kept only what each one taught.

    - [done | high | leaf] 1.1 What noise is: the same pixel shot many times gives many
      answers; the middle and the spread.
      - done when: Denis guessed before the cell ran, and his three to five closing lines are
        checked by Claude. Then he judges the notebook form (decision 10).
      - depends on: none
      - done 2026-11-12: `lessons/lesson_1_1_what_noise_is.ipynb`. Denis wrote all three guesses
        before running, and his closing notes; Claude checked them and they hold. His verdict:
        "overall great lesson". The text was amended the same day, after his question about
        read noise: Step 1 names bias frames, and the closing text says read noise is in every
        frame. He then rewrote the last line of his notes, and Claude checked it again.
      - learned: Denis read "the sensor sat in the dark" as dark frames. The words "bias frames"
        stood only in a code comment, so the middle turning out to be the pedestal surprised
        him, and his hot-pixel guess was aimed at darks. A lesson says in its text, not in a
        comment, what kind of frames it uses and what that means. (Denis: "let's try to be
        more explicit going forward".)
      - frames: the 20 bias frames notebook `00` uses (`coarse_g100_o015_000`-`019`, gain 100,
        offset 15, -10 C), read straight from `Z:\pix\_astro\astropix\data\session01\frames`.
        The NAS must be awake; on 2026-11-12 it was off at first.
    - [done | high | leaf] 1.2 Why averaging helps: spreads add as squares, so four frames
      halve the noise and do not quarter it.
      - done when: Denis guessed before the cell ran, and his three to five closing lines are
        checked by Claude.
      - depends on: 1.1
      - so far (2026-11-12): the notebook is written, `lessons/lesson_1_2_why_averaging_helps.ipynb`,
        and its code cells ran clean once, headless. Three guesses (average of 4, average of
        16, the sum of 4) and an empty notes cell.
      - so far (2026-11-14): Denis did it. Guesses, made first: half, quarter, less. All three
        right. His notes: averaging cuts the spread and costs frames; one frame's spread does not
        depend on how many frames there are; "the whole notion of noise of a noise" surprised him.
        **The gap:** he writes that he does not understand why it is exactly a square root. The
        lesson states that squares add and never shows why, so the gap is the lesson's, not his.
        His own guess at the reason (squaring turns plus and minus pushes the same way) is about
        how a spread is measured, not why the sum scatters less. Not done until that lands.
      - so far (2026-11-14, later): two steps added, on Denis's yes. Step 4 pairs the frames and
        splits (pa + pb)² into two squares and 2·pa·pb; he guesses what the last part averages
        to, and it comes out near zero (-0.45 against about 4, from 93 same-way and 107
        opposite-way pairs). Step 5 adds a frame to itself, so nothing cancels: spread 2.99,
        against 2.04 for the square-root rule. Both ran clean once, headless. Denis has not done
        them yet; then he adds a line to his notes on why a square root, and Claude checks it.
      - so far (2026-11-14, last): Denis did steps 4 and 5. Both guesses right, with the right
        reasons: step 4, "close to 0 because pa and pb go in both directions"; step 5, "plain
        adding", because the two copies "carry the same information". His notes line on the
        square root reads "because math works out i guess", which does not say what his guesses
        said. Claude's check: the idea landed in the guesses and not yet in the notes.
      - done 2026-11-14: Denis's call, with the notes line left as it is. Claude offered a
        rewrite of that one line and Denis chose "Call it done": the reason is in his own words
        in the step 4 and step 5 guesses. Carry it to the end-of-part test: "why a square root"
        is the question to ask there, without notes.
      - learned: a lesson that states a rule ("the squares add") without showing it does not
        land, even when every guess comes out right. Steps 4 and 5 showed it on his frames, and
        his guesses then gave the reason unprompted.
      - frames: 400 of the 450 bias frames `drift_g100_o015_0000`-`0449` in session 01 (gain
        100, offset 15, -10 C, about 15 minutes back to back), read from `Z:`. Same setting as
        lesson 1.1, so the same pixel carries over. Reading 400 frames takes about a minute.
