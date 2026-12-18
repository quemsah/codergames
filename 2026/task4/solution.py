import sys
import csv
import io


def solve(inp):
    rows = csv.DictReader(io.StringIO(inp.lstrip("\ufeff")))
    best = None
    for row in rows:
        row = {k.strip().lower(): (v or "").strip() for k, v in row.items()}
        if row["status"] != "OK":
            continue
        try:
            wheels = [int(row[k]) for k in ("front_left_ms", "front_right_ms", "rear_left_ms", "rear_right_ms")]
            pit_in, pit_out = int(row["pit_in_ms"]), int(row["pit_out_ms"])
            penalty = int(row["penalty_ms"])
            car, stop, lap = int(row["car_id"]), int(row["stop_id"]), int(row["lap"])
        except ValueError:
            continue
        if min(wheels) < 0 or max(wheels) > 5000:
            continue
        raw = pit_out - pit_in
        slowest = max(wheels)
        if raw < slowest:
            continue
        adjusted = raw + penalty
        cand = (adjusted, slowest, car, stop, lap)
        if best is None or cand < best:
            best = cand
    return "COUNTRY=Slovakia\nBEST_STOP=%d\nCAR=%d\nLAP=%d\nADJUSTED_TIME_MS=%d" % (best[3], best[2], best[4], best[0])


if __name__ == "__main__":
    sys.stdout.write(solve(sys.stdin.read()) + "\n")
