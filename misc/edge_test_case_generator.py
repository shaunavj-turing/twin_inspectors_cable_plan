
import sys

def emit_case(case_idx, n, items_iter):
    out = sys.stdout
    out.write(f"Input {case_idx}:\n")
    out.write(f"{n}\n")
    for p, c in items_iter:
        out.write(f"{p} {c}\n")
    out.write("\n")

def case_small(items):
    return len(items), items

def case_many_greens(n=300000):
    # Dense G pattern to stress segment handling and performance
    def gen():
        for i in range(1, n + 1):
            p = i  # strictly increasing
            if i % 3 == 1:
                c = 'G'
            elif i % 3 == 2:
                c = 'R'
            else:
                c = 'B'
            yield p, c
    return n, gen()

def case_long_between_two_g(n=100000):
    # Long interval bounded by G..G with periodic huge gaps to stress 64-bit sums
    def gen():
        p = 1
        yield p, 'G'
        # interior nodes: mostly R with periodic B; gaps mostly 1 with periodic 1e6
        for i in range(2, n):
            gap = 1 if (i % 1000 != 0) else 1_000_000
            p += gap
            c = 'B' if (i % 10 == 0) else 'R'
            yield p, c
        p += 1
        yield p, 'G'
    return n, gen()

cases = []

# 1) n=1, single R (vacuous after removing R; also tests n=1)
cases.append(lambda: case_small([(1, 'R')]))

# 2) n=1, single G at max coordinate (boundary coordinate)
cases.append(lambda: case_small([(1_000_000_000, 'G')]))

# 3) n=2, RR (simple tree; both deletions leave <=1)
cases.append(lambda: case_small([(1, 'R'), (2, 'R')]))

# 4) n=2, R and B with huge gap (overflow-prone distances)
cases.append(lambda: case_small([(1, 'R'), (1_000_000_000, 'B')]))

# 5) n=2, G and R only (two colors, no B)
cases.append(lambda: case_small([(1, 'G'), (100, 'R')]))

# 6) n=3, all G (only greens)
cases.append(lambda: case_small([(1, 'G'), (2, 'G'), (100, 'G')]))

# 7) n=3, R B G (one G at end)
cases.append(lambda: case_small([(1, 'R'), (50, 'B'), (100, 'G')]))

# 8) n=4, adjacent greens (no interior between two Gs), plus other colors
cases.append(lambda: case_small([(10, 'G'), (11, 'G'), (20, 'R'), (21, 'B')]))

# 9) n=5, G ... G with only R inside (segment missing B)
cases.append(lambda: case_small([(1, 'G'), (3, 'R'), (4, 'R'), (10, 'R'), (20, 'G')]))

# 10) n=5, G ... G with only B inside (segment missing R)
cases.append(lambda: case_small([(1, 'G'), (2, 'B'), (5, 'B'), (6, 'B'), (20, 'G')]))

# 11) n=5, G ... G with both R and B, and a large internal gap
cases.append(lambda: case_small([(1, 'G'), (2, 'R'), (100, 'B'), (101, 'R'), (200, 'G')]))

# 12) n=6, no G, alternating R/B (forces no-green logic)
cases.append(lambda: case_small([(1, 'R'), (2, 'B'), (3, 'R'), (4, 'B'), (5, 'R'), (6, 'B')]))

# 13) n=6, no G, blocks RRRBBB with very uneven gaps (endpoint attachment logic)
cases.append(lambda: case_small([
    (1, 'R'),
    (2, 'R'),
    (1_000_000, 'R'),
    (1_000_001, 'B'),
    (2_000_000, 'B'),
    (1_000_000_000, 'B')
]))

# 14) n=7, exactly one G in the middle with huge coordinates (boundary + special-casing)
cases.append(lambda: case_small([
    (1, 'R'),
    (2, 'B'),
    (100, 'R'),
    (100_000_000, 'B'),
    (500_000_000, 'G'),
    (700_000_000, 'R'),
    (1_000_000_000, 'B')
]))

# 15) n=8, first is G, last is non-G (segment from first G to end)
cases.append(lambda: case_small([
    (1, 'G'),
    (2, 'R'),
    (10, 'B'),
    (11, 'R'),
    (12, 'B'),
    (13, 'R'),
    (14, 'B'),
    (100, 'R')
]))

# 16) n=8, last is G, first is non-G (segment from start to last G)
cases.append(lambda: case_small([
    (1, 'R'),
    (2, 'B'),
    (3, 'R'),
    (4, 'B'),
    (5, 'R'),
    (6, 'B'),
    (100, 'B'),
    (101, 'G')
]))

# 17) n=300000, many greens (performance + per-segment reset)
cases.append(lambda: case_many_greens(300000))

# 18) n=100000, long segment between two greens with periodic huge gaps (overflow + segment logic)
cases.append(lambda: case_long_between_two_g(100000))

# Print in the required format
sys.stdout.write("Test Cases:\n")
for i, make_case in enumerate(cases, start=1):
    n, it = make_case()
    emit_case(i, n, it)
