import sys
import json
from collections import defaultdict

W, H = 110, 46
LETTERS = {}
_pat = {
    'a': [1], 'b': [1, 2], 'c': [1, 4], 'd': [1, 4, 5], 'e': [1, 5], 'f': [1, 2, 4], 'g': [1, 2, 4, 5],
    'h': [1, 2, 5], 'i': [2, 4], 'j': [2, 4, 5], 'k': [1, 3], 'l': [1, 2, 3], 'm': [1, 3, 4],
    'n': [1, 3, 4, 5], 'o': [1, 3, 5], 'p': [1, 2, 3, 4], 'q': [1, 2, 3, 4, 5], 'r': [1, 2, 3, 5],
    's': [2, 3, 4], 't': [2, 3, 4, 5], 'u': [1, 3, 6], 'v': [1, 2, 3, 6], 'w': [2, 4, 5, 6],
    'x': [1, 3, 4, 6], 'y': [1, 3, 4, 5, 6], 'z': [1, 3, 5, 6], '/': [3, 4],
}
for ch, dots in _pat.items():
    LETTERS[sum(1 << (d - 1) for d in dots)] = ch
LETTERS[0] = ' '


def decode(inp):
    lines = inp.replace("\r", "").strip().split("\n")
    cells = defaultdict(int)
    seen = {}
    for ln in lines[1:]:
        p = ln.strip().split(";")
        if len(p) != 6 or p[5].strip() != "VALID":
            continue
        r, c, d, v = int(p[1]), int(p[2]), int(p[3]), int(p[4])
        key = (r, c, d)
        if key in seen and seen[key] != v:
            sys.stderr.write("conflict %s\n" % (key,))
        seen[key] = v
        if v:
            cells[(r, c)] |= 1 << d
    return cells, seen


LETTERS[sum(1 << (d - 1) for d in [2, 3, 4, 6])] = '/'
# venue identified from the decoded location row (AVUS, Berlin)
VENUES = {"avus": ("Germany", "AVUS")}


def text_row(cells, r):
    return "".join(LETTERS.get(cells[(r, c)], '?') for c in range(W)).rstrip()


def solve(inp):
    cells, seen = decode(inp)
    if "--show" in sys.argv:
        for r in range(H):
            sys.stderr.write("".join(chr(0x2800 + cells[(r, c)]) for c in range(W)) + "\n")
        for r in (43, 44, 45):
            sys.stderr.write(text_row(cells, r) + "\n")
    loc = text_row(cells, 43)
    country, venue = VENUES[loc.split()[0]]
    art = text_row(cells, 45)
    artist = " ".join(w.capitalize() for w in art.split(" von ", 1)[1].split())
    return json.dumps({"country": country, "location": venue, "artist": artist}, separators=(",", ":"))


if __name__ == "__main__":
    sys.stdout.write(solve(sys.stdin.read()) + "\n")
