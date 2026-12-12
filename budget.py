"""Reprice a hypothetical search. No API calls. See RESOURCES.md for scope."""
from argparse import ArgumentParser
from math import ceil, isclose, isfinite

# Standard USD per million fresh input, cached input, output on 2026-12-12.
# Apply to per-request classes, never to the aggregate size of the run.
RATES = {"short": (8.0, 0.40, 40.0), "long": (16.0, 0.80, 60.0)}
PROFILES = {"short": (2.0, 100.0, 0.60), "long": (2.0, 340.0, 0.60)}


def cost(kind, counts, miss=0):
    """counts and miss are in millions of tokens per six-hour block."""
    fresh, hits, output = counts
    if not all(isfinite(x) and x >= 0 for x in (fresh, hits, output, miss)) or miss > hits:
        raise ValueError("use finite nonnegative counts, with misses <= cached input")
    return sum(a * b for a, b in zip(RATES[kind], (fresh + miss, hits - miss, output)))


def check():
    for kind, expected, extra in (("short", 80, 76), ("long", 340, 152)):
        assert isclose(cost(kind, PROFILES[kind]), expected)
        assert isclose(cost(kind, PROFILES[kind], 10), expected + extra)
    assert 24 * cost("long", PROFILES["long"]) == 8160
    assert 24 * cost("short", PROFILES["short"]) == 1920
    try:
        cost("short", PROFILES["short"], 101)
    except ValueError:
        return
    raise AssertionError("excess cache misses accepted")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--blocks", type=int, nargs="+", default=[8, 24, 120],
                        help="cumulative counts of six-hour blocks")
    parser.add_argument("--workers", type=int, default=2, help="one block per weekday each")
    for kind in PROFILES:
        parser.add_argument("--" + kind, nargs=3, type=float, default=PROFILES[kind],
                            metavar=("FRESH", "HITS", "OUTPUT"), help="millions per block")
    parser.add_argument("--miss", type=float, default=0,
                        help="millions of cache hits reclassified as fresh in EACH scenario")
    parser.add_argument("--check", action="store_true", help="test the default arithmetic")
    args = parser.parse_args()
    if args.check:
        check()
        print("Budget checks passed.")
        return
    if args.workers < 1 or min(args.blocks) < 1:
        parser.error("workers and blocks must be positive")
    try:
        short = cost("short", args.short, args.miss)
        long = cost("long", args.long, args.miss)
    except ValueError as exc:
        parser.error(str(exc))
    print("blocks   agent-hours   weekdays    short USD     long USD")
    for n in args.blocks:
        print(f"{n:6} {n * 6:13} {ceil(n / args.workers):10} "
              f"{n * short:12,.2f} {n * long:12,.2f}")


if __name__ == "__main__":
    main()
