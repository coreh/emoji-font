# Nudge Emoji (working title)

A colour emoji font that asks: what if the MSN Messenger emoticons were remade today,
with modern fidelity and the full Unicode set? All artwork is original and is modelled,
lit and rendered in Blender from Python.

![preview](docs/preview.png)

## Build

    python3.13 -m venv .venv && .venv/bin/pip install -r requirements.txt   # Blender comes as the bpy wheel
    .venv/bin/python render.py            # everything -> build/png
    .venv/bin/python render.py 😀 👍      # or just a few
    .venv/bin/python build_font.py        # -> build/NudgeEmoji.ttf
    .venv/bin/python tools/check_font.py  # shaping and bitmap checks
    .venv/bin/python tools/coverage.py    # what is still missing

`EMOJI_SIZE=300 EMOJI_SAMPLES=12` makes quick drafts. `render.py --blend 😀` also saves the scene, and `render.py --library` writes
`build/library.blend`: every shared part, prop and hand pose as Blender assets.

## Layout

| Path | What |
|---|---|
| `emoji/` | The drawings: one short function per emoji |
| `emojikit/parts.py` | Face parts: eyes, brows, mouths, tongue, blush, hearts, stars |
| `emojikit/props.py` | Modelled props: hats, glasses, cup, cake, gift... |
| `emojikit/hand.py` | Hand poses for the rigged `models/hand.blend` |
| `emojikit/people.py` | Busts: hair, shirts, arms, headgear |
| `emojikit/sculpt.py` | Clay-like modelling: smooth unions, clean cuts, extrusions |
| `emojikit/canvas.py` | Solids, painted textures, materials, outlines, studio lighting |
| `emojikit/lines.py` | 2D finishing: crease lines and drop shadow |
| `emojikit/palette.py` | Every colour |
| `overrides/` | Optional hand-made `<codepoints>.blend`, rendered instead of the code |

Face features are painted into a texture and projected onto the head by its shader nodes, so
they stay crisp and flush. `c.turned(yaw, pitch)` rotates them around the head.

`models/hand.blend` holds the hand's rig with a skinned preview. Poses move the bones; for the
render, the skin is sculpted afresh around them so that creases stay clean. To hand-pose one emoji,
save its scene with `--blend`, pose the rig and put the file in `overrides/`.
`python -m emojikit.hand` regenerates the model and discards manual edits to it.

## Style

- Lemon to amber heads lit from the upper left.
- Matte surfaces. A hairline outline in a deep shade of the object's own colour, never black,
  and fainter lines inside wherever the surface changes direction: fingers, folds, box edges.
- Ambient occlusion in the same hue, and a soft drop shadow to the lower right.
- Pill eyes at mid-head, wide apart, with a big brown pupil in the lower half: shaded under the
  lid, with a soft gradient highlight.
- Brows only when the expression needs them. Turn the head for attitude.
- People are faceless busts, like MSN's hug figures, cut flat so they could stand on a desk. They get a face only when the expression
  is what the emoji means (🙍).
- Objects: coral red, periwinkle greys, lavender moon, blue gift with a red bow.

## Format

CBDT/CBLC with PNG strikes at 18, 27, 55 and 109 ppem. This works in swash (Parley, Bevy),
FreeType and Chrome. Apple's CoreText needs an `sbix` build, which does not exist yet.
