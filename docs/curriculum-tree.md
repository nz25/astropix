# astropix curriculum: photon to picture

## Lineage
- Previous version: astropix as a decision engine (this repo up to commit `36d7a43`, 2026-10-06).
  Harvest: `docs/harvest.md`.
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

## Retelling
astropix built a model that picks my capture settings. It passed its test, but I never
understood it. So the project is now a course for one student, me, following a photon from
the sky to the finished picture. Nothing new gets built: in each lesson I guess first, then
look at my own frames, and I write the closing notes myself. It starts with noise: three small
notebook lessons on what noise is, why averaging helps, and how to measure it.

## Next
Stopped at the gate of part 1, **Noise basics**, on 2026-11-12. Agreed at low capacity: three
lessons, and a lesson is a small notebook, on trial for lesson 1 (decisions 9 and 10).
**Lesson 1.1, "What noise is", is done** the same day: guesses made first, notes written and
checked. Denis keeps the notebook form (decision 14), and `CLAUDE.md` says so. **Lesson 1.2,
"Why averaging helps", is done** on 2026-11-14. His first notes showed the square root had
not landed, so steps 4 and 5 were added to show why the squares add; his guesses on them gave
the reason. On 2026-11-15 Denis took an early check on lessons 1.1 and 1.2, without notes:
7 of 7 right in idea, `lessons/test_1_1_and_1_2.md`. **Lesson 1.3 was agreed** on 2026-11-21
(decisions 16 and 17), its step 4 check came out at half the predicted contrast, and Denis
chose two half-averages side by side (decision 18). Next: write the lesson 1.3 notebook.
Denis stopped here for the day. Decisions 9 to 15 were all agreed at low capacity: when he
next works at normal or high, offer to go through them once. The rule that
a notebook's purpose is agreed first is deleted from `CLAUDE.md` (decision 11). Lesson notebooks
live in `lessons/` (decision 12). All of 2026-11-12 is committed on `master`, on Denis's
instruction, and not pushed.

**Initiatives run beside the course from 2026-12-04** (decision 19; `MISSION.md`, *Initiatives*;
the list is under *Initiatives* below). The first, stars, has its first night, session 09, planned
for 2026-12-05 (`protocols/09-double-cluster.md`). The course itself still stands at writing the
lesson 1.3 notebook.

