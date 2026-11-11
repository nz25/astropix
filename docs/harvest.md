# Harvest: astropix as built

A record of the old project, agreed with Denis on 2026-11-11 (capacity: normal).
Not edited once the new tree starts.

Read for it: `MISSION.md`, `CLAUDE.md`, all 82 commits (2026-08-27 to 2026-10-06), the last
third of `DECISIONS.md`, `processing/README.md`. Tests: 151 pass under pytest.

## Goal as built

A measured model of this one camera under this sky that picks gain and sub length. It was
tested on real nights and passed its ranking test. Its answer for NGC 7000: gain 50, subs of
about 100-180 s, a dither after every frame.

**The machine passed the test; Denis did not.** The mission also asked for a model that can be
run in his head at the mount. That line was never tested, and by his own account it was not met.

## Not in scope, as built

- Making the picture. The mission ruled it out. An uncommitted `processing/` folder holds a
  PixInsight recipe written after the mission closed, followed as a recipe.
- Scheduling, optics, filters: named "phase 2", never started.
- Any other target or night: the answer rests on one field.

## Parts

Each part has two marks. **Verdict** says whether the machine works. **In Denis's head** is his
own answer.

- **Camera bench** -- measures the sensor's numbers: gain, read noise, black level, ceiling,
  dark current. Capture sessions 01-05 and 07.
  - verdict: worked
  - in Denis's head: no
  - learned: the camera hid things no spec sheet shows -- white balance baked into "raw", a
    black level that jumps between states, a ceiling set by the converter and not the well.
  - depth ~2 levels; confidence high (published constants, tests pass)
- **Sky model and its test** -- the noise and star-colour model, checked against real stacks,
  with PixInsight as referee. Capture session 06.
  - verdict: worked
  - in Denis's head: no
  - learned: when the model and the measurement disagreed, the measurement was wrong (star
    wings inflated the noise estimate).
  - depth ~2 levels; confidence high, but one night and one field
- **The answer** -- the trade-off curve between faint-signal SNR and star colour, and the
  dither-cadence test. Capture session 08.
  - verdict: partly
  - in Denis's head: no. He shot more nights with the recommended settings, as a recipe.
  - learned: dead time between subs picks the gain, not read noise.
  - depth ~1 level; confidence medium (one field; the mount's limit on long subs was never
    measured; stacking loss past 18 frames is open)
- **Old-archive index** -- 15,102 old frames, typed from their pixels.
  - verdict: unused (inferred from history)
  - in Denis's head: no, and not something he is after. "Just some archive to help with
    validation."
  - learned: it was meant to be the main test data, could not be trusted, and new nights were
    shot instead.
  - depth ~1 level; confidence medium
- **Record and rules** -- the rulebook, paired measure/explain notebooks, decision log, tests.
  - verdict: partly (inferred: the paperwork was rebuilt many times)
  - in Denis's head: no, and not something he is after. "Governance scaffolding", built so he
    could follow why things were done -- which he calls a symptom of being lost.
  - learned: one piece did point the right way. Notebook `00_statistics` started from basics
    and went slowly, descending only when he confirmed he was ready. He calls that the
    promising path. He has not yet internalised even that first step.
  - depth ~1 level; confidence low

## What changed (held here until the new tree has a Lineage section)

Stated by Denis on 2026-11-11; not objected to when read back.

- **Old goal:** pick the best capture settings from measured evidence. Done means the model
  passes a ranking test.
- **New goal:** understand the path from incoming photon to final image -- my sky, my rig, my
  software -- well enough to reason out why a setting or a processing step makes sense. The
  image is the means. "Shaping a better me" is the end.
- **What changed, and why:** "At some point along the way, I gave up on understanding and let
  you drive it until mission completion." After that he shot and processed by recipe. It was
  fun, but the knowledge is not his. Processing, ruled out before, is now in.

## Parked for the new tree

- The two projects before this one (`astro/`, `learn_astro/`) were built as courses and were
  retired because the code grew past what one head could hold. This one swung to a decision
  engine. The new goal swings back toward understanding. Settle what stops a third swing.
