import base64
import re
import sys

PITS = (1 << 36) - 1
ONES = PITS // 63
SHIFTS = range(0, 36, 6)


def moves():
    rows = []
    for i in range(6):
        a = b = 0
        row = [None]
        for n in range(1, 49):
            last = (i + n) % 13
            if last <= 6:
                a += 1 << (6 * last)
            else:
                b += 1 << (6 * (last - 7))
            row.append((a, b, last * 6))
        rows.append(row)
    return rows


MOVES = moves()


def deploy(own, opp, i, n):
    a, b, last = MOVES[i][n]
    own = (own ^ (n << (6 * i))) + a
    opp += b
    if last < 36 and (own >> last) & 63 == 1:
        facing = 30 - last
        n = (opp >> facing) & 63
        if n:
            own = (own ^ (1 << last)) + ((n + 1) << 36)
            opp ^= n << facing
    return own, opp, last == 36


def stones(side):
    return (((side & PITS) * ONES) >> 30) & 63


def stint(y, r, commands):
    seen = {}
    best = (-49, 0)
    end = len(commands)

    def flag(a, b, depth):
        nonlocal best
        if a & PITS and b & PITS:
            return False
        best = max(best, ((a >> 36) + stones(a) - (b >> 36) - stones(b), -depth))
        return True

    def rival(a, b, k, depth):
        nonlocal best
        while k < end:
            i = commands[k]
            k += 1
            n = (b >> (6 * i)) & 63
            if n:
                b, a, again = deploy(b, a, i, n)
                if flag(a, b, depth):
                    return None
                if not again:
                    return a, b, k
        best = max(best, ((a >> 36) - (b >> 36), -depth))
        return None

    def visit(a, b, k, depth):
        # The rival's battery never loses energy.
        if (48 - 2 * (b >> 36), -depth - 1) <= best:
            return
        key = (k << 84) | (a << 42) | b
        if seen.get(key, 1 << 60) <= depth:
            return
        seen[key] = depth
        depth += 1
        children = []
        for i, shift in enumerate(SHIFTS):
            n = (a >> shift) & 63
            if not n:
                continue
            x, z, again = deploy(a, b, i, n)
            if flag(x, z, depth):
                continue
            j = k
            if not again:
                following = rival(x, z, j, depth)
                if following is None:
                    continue
                x, z, j = following
            order = 8 * (x >> 36) - 13 * (z >> 36) + 2 * stones(x) + j
            children.append((order, x, z, j))
        children.sort(reverse=True)
        for _, x, z, j in children:
            visit(x, z, j, depth)

    first = rival(y, r, 0, 0)
    if first is not None:
        visit(*first, 0)
    lead, neg_deploys = best
    return ((lead + 48) * 5 - 11 * neg_deploys) % 128


def pack(side):
    return sum(int(n) << (6 * i)
               for i, n in enumerate(side.replace("/", ".").split(".")))


def replay(inp):
    output = []
    for line in inp.splitlines():
        if line.strip():
            r, y, *parts = line.split()
            commands = list(map(int, parts[0])) if parts else []
            output.append(chr(stint(pack(y), pack(r), commands)))
    return "".join(output)


def unpack_log(telemetry):
    packed, rows = re.search(
        r"b85decode\('([^']+)'\)\)\s+for _ in\[0\]\*(\d+):", telemetry
    ).groups()
    value = int.from_bytes(base64.b85decode(packed), "big")
    lines = []
    for _ in range(int(rows)):
        v = []
        for radix in [11] * 12 + [49] + [6] * 5:
            value, digit = divmod(value, radix)
            v.append(digit)
        rival = ".".join(map(str, v[:6])) + "/" + str(v[12])
        yours = ".".join(map(str, v[6:12])) + "/" + str(48 - sum(v[:13]))
        lines.append(rival + " " + yours + " " + "".join(map(str, v[13:])))
    if value:
        raise ValueError("Unconsumed packed telemetry")
    return "\n".join(lines)


def decode(telemetry):
    inner = replay(unpack_log(telemetry))
    data, width = re.search(r"Buffer\.from\('([0-9a-f]+)','hex'\).*?i%(\d+)", inner).groups()
    key = b"SPAIN"
    if int(width) != len(key):
        raise ValueError("Unexpected telemetry key length")
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(bytes.fromhex(data))).decode("ascii")


def solve(inp):
    telemetry = replay(inp)
    if telemetry.startswith("import base64\n"):
        return decode(telemetry)
    return telemetry


if __name__ == "__main__":
    sys.stdout.write(solve(sys.stdin.read()) + "\n")
