The Braille Signal

## Story

An old telemetry archive from a historic racing venue has been recovered.

Hidden in its shuffled observations is a Braille raster showing a sculpture

from the venue's northern curve. Reconstruct the image, decode its metadata,

and use the clues to identify the country and the venue.

The country is not written directly in the input. The location clue should

lead you to the historic race track; use that identification to determine the

country.

## Input

The first line contains the number of observations. Each following line has

this semicolon-separated format:

```text
timestamp;row;column;dot;value;status
```

`row` and `column` are zero-based Braille-cell coordinates. `dot` is numbered

from 0 to 7 using the standard Unicode Braille bit order: dot 0 is the upper

left dot, followed down the left column by dots 1 and 2; dots 3, 4, and 5 run

down the right column, followed by dots 6 and 7 in the bottom row. `value` is

either `0` (unset) or `1` (set). Only observations with status `VALID` may be

used; `NOISE` observations are decoys. Records are shuffled, so their input

order does not indicate their raster position.

### Small example

These eight observations describe one Braille cell. The first dot is set and

the other seven are unset:

```text
8
1000;0;0;0;1;VALID
1001;0;0;1;0;VALID
1002;0;0;2;0;VALID
1003;0;0;3;0;VALID
1004;0;0;4;0;VALID
1005;0;0;5;0;VALID
1006;0;0;6;0;VALID
1007;0;0;7;0;VALID
```

The cell is Unicode Braille `⠁` (letter `a`). As a 2 x 4 pixel block, it is:

```text
10
00
00
00
```

Here `1` means black and `0` means white.

## Raster

The complete raster is 110 Braille cells wide and 46 rows high:

| Rows | Contents |

|---|---|

| `0..42` | Braille image |

| `43` | Location |

| `44` | Depicted people and vehicles |

| `45` | Artist |

Each Braille cell maps to a 2 x 4 pixel block. Set dots are black; unset dots

are white.

The metadata rows use uncontracted Braille for lowercase letters, spaces, and

`/`, and are padded with empty cells on the right.

## Required deliverables and output format

Decode the image from the input file.

As the solution to this task, print exactly one JSON object in a single line, with

these three string fields and values derived from the clues. Replace each

placeholder with your answer; use the country's English name, the venue name,

and the artist's usual capitalization:

```json
{"country":"<country>","location":"<venue>","artist":"<artist>"}
```

Use this exact key spelling and capitalization.

## Hints

- The timestamp does not determine a dot's position; use its row, column, and

dot coordinates.

- Each cell has eight dot values.

- Decode all three metadata rows. The location and artwork are clues to the

  country; the country itself is not encoded as a metadata row.
