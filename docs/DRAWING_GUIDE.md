# Drawing guide

Goal: MSN Messenger emoticons remade today, at the fidelity and coverage of Apple's and Noto's sets.

## What to draw

1. **Look at the references first.** `tools/compare.py /tmp/x.png 🐶 🐱` puts Apple's version beside ours. `reference/msn.jpg`
   has the MSN originals; where one exists (heart, moon, star, sun, rainbow, cat, dog, snail, clock, gift, cake,
   bulb, cup, phone, car, plane, computer, film reel, note, pizza, football, envelope, island, cocktail, beer,
   roses, lips, thermometer, umbrella/rain cloud) its colours and character win.
2. Take from Apple: the concept, which object it is, rough composition, orientation, how it fills the frame. When in doubt
   about placement or which look to choose, follow the reference. Never trace it or copy its shapes: ours are built from our own simple solids.
3. It must read at 28 px (the small copy in compare.py). Few big shapes, chunky details, strong silhouettes. Exaggerate.

## Style

- Friendly toy-like solids, matte, lit from the upper left. Rounded edges everywhere.
- Palette (emojikit/palette.py): coral red, golden yellow, periwinkle greys instead of neutral grey, sky/royal blue, leaf green,
  warm browns. Use the named ramps, or `tint("#RRGGBB")` for any other shaded colour. Never pure black or pure grey solids.
- A plain "#RRGGBB" material is for paint (`c.flat`, `c.line`, `m.print`) and tiny details: it has no outline or shading ramp.
- Outlines, crease lines, occlusion and drop shadow are automatic. Do not draw them. No painted highlights or shadows either.
- Faces belong to smileys, animals and things that are faces in Apple's set. Animals use the MSN eye (`eyes(c, ...)`) or a
  small simplified version of it. People are faceless, heads included; a mouth appears only where it is
  the meaning (🙍 🙎 🧛 🧟, kisses). Beards, moustaches, glasses and masks stay.
- Eyes: open pills where possible. Smiling is `happy_eyes` (a gentle arch as wide as the pill), shut is `closed_eyes` (a shallower, symmetrical, slightly pointed arch); `wink` keeps MSN's hooked stroke.
  Never push a lower lid up into the eye.
- Cat faces are MSN's cat (`masks.cat_head`): solid black ears and flat cap, a white eye patch and raised white muzzle pinched by black cheeks, black nose, thick short
  whiskers, and solid black pill eyes (`masks.cat_eyes`).
- People without a skin tone are blond. In a pair, one is blond and one brown.
- Hands: work out whose hand it is. Hands on one's own face show their backs; a raised palm has its thumb towards the body.
  Nothing cuts into a head.
- Ripe fruit, glazed crockery and the like use `shiny(...)`, clear things `glass(...)`, vapour `mist(...)`. The rest is matte.
- Religious and cultural subjects: check form and proportions against a real example; no costume details, no caricature.
- Objects are modelled in 3D and usually shown at a slight three-quarter tilt (`Model(c, rot=(20, -25, 0))`).

## Coordinates

Canvas is [-1, 1] both ways, y up, z to the camera, orthographic. Fill it like Apple does: the big dimension should span about 1.85
(-.92 .. .92). Keep everything inside +-1.0 or it gets cut off (there is a drop shadow to the lower right as well).
Rotations are degrees (x tilt, y turn, z roll); positive x tilt shows the top of things.

## Tools

    from emojikit.shapes import *     # 2D outlines (shapely): ell blob poly rbox pill capsule stroke spline arc star heart drop union affinity
    from emojikit.parts import *      # painted/inflated face parts: head eyes happy_eyes brows smile open_smile frown tongue blush heart_shape star_shape flame ...
    from emojikit.props import *      # Model and finished props (cup, bulb, party_hat, sunglasses, tear ...)
    from emojikit.signs import *      # plate sign disc prohibited cloth flag
    from emojikit.lettering import text
    from emojikit.palette import tint, glass
    from emojikit import sculpt       # smooth organic shapes from distance fields: smin smax capsule3 ellipsoid roundbox mesh add
    from emojikit.people import *     # bust, hand_at, hats
    c.hand(tone, pose, x, y, z, rot, s, mirror)   # poses in emojikit/hand.py

- `c.puff(outline, material, height)`: inflated pillow shape seated on whatever is below it (only other puffs count as "below").
- `c.flat / c.line / c.soft / c.fade`: paint onto puffs. They do not land on Model or sculpted parts; use `m.print(ob, [(outline, "#hex"), ...])` there.
- `m = Model(c, x, y, z, rot, s)`: `lathe(profile [(radius, y)...], mat, band=...)`, `box`, `ball`, `tube(points3d, radius or list)`, `ring`, `slab(outline, depth, mat)`.
  Each returns the object; `loc`/`rot` place parts inside the group. lathe `profile` starts at one end and may double back for hollow vessels.