## Tree
- [agreed] Root: Denis can follow a photon from the sky to the finished picture on his rig, and
  say at each step why a setting or a processing step makes sense, without notes.
  - not in scope: mount, guiding and focus (they appear only as "things that blur a star");
    new gear; a better answer than gain 50.
  - order: the parts follow the photon.
  - [agreed | high | ~1 level | adapt] 1. Noise basics: what noise is, why averaging helps, how
    to measure it. Three small lessons.
    - from: `notebooks/00_statistics.ipynb`
    - not in this part: where the noise comes from (light, the camera) -- that is parts 2 and 3.
      The rest of notebook `00` (robust averages, the number grid, tails, line fits) comes back
      only when a later lesson needs it.
    - done when: Denis passes a short test on the three lessons, written by Claude, without notes.
    - early check, 2026-11-15: a seven-question test on lessons 1.1 and 1.2, asked in chat one
      at a time, without notes. `lessons/test_1_1_and_1_2.md` holds his answers and the marks.
      7 of 7 right in idea; six complete. Question 6, "why a square root", had the core (pushes
      cancel, squares add) but missed why they cancel (independence; question 7 showed he has
      it) and the step from added squares to the root. This does not count as the part's test.
      Carry to the end-of-part test: ask that step again, from 4 x 1.44² to 1.44 / 2.
    - learned: starting from basics and descending only when Denis confirms he is ready was the
      promising path. It has not landed yet, so keep this part small. (harvest: Record and rules)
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
    - [agreed | high | leaf] 1.3 How to measure it: spread over time against spread
      across the frame; why two frames are subtracted.
      - about: 1.1 measured noise the slow way, one pixel over many frames, and real work
        rarely has that. One frame's spread across its pixels is cheap but mixes in the fixed
        differences between pixels. Subtracting two frames cancels everything they share (the
        fixed pattern, the black-level jump) and leaves the noise of two frames, so divide by
        root 2, straight from 1.2. It is how every noise number in `results/` was made, and
        how part 3 will measure noise on lights.
      - after it Denis can say: why one frame's spread is not its noise, why the difference of
        two frames is, and where the root 2 comes from.
      - steps: two spreads (1.425 over time, 1.427 across the frame); what moves the whole
        frame (means jump between 68.26 and 68.78); subtract two neighbours; the fixed pattern
        made visible by two averages of 200 bias frames each, side by side, with the ratio
        to leftover noise beside them as the number (decisions 16 and 18).
      - done when: Denis guessed before each answer cell ran, and his three to five closing
        lines are checked by Claude.
      - depends on: 1.1, 1.2
      - before Denis sees it: run step 4 headless once and check the averaged frame's spread
        across the pixels is clearly above its noise (expected about 0.22 against 0.07
        counts). If it is not, come back to decision 16 before the lesson goes to Denis.
      - checked 2026-11-21, headless, scratch script, G1 plane of `drift_g100_o015_0000`-`0399`
        (a 1024 x 1024 window, so the plane is 512 x 512): the averaged frame spreads 0.124
        across the pixels against 0.070 for noise alone, 1.76 times, about half the contrast
        predicted. The pattern left is 0.10 counts, not 0.22: the prediction used the
        full-frame ratio 1.011, and this window is quieter (1.417 against 1.403 here). The
        lesson's 64 x 64 square gives 1.67 times. The pattern is real: two averages of 200
        independent frames each correlate at 0.51, which is what a 0.10 pattern under 0.10 of
        leftover noise predicts, and a few pixels stand far out (99.9th percentile 1.34 counts
        above the median, about 19 times the leftover noise). Rows and columns barely move
        (0.008 and 0.033). Decision 16 went back to Denis with this, and he chose two
        half-averages side by side (decision 18).
      - [parked] Denis's question after lesson 1.1: "can you define read noise as the standard
        deviation of a bias frame?" The half that belongs here: the spread across the pixels
        of one frame is not the spread of one pixel over many frames. The first mixes in the
        fixed differences between pixels. On this sensor the two nearly agree at gain 100,
        offset 15 (1.427 across the frame, 1.425 over time, from `results/bias_sweep.csv`),
        which is a fact about the sensor and not the definition. The other half -- read
        noise is in every frame, a bias frame is only where it stands alone -- was added to
        the text of lesson 1.1 on 2026-11-12.
      - learned: the 20 frames of lesson 1.1 carry the black level that jumps between two
        states (whole-frame means near 68.26 and 68.78 counts). One pixel hides it. It will
        show the moment spread over time is set against spread across the frame.
  - [open | medium | ~3 levels | new + adapt] 2. The rig: scope and camera. Unknown: how much
    star-size evidence is already in the frames.
    - scope half (new): aperture, focal length, image scale, seeing and sampling, how big a
      star lands on the pixels.
    - camera half (adapt): how a photon becomes a number.
    - from: `notebooks/03`-`16`, `results/*_constants.json`, `vendor/asi585specs/`
    - learned: the camera hid things no spec sheet shows -- white balance baked into "raw", a
      black level that jumps between states, a ceiling set by the converter. (harvest: Camera
      bench)
    - [parked] "Why are my stars blown?" The course must let Denis answer this himself.
      Claude's unchecked guess: not the small sensor; partly the 55 mm aperture; mostly big
      pixels against small stars, and a stretch that lifts stars with the nebula.
  - [open | high | ~2 levels | adapt] 3. One exposure: what lands in a sub, signal against
    noise, when a longer sub helps.
    - from: the model section of `docs/old-mission.md`, `astropix/model.py`, `notebooks/17`-`18`,
      `23`-`24`
    - learned: when the model and the measurement disagreed, the measurement was wrong -- star
      wings inflated the noise estimate. (harvest: Sky model and its test)
  - [open | medium | ~2 levels | adapt] 4. A night of exposures: stacking, dithering, dead
    time, the trade against star colour. Unknown: the evidence is one field.
    - from: `notebooks/25`-`36`, `results/stack_*`, `pareto_*`, `cadence_*`
    - learned: dead time between subs picks the gain, not read noise. (harvest: The answer)
    - leans on part 2 for star size.
  - [open | low | ~3 levels | new] 5. Stack to picture: what each processing step does to the
    numbers. Unknown: only a recipe exists.
    - reference: `processing/README.md` (a recipe, followed without understanding)
    - leans on part 2 for star size.
    - [parked] the blown-stars question lands here too: the stretch.

## Initiatives
Beside the course (`MISSION.md`, *Initiatives*): one goal at a time. Each states its questions,
and each night's protocol names the ones it answers.

- [agreed | from 2026-12-04] **Stars:** nail down star size and colour, on this rig with the L-1.
  - Q1: how should a star be exposed, given how bright it is and what colour it is?
  - Q2: how close can these stars come to a reference picture of the Double Cluster
    (`data/download.png`, from an 80 mm with a mono camera) in size, colour and quality, and
    why does each gap close or stay open?
  - nights: session 09, the Double Cluster, planned for 2026-12-05
    (`protocols/09-double-cluster.md`).
  - leans on parts 2 (star size), 4 (sub length against star colour) and 5 (the stretch); it
    may reach the blown-stars question before the course does.
- [open] **Narrowband:** "at some point". Not scoped.
- Others: not known yet.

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

## Open questions
- `data/` on `C:` was empty on 2026-11-12, though `CLAUDE.md` says sessions 06 and 08 live
  there. Denis to say whether that is on purpose. Blocks nothing in part 1; it will matter for
  parts 3 to 5.
- How much star-size evidence the existing frames hold. Blocks the scope half of part 2.
- The physics rules in `CLAUDE.md` are untouched. Each is revisited (kept, reworded or
  dropped, by Denis) when the lesson that covers it is done. Blocks nothing.

## Handoff log
| Node | Depth at handoff | Confidence at handoff | Decisions made | Later changed by user |
|------|------------------|-----------------------|----------------|-----------------------|
