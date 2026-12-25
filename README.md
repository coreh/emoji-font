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

`render.py --blend 😀` also saves the scene, and `render.py --library` writes
`build/library.blend`: every shared part, prop and hand pose as Blender assets.

## Layout

| Path | What |
|---|---|
| `emoji/` | The drawings: one short function per emoji |
| `emojikit/parts.py` | Face parts: eyes, brows, mouths, tongue, blush, hearts, stars |
| `emojikit/props.py` | Modelled props: hats, glasses, cup, cake, gift... |
| `emojikit/hand.py` | Hand poses for the rigged `models/hand.blend` |
| `emojikit/canvas.py` | Solids, painted textures, materials, studio lighting |
| `emojikit/palette.py` | Every colour |
| `overrides/` | Optional hand-made `<codepoints>.blend`, rendered instead of the code |

Face features are painted into a texture and projected onto the head by its shader nodes, so
they stay crisp and flush. `c.turned(yaw, pitch)` rotates them around the head.

`python -m emojikit.hand` regenerates `models/hand.blend` and discards manual edits to it.

## Style

- Lemon to amber heads lit from the upper left. No drawn outlines, only a darker rim.
- Pill eyes at mid-head, wide apart, with a solid brown block of pupil in the lower half.
- Brows only when the expression needs them. Turn the head for attitude.
- Objects: coral red, periwinkle greys, lavender moon, blue gift with a red bow.

## Format

CBDT/CBLC with PNG strikes at 18, 27, 55 and 109 ppem. This works in swash (Parley, Bevy),
FreeType and Chrome. Apple's CoreText needs an `sbix` build, which does not exist yet.