- Organic forms (animals, bodies, fruit): write a field with `sculpt` and `smin` parts together, then mesh it once. See emojikit/people.py
  (`_sculpt`, `_hair`, `_torso`). Far better than overlapping balls. Coplanar or nearly coincident surfaces z-fight: overlap clearly or separate clearly.
- `with c.at(x, y, s, rot, sx=-1):` moves/mirrors a whole drawing (Model roots follow position and scale, not rotation or mirroring).
- Register with `@emoji("🐶")`; loop over variants with `emoji(ch)(lambda c, a=a: draw(c, a))`. One function per emoji, parametrised helpers for families.

Put anything two drawings could share into the shared kit module named in your brief, not inside a drawing.

## Workflow

    .venv/bin/python render.py --draft 🐶 🐱        # seconds; or --draft --module animals
    .venv/bin/python tools/compare.py /tmp/x.png 🐶 🐱   # then look at the image
    .venv/bin/python tools/coverage.py --missing "Animals"   # what is left
    tools/commit.sh "Draw mammals" emoji/animals.py emojikit/creatures.py

- Draft in batches of 10-25, look at every one critically at both sizes, fix, repeat. Look for: clipped edges, floating or buried parts,
  specks, z-fighting, unreadable at 28 px, wrong orientation, weaker than the reference.
- Only drafts: final renders are done centrally. All renders share a machine-wide limit of one per core, so waiting is normal. Never run your own parallel jobs.
- Edit only the files in your brief. If a shared file you do not own needs a change, make it only if it is small and cannot change existing drawings.
- Commit and push with tools/commit.sh after every finished batch.
- Never commit anything from reference/ or build/.

## Desktop icons

`icons/` covers the freedesktop.org Icon Naming Specification. `icons/__init__.py` lists the names an emoji already answers (`SAME`);
the rest are drawn with `@icon("name")`, mostly from an existing object plus a `badge` (`icons/kit.py`). `build_icons.py --draft name ...` to
look at some, `--render` for the finals, no arguments to assemble the theme in `dist/icons/Nudge`.

- Icons stand in rows and lists: pages, folders and windows face the viewer (`page`, `shut_folder`, `open_folder`, `window`), they are not turned like the emoji.
- One blue (`one_blue()` in `emojikit/signs.py`) for everything neutral: arrows, plus and minus, zoom, share, play. Red only for what destroys, stops, fails
  or ends a call; green only for success, availability and starting a call; gold and orange for warnings. Secondary parts are "grey".

## Symbols (`sf/`)

`sf/names.txt` lists the names to cover, `sf/__init__.py` explains how a name finds its picture. To draw more:

- See what a name means: `tools/sf_sheet.py out.png name ...` (some have no reference: go by the name). Only look, never trace. The reference says
  *what* is shown and how it is composed; ours is the MSN-style object, in colour and solid. `tools/sf_check.py out.png name ...` drafts names beside their reference
  (up to about 24 at a time; `--keep` reuses drafts).
- `tools/sf_todo.py -v WORD` lists names starting with WORD that have no picture yet.
- Prefer, in this order: a line in `sf/same.txt` when an emoji or desktop icon really shows the same thing; a flat sign in `sf/marks.py` (`put("name name2", lambda: outline)`)
  for anything that is a glyph rather than an object; a `@family(regex)` / `@when(regex, ok)` for names that vary systematically (`fn(c, m)`, m is the match);
  a drawing `@symbol("name", ...)` `fn(c)`.
- Draw a subject under its shortest name. Then `.circle`, `.square`, `.badge.plus`, `.slash`, `.viewfinder`, `.dashed`, `.stack` and so on come by themselves; draw those only where the
  reference shows something else. `.fill` hardly ever needs a drawing: `sign`, `stand`, `pane`, `say` and `crop` know both forms (`MODE` in `sf/kit.py`). `leading` means left and `trailing` right.
- Compose: `draw(c, "🚗", x, y, s)`, `draw(c, resolve("name"), ...)`, `seat(c, what, x, y, s, floor)` to put a thing on a surface, `base` + `badge`, and everything in `sf/kit.py`, `icons/kit.py`, `emojikit/`.
- Without `.fill` a sign on a plate is a coloured mark on white with a thin pale rim; where the border is the shape (heart, star) it keeps the full colour.
  Borders come from `hem`, which mitres its corners: a path whose sides meet in a cusp has no mitre, so give notches a real angle (see `lobed`).
- Colour carries meaning, as for the desktop icons: blue is neutral, green success, red destructive or failed, gold warnings, sky blue water and air, orange heat. Parts that are ghosted in the reference are "grey".
- They are used small: at 24 px (the little copy in sf_check) the difference between two neighbours of a family must still show, so exaggerate the part that differs.
