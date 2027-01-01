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

## Catalog

`dist/NudgeCatalog.pdf`, made by `build_catalog.py`, shows every picture of all the sets with its name, and has contents, an index and text that can be searched.

## Desktop icons

`dist/NudgeIcons.tar.xz` is a freedesktop.org icon theme in the same style: every name of the
[Icon Naming Specification](https://specifications.freedesktop.org/icon-naming-spec/latest/) plus the flags, from 16 to 256 px.
Names an emoji already answers borrow its picture; the others are drawn in `icons/`. Beyond the specification there are folders for
documents, downloads, music, pictures, videos, games, projects, code and more, and pages for some sixty kinds of files (`EXTRA` in
`icons/spec.py`). These and the applications also come at 512 px, and with a plainer drawing for 16 to 24 px.

Names that no specification has are in a directory of their own, `byo/`: a few applications, `web-browser-americas`, `bluetooth`, and signs for
licences. `license-permissive`, `license-weak-copyleft`, `license-strong-copyleft`, `license-public-domain` and so on are round and have a colour
each; `license-mit`, `license-gpl-3`, `license-cc-by-sa` … are buttons in the colour of their kind. None is the logo of a licence's authors.

![icons](docs/icons.png)

    mkdir -p ~/.local/share/icons && tar xf dist/NudgeIcons.tar.xz -C ~/.local/share/icons     # then pick "Nudge" in the icon settings

    .venv/bin/python build_icons.py --render     # after the emoji: draws what they do not cover -> build/icons
    .venv/bin/python build_icons.py              # -> dist/icons/Nudge
    .venv/bin/python tools/check_icons.py

## Symbols

![Some of the symbols](docs/symbols.png)

`dist/NudgeSymbols.tar.xz` holds pictures for 7,439 SF Symbols names, as 64 and 128 px PNGs:
`128/folder.badge.plus.png`. Signs are outlines, and solid with `.fill` (`plus.circle`, `plus.circle.fill`). Pictures of things look the same with and without it;
names that show the same thing link to one picture, and `names.json` lists which.
Only the names and what they mean are shared with Apple's set: every drawing is original. Names of Apple devices (`iphone`, `macbook.and.ipad`) show
the kind of thing, a phone or a laptop with a tablet, without a logo (`sf/makes.py`); logos and names of Apple features are left out.

The same pictures also answer to names of Material Symbols (`material/arrow_back.png`) and Segoe Fluent Icons (`fluent/Back.png`), in a folder for each because some names mean
different things. `names-material.json` and `names-fluent.json` say which file each name stands for: one of the SF Symbols names where that means the same, or else a file in
`material/` or `fluent/` that was drawn for these names. Names without a picture are left out. The names are all we took: the pictures are drawn from scratch.
`sf/other-names.txt` is the list.

    .venv/bin/python build_symbols.py --render -j 4     # -> build/symbols
    .venv/bin/python build_symbols.py                   # -> dist/symbols/Nudge
    .venv/bin/python tools/check_symbols.py

## Flat vectors

![Some of the flat icons](docs/flat.png)

`dist/NudgeFlat.tar.xz` holds the icons and symbols as flat SVGs, for themes with a plainer look. They are the same shapes: the drawings run without modelling anything, and
their outlines become lines and Bezier curves (`flat/`). There are two kinds:

- in one colour, `currentColor`, to be tinted by whoever draws them. Light parts are cut out, and what lies on top has a gap around it.
- in flat colours, without light or shadow.

`NudgeFlat/` is a freedesktop.org icon theme with both (`go-next`, `go-next-symbolic`). It inherits from Nudge, which fills in for flags and pictures that do not work flat.
`NudgeFlatSymbols/mono/` and `color/` have the symbols by name; `names.json` says which exist.

    .venv/bin/python build_flat.py --record      # draws all outlines -> build/flat
    .venv/bin/python build_flat.py               # -> dist/flat
    .venv/bin/python tools/check_flat.py

## Games

`dist/NudgeGames.tar.xz` has a deck of cards, 96 to 2048 px high (PNG up to 384 px, WebP at 768 and 2048), and the pieces of a Minesweeper board, 16 to 256 px:

- `cards/<height>/`: `spades-a` … `clubs-k`, `joker-red`, `joker-black`, the empty places `slot-*`, and the backs: remakes of those of the old Windows
  Solitaire and Spider. Backs with a `-2` are the second picture of the four that move now and then: the robot's gauges, the castle's bats, the sun on
  the island and the ace in the sleeve. The hand in the sleeve comes in every skin tone: `back-sleeve`, `back-sleeve-medium-dark` …
- `mines/<size>/`: tiles (`tile`, `tile-open`, `tile-1` … `tile-mine-hit`), the same signs without a tile, the faces of the button, `led-*` digits, and
  `panel` and `well` to stretch around the board.

The cards have a linen finish, which can be seen from about 768 px.

    .venv/bin/python build_games.py --render -j 4 && .venv/bin/python build_games.py

## Crayons

`dist/NudgeCrayons.tar.xz` has a wax crayon for a colour picker at ten stages of wear, `crayon-0` (new) to `crayon-9` (blunt, with torn paper), 128 to 1024 px
high. The wear is all at the top, for crayons that stand in rows. All stand on the same floor, at the same scale. They are red so that a shader can give them any colour; the dark bands on the paper stay:

    mix(tex.ggg, tex.rrr, color.rgb)      // the alpha stays as it is

    .venv/bin/python build_crayons.py --render -j 4 && .venv/bin/python build_crayons.py

## Desktop theme

![Meadow in blue](docs/theme.jpg)

`dist/NudgeTheme.tar.xz` holds Meadow, a glossy and rounded theme in the spirit of the early 2000s, in blue, olive and silver: window frames and their buttons,
push buttons, check boxes, tabs, scroll bars, a taskbar, a start menu and more, for 1x, 2x and 3x, and a wallpaper. `theme.toml` gives the size, the nine-slice margins
and the colours. `byo/` has the parts BYO/OS draws its own controls with, under its names (`button-primary-hover@2x.png`), with `parts.toml`. Everything is drawn in `themes/`; no picture is taken from another system.

    .venv/bin/python build_theme.py --preview           # -> dist/theme/Meadow, build/theme-<scheme>.png
    .venv/bin/python -m themes.wallpaper build/meadow.png
    .venv/bin/python tools/check_theme.py

## Icons for Wine

`dist/NudgeWine.tar.xz` puts these pictures into a Wine source tree: all of its own .ico files, a picture for the icons of `shell32.dll` that Wine only
repeats, and three DLLs Wine doesn't have: `pifmgr.dll` and `moricons.dll`, in the order of the originals but without any product's logo, and
`imageres.dll` with the 19 icon numbers whose meaning is known. It also has the toolbars that Wine shares between programs (`comctl32.dll`, `shell32.dll`)
and those of WordPad, the help viewer and the web browser, drawn for 16 and 24 pixels in `wine/strips.py`. These are built into Wine and can't be added later.

    python3 apply.py path/to/wine            # then build Wine as usual; git checkout undoes it

For a Wine that is installed already, `by-number/` has the same icons by module and number, such as `shell32.dll/4.ico`. Numbers that share a picture
share a file: `by-number/numbers.json` says which.

    .venv/bin/python build_wine.py --render -j 4 && .venv/bin/python build_wine.py

## Layout

| Path | What |
|---|---|
| `emoji/` | The drawings: one short function per emoji |
| `icons/` | The desktop icons, and the table of names that borrow an emoji |
| `sf/` | The symbols: `__init__.py` explains how a name finds its picture |
| `othernames.py` | The names of Material Symbols and Segoe Fluent Icons, from `sf/other-names.txt`; what only they need is drawn in `sf/signs.py` |
| `games/`, `wine/`, `crayons.py` | Cards and Minesweeper; what Wine needs beyond the icons and symbols; the crayons |
| `flat/` | Flat vectors: recording the drawings, curves, one colour, the theme |
| `themes/` | The desktop theme: drawing kit, parts, preview, wallpaper |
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
- **Everything else**, meaning the code, models, desktop icons, symbols, cards and other game pieces: [MIT](LICENSE).

## Third-party data

| What | Source | Licence |
|---|---|---|
| `assets/flags/` | [flag-icons](https://github.com/lipis/flag-icons); Sark drawn here | MIT |
| `assets/cards/` | Court figures and corner letters by [Adrian Kennard](https://www.me.uk/cards/) | CC0 |
| `assets/fonts/` | M PLUS Rounded 1c, for lettering on signs | OFL 1.1 |
| `assets/land.json` | Natural Earth coastlines, simplified | Public domain |
| `assets/unicode/` | Unicode emoji-test.txt | Unicode License v3 |
