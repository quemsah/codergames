def outcomes(board, commands):
    results = []

    def play(state, k, mine, count):
        if mine:
            choices = [i for i in range(7, 13) if state[i]]
        else:
            while k < len(commands) and not state[commands[k]]:
                k += 1
            if k == len(commands):
                results.append((state[13] - state[6], count))
                return
            choices = [commands[k]]
            k += 1
        battery = 13 if mine else 6
        skip = 6 if mine else 13
        count += mine
        for i in choices:
            b = state[:]
            n = b[i]
            b[i] = 0
            last = i
            for _ in range(n):
                last = (last + 1) % 14
                if last == skip:
                    last = (last + 1) % 14
                b[last] += 1
            if battery - 6 <= last < battery and b[last] == 1 and b[12 - last]:
                b[battery] += 1 + b[12 - last]
                b[12 - last] = b[last] = 0
            if not any(b[:6]) or not any(b[7:13]):
                results.append((sum(b[7:]) - sum(b[:7]), count))
            else:
                play(b, k, mine if last == battery else not mine, count)

    play(board, 0, False, 0)
    return results


def solve(inp):
    output = []
    for line in inp.splitlines():
        if not line.strip():
            continue
        rival, yours, *parts = line.split()
        board = [int(n) for n in (rival + "." + yours).replace("/", ".").split(".")]
        results = outcomes(board, list(map(int, parts[0])) if parts else [])
        lead, count = max(results, key=lambda x: (x[0], -x[1]))
        output.append(chr(((lead + 48) * 5 + count * 11) % 128))
    return "".join(output)
