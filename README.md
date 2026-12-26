# Nudge Emoji (working title)

A colour emoji font that asks: what if the MSN Messenger emoticons were remade today,
with modern fidelity and the full Unicode set? All 3,972 emoji of Emoji 18 are drawn. All artwork is original and is modelled,
lit and rendered in Blender from Python.

![preview](docs/preview.png)

The finished font is `dist/NudgeEmoji.ttf` (41 MB). To build it yourself (a full render takes 2–3 hours on 4 cores):

## Build

    python3.13 -m venv .venv && .venv/bin/pip install -r requirements.txt   # Blender comes as the bpy wheel
    .venv/bin/python render.py            # everything -> build/png
    .venv/bin/python render.py 😀 👍      # or just a few
    .venv/bin/python build_font.py        # -> build/NudgeEmoji.ttf
    .venv/bin/python tools/check_font.py  # shaping and bitmap checks
    .venv/bin/python tools/coverage.py    # what is still missing

A full render takes about two hours on four cores. `render.py --missing` continues an interrupted one, `--module food` renders one
file's emoji and `--draft` makes quick small versions. `--blend 😀` also saves the scene, and `--library` writes
`build/library.blend`: every shared part, prop and hand pose as Blender assets.

## Desktop icons

`dist/NudgeIcons.tar.xz` is a freedesktop.org icon theme in the same style: every name of the
[Icon Naming Specification](https://specifications.freedesktop.org/icon-naming-spec/latest/) plus the flags, from 16 to 256 px.
Names an emoji already answers borrow its picture; the others are drawn in `icons/`. Beyond the specification there are folders for
documents, downloads, music, pictures, videos, games, projects, code and more (`EXTRA` in `icons/spec.py`).

![icons](docs/icons.png)

    mkdir -p ~/.local/share/icons && tar xf dist/NudgeIcons.tar.xz -C ~/.local/share/icons     # then pick "Nudge" in the icon settings

    .venv/bin/python build_icons.py --render     # after the emoji: draws what they do not cover -> build/icons
    .venv/bin/python build_icons.py              # -> dist/icons/Nudge
    .venv/bin/python tools/check_icons.py

## Symbols

![Some of the symbols](docs/symbols.png)

`dist/NudgeSymbols.tar.xz` holds pictures for the 7,002 SF Symbols names that do not stand for Apple products or features, as 64 and 128 px PNGs:
`128/folder.badge.plus.png`. Signs are outlines, and solid with `.fill` (`plus.circle`, `plus.circle.fill`). Pictures of things look the same with and without it;
names that show the same thing link to one picture, and `names.json` lists which.
Only the names and what they mean are shared with Apple's set: every drawing is original.

    .venv/bin/python build_symbols.py --render -j 4     # -> build/symbols
    .venv/bin/python build_symbols.py                   # -> dist/symbols/Nudge
    .venv/bin/python tools/check_symbols.py

## Layout

| Path | What |
|---|---|
| `emoji/` | The drawings: one short function per emoji |
| `icons/` | The desktop icons, and the table of names that borrow an emoji |
| `sf/` | The symbols: `__init__.py` explains how a name finds its picture |
| `emojikit/parts.py` | Face parts: eyes, brows, mouths, tongue, blush, hearts, stars |
| `emojikit/props.py` | Modelled props: hats, glasses, cup, cake, gift... |
| `emojikit/hand.py` | Hand poses for the rigged `models/hand.blend` |
| `emojikit/people.py` | Busts: hair, shirts, arms, headgear |
| `emojikit/wardrobe.py` | Headwear, beards, outfits and held props for busts |
| `emojikit/figure.py` | Posable full-body people |
| `emojikit/creatures.py`, `masks.py` | Animal builders, coat patterns, cat, monkey and skull heads |
| `emojikit/kitchen.py` | Plants, tableware, glass, ingredients |
| `emojikit/places.py`, `vehicles.py` | Buildings, landscape, weather, clocks; wheels, bodies, hulls |
| `emojikit/gear.py` | Paper, coins, keys, medals, rods, carved solids |
| `emojikit/signs.py`, `lettering.py` | Buttons, arrows, pictograms, cloth flags; text as outlines |
| `emojikit/sculpt.py` | Clay-like modelling: smooth unions, clean cuts, extrusions |
| `emojikit/canvas.py` | Solids, painted textures, materials, outlines, studio lighting |
| `emojikit/lines.py` | 2D finishing: crease lines and drop shadow |
| `emojikit/palette.py` | Every colour |
| `docs/INVENTORY.md`, `docs/DRAWING_GUIDE.md` | What shares what, and how to draw more |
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
- People are faceless busts, like MSN's hug figures, cut flat so they could stand on a desk.
  They get a face, or only a mouth, when the expression is what the emoji means (🙍).
- Objects: coral red, periwinkle greys, lavender moon, blue gift with a red bow.

## Format

CBDT/CBLC with PNG strikes at 27, 55 and 109 ppem, reduced to 256 colours each. This works in swash (Parley, Bevy),
FreeType and Chrome. Apple's CoreText needs an `sbix` build, which does not exist yet.

## Licence

- **The font** (`NudgeEmoji.ttf`): [SIL Open Font License 1.1](OFL.txt).
- **Everything else**, meaning the code, models, desktop icons and symbols: [MIT](LICENSE).

## Third-party data

| What | Source | Licence |
|---|---|---|
| `assets/flags/` | [flag-icons](https://github.com/lipis/flag-icons); Sark drawn here | MIT |
| `assets/fonts/` | M PLUS Rounded 1c, for lettering on signs | OFL 1.1 |
| `assets/land.json` | Natural Earth coastlines, simplified | Public domain |
| `assets/unicode/` | Unicode emoji-test.txt | Unicode License v3 |
