# astropix curriculum: photon to picture

What the course agreed and rejected, and why, and where it came from, are in `decisions.md`.
The tree names a decision by its number.

## Retelling
astropix built a model that picks my capture settings. It passed its test, but I never
understood it. So the project now holds a course for one student, me, following a photon from
the sky to the finished picture. Nothing new gets built: in each lesson I guess first, then
look at my own frames, and I write the closing notes myself. It starts with noise: three small
notebook lessons on what noise is, why averaging helps, and how to measure it.

## Next
The course stands at writing the lesson 1.3 notebook: agreed on 2026-11-21 (decisions 16 and
17), its step 4 checked headless, and two half-averages chosen to show the fixed pattern
(decision 18). Lessons 1.1 and 1.2 are done; an early check on both, without notes, came out
7 of 7 right in idea (`learn/test_1_1_and_1_2.md`). Decisions 9 to 15 were all agreed at low
capacity: when Denis next works at normal or high, offer to go through them once. Since
2026-12-05 the course is one of three tracks: the stars work is a project
(`projects/003_double_cluster/`), and mount, guiding and focus belong to the rig (decision 20).

## Tree
- [agreed] Root: Denis can follow a photon from the sky to the finished picture on his rig, and
  say at each step why a setting or a processing step makes sense, without notes.
  - not in scope: mount, guiding, focus and new gear, which belong to the rig track (`rig/`);
    here they appear only as "things that blur a star". A better answer than gain 50.
  - order: the parts follow the photon.
  - [agreed | high | ~1 level | adapt] 1. Noise basics: what noise is, why averaging helps, how
    to measure it. Three small lessons.
    - from: `rig/notebooks/00_statistics.ipynb`
    - not in this part: where the noise comes from (light, the camera) -- that is parts 2 and 3.
      The rest of notebook `00` (robust averages, the number grid, tails, line fits) comes back
      only when a later lesson needs it.
    - done when: Denis passes a short test on the three lessons, written by Claude, without notes.
    - early check, 2026-11-15: a seven-question test on lessons 1.1 and 1.2, asked in chat one
      at a time, without notes. `learn/test_1_1_and_1_2.md` holds his answers and the marks.
      7 of 7 right in idea; six complete. Question 6, "why a square root", had the core (pushes
      cancel, squares add) but missed why they cancel (independence; question 7 showed he has
      it) and the step from added squares to the root. This does not count as the part's test.
      Carry to the end-of-part test: ask that step again, from 4 x 1.44² to 1.44 / 2.
    - learned: starting from basics and descending only when Denis confirms he is ready was the
      promising path. It has not landed yet, so keep this part small. (harvest: Record and rules)
    - [done | high | leaf] 1.1 What noise is: the same pixel shot many times gives many
      answers; the middle and the spread.
      - done 2026-11-12: `learn/lesson_1_1_what_noise_is.ipynb`. Guesses made first, notes
        written and checked; Denis: "overall great lesson". The full record is in `decisions.md`.
      - learned: a lesson says in its text, not in a comment, what kind of frames it uses and
        what that means. Denis read "the sensor sat in the dark" as dark frames. It is a rule
        in `learn/CLAUDE.md` now.
      - frames: the 20 bias frames notebook `00` uses (`coarse_g100_o015_000`-`019`, gain 100,
        offset 15, -10 C), read straight from `Z:\pix\_astro\astropix\data\session01\frames`.
        The NAS must be awake; on 2026-11-12 it was off at first.
    - [done | high | leaf] 1.2 Why averaging helps: spreads add as squares, so four frames
      halve the noise and do not quarter it.
      - done 2026-11-14: `learn/lesson_1_2_why_averaging_helps.ipynb`. All guesses right. Steps
        4 and 5 were added when his first notes showed the square root had not landed, and his
        guesses on them gave the reason. Carry "why a square root" to the end-of-part test,
        without notes. The full record is in `decisions.md`.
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
        root 2, straight from 1.2. It is how every noise number in `rig/results/` was made, and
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
        offset 15 (1.427 across the frame, 1.425 over time, from `rig/results/bias_sweep.csv`),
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
    - from: `rig/notebooks/03`-`16`, `rig/results/*_constants.json`, `rig/vendor/asi585specs/`
    - learned: the camera hid things no spec sheet shows -- white balance baked into "raw", a
      black level that jumps between states, a ceiling set by the converter. (harvest: Camera
      bench)
    - [parked] "Why are my stars blown?" The course must let Denis answer this himself.
      Claude's unchecked guess: not the small sensor; partly the 55 mm aperture; mostly big
      pixels against small stars, and a stretch that lifts stars with the nebula.
  - [open | high | ~2 levels | adapt] 3. One exposure: what lands in a sub, signal against
    noise, when a longer sub helps.
    - from: the model section of `rig/old-mission.md`, `lib/astropix/model.py`,
      `rig/notebooks/17`-`18`, `23`-`24`
    - learned: when the model and the measurement disagreed, the measurement was wrong -- star
      wings inflated the noise estimate. (harvest: Sky model and its test)
  - [open | medium | ~2 levels | adapt] 4. A night of exposures: stacking, dithering, dead
    time, the trade against star colour. Unknown: the evidence is one field.
    - from: `rig/notebooks/25`-`36`, `rig/results/stack_*`, `pareto_*`, `cadence_*`
    - learned: dead time between subs picks the gain, not read noise. (harvest: The answer)
    - leans on part 2 for star size.
  - [open | low | ~3 levels | new] 5. Stack to picture: what each processing step does to the
    numbers. Unknown: only a recipe exists.
    - reference: `projects/001_ngc7000/processing.md` (a recipe, followed without
      understanding), and M33's run of it, `projects/002_m33/processing.md`
    - leans on part 2 for star size.
    - [parked] the blown-stars question lands here too: the stretch.

## Open questions
- How much star-size evidence the existing frames hold. Blocks the scope half of part 2.
- The physics rules in the CLAUDE.md files are untouched. Each is revisited (kept, reworded or
  dropped, by Denis) when the lesson that covers it is done. Blocks nothing.

## Handoff log
| Node | Depth at handoff | Confidence at handoff | Decisions made | Later changed by user |
|------|------------------|-----------------------|----------------|-----------------------|
