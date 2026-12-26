# Inventory

3,972 entries (3,963 emoji + 9 components) reduce to about 1,920 designs once skin tones are removed, and to roughly 900 distinct drawings
once gender, direction, clock-hour and colour variants share code. These are the pieces they share.

| Family | Entries | Built from | Shared kit | Drawings |
|---|---|---|---|---|
| Smileys | 172 | head, eyes, brows, mouths, tears, hats, hands; cat and monkey heads; hearts; bubbles | `parts.py`, `props.py` | `faces.py`, `emotion.py` |
| Hands | 300 | one rig x about 30 poses x 6 tones; two-hand arrangements; handshake (26 tone pairs) | `hand.py` | `hands.py` |
| Body parts | 48 | sculpted limbs and organs | `sculpt.py` | `body.py` |
| Busts | ~1,000 | bust(tone, hair, shirt) + hair styles, beard, headwear, outfits, held props, arms; x3 genders x6 tones | `people.py`, `wardrobe.py` | `people.py` |
| Full figures | ~850 | posable jointed figure + clothing + vehicle/equipment; x3 genders x6 tones x2 directions | `figure.py` | `figures.py` |
| Couples, families | 337 | two busts or figures; 25-26 tone pairs; silhouettes for families | `people.py`, `figure.py` | `couples.py` |
| Animal faces | ~25 | skull + muzzle + ears + eyes + markings | `creatures.py` | `animals.py` |
| Animal bodies | ~107 | quadruped, bird, fish, snake and bug builders | `creatures.py` | `animals.py` |
| Plants, food | 161 | leaves, petals, round fruit, plates, bowls, buns, sticks, glassware and liquids | `kitchen.py` | `plants.py`, `food.py` |
| Buildings, scenery | 67 | walls + windows + roofs, mountains, ground tiles, sky cards | `places.py` | `places.py` |
| Transport | 75 | wheels, car/van/train bodies, hulls, aircraft; front and side views | `vehicles.py` | `transport.py` |
| Time | 31 | clock(hour, minute) x24, watches, hourglass | `places.py` | `sky.py` |
| Sky, weather | 48 | moon phases, faces on moon/sun, cloud + rain/snow/bolt/sun | `places.py` | `sky.py` |
| Activities | 85 | balls, medals, cards, sticks and rackets, festival props | `gear.py` | `activities.py` |
| Clothing | 47 | folded cloth outlines, shoes, bags | `gear.py` | `clothing.py` |
| Objects | 221 | screens, books, paper sheets, folders, boxes, locks, tool handles, lab glass | `gear.py` | `objects2.py`, `office.py` |
| Signs, symbols | 224 | plate/disc/prohibited + lettering + pictograms + arrows; zodiac; keycaps; geometric shapes | `signs.py`, `lettering.py` | `symbols.py` |
| Country flags | 262 | cloth(image) | `signs.py`, `assets/flags` | `flags.py` |
| Other flags | 8 | cloth on pole | `signs.py` | `symbols.py` |
