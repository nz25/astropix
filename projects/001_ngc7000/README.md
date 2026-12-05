# 001 — NGC 7000, the North America Nebula

**Status: done.** Shot in sessions 06 and 08, processed from session 08's frames. The picture is
`ngc7000.jpg`.

The first project, from before there were projects: the camera's first target on the sky, and
the first picture processed to a written recipe.

## Nights

| session | when | what | protocol |
|---|---|---|---|
| 06 | September 2026 | the sky terms, and the first pair the model was asked to rank; ran at −20 °C against the protocol's −10 °C | `rig/protocols/06-sky-pair.md` |
| 08 | 2026-10-05 | dithering every fourth frame: 150 × 120 s, gain 50, offset 15, −10 °C. The picture's frames | `rig/protocols/08-dither-cadence.md` |

Both sessions are archived at `Z:\pix\_astro\astropix\data\`. Session 08's saved processing files
are in `session08\processing\`, and `ngc7000.jpg` is its `post\06_final.jpg`.

## Processing

`processing.md` is the PixInsight recipe written while processing session 08: each step with
what to do, why, what to check, and what happened on session 08. Later projects start from it.

## What it taught

- **MaskedStretch, not a plain stretch, for stars** (*8e*). On the brightest 30 stars the core's
  share of the star fell from 37% to 20%, and peaks from 0.999 to 0.86, below white. The cost is
  nebula, about 15% weaker against the noise, which curves win most of back.
- **Measure a star against the sky right around it** (*8e*). The first measure used one sky level
  for the whole frame; stars on nebula never reached it, and the faint stars came out bigger than
  the bright ones.
- **No darks at −10 °C, and a bias library works** (*1*). Dark current adds about 0.06 e⁻ to a
  120 s sub against 130–230 e⁻ of sky. Archive bias frames from 2026-08-16 matched the night's own
  to 0.02 counts.
- **Blue is where colour is weakest** (*8d*). SPCC scaled red ×0.90 and blue ×1.41 against green:
  the raw sky had B/G 0.58, because blue is where the sensor and the air both lose most.
- **The sky can go to about 0.08 after curves, and no darker** (*8f*).
