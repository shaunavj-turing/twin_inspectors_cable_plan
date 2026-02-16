
import sys

def gen_case_1():
    # Max n, no 'G', alternating colors, very large periodic gaps, coordinates close to 1e9
    n = 300000
    w = sys.stdout.write
    w(f"{n}\n")

    p = 1
    base = 3310
    big_gap = 1_000_000

    for i in range(n):
        c = "R" if (i % 2 == 0) else "B"
        w(f"{p} {c}\n")

        inc = base
        if (i + 1) % 50000 == 0:
            inc += big_gap
        p += inc


def gen_case_2():
    # Max n, many 'G', adjacent greens, segments between greens missing colors,
    # one huge segment with periodic big gaps, coordinates close to 1e9
    n = 300000
    w = sys.stdout.write
    w(f"{n}\n")

    prefix_len = 5000          # no G here
    seg1_len = 4000            # only R between greens
    seg2_len = 4000            # only B between greens
    seg3_len = 4000            # mixed R/B between greens
    huge_len = 100000          # huge mixed segment between greens

    fixed_total = prefix_len + 2 + (seg1_len + 1) + (seg2_len + 1) + (seg3_len + 1) + (huge_len + 1)
    # remaining goes to suffix
    suffix_len = n - fixed_total
    if suffix_len < 0:
        raise ValueError("Segment sizes exceed n")

    idx = 0
    prefix_end = prefix_len  # exclusive
    idx = prefix_end

    g1 = idx; idx += 1
    g2 = idx; idx += 1  # adjacent green to g1

    seg1_start = idx
    seg1_end = seg1_start + seg1_len
    seg1_g = seg1_end
    idx = seg1_g + 1

    seg2_start = idx
    seg2_end = seg2_start + seg2_len
    seg2_g = seg2_end
    idx = seg2_g + 1

    seg3_start = idx
    seg3_end = seg3_start + seg3_len
    seg3_g = seg3_end
    idx = seg3_g + 1

    huge_start = idx
    huge_end = huge_start + huge_len
    huge_g = huge_end
    idx = huge_g + 1

    suffix_start = idx

    p = 1
    base = 3320
    boundary_gap = 200_000
    periodic_gap = 100_000

    suffix_pattern = ["G", "R", "B", "G", "G", "R", "B"]  # includes adjacent "G","G"

    green_boundaries = (g1, g2, seg1_g, seg2_g, seg3_g, huge_g)

    for i in range(n):
        # Color by region
        if i < prefix_end:
            c = "R" if (i % 2 == 0) else "B"
        elif i == g1 or i == g2:
            c = "G"
        elif seg1_start <= i < seg1_end:
            c = "R"
        elif i == seg1_g:
            c = "G"
        elif seg2_start <= i < seg2_end:
            c = "B"
        elif i == seg2_g:
            c = "G"
        elif seg3_start <= i < seg3_end:
            c = "R" if ((i - seg3_start) % 2 == 0) else "B"
        elif i == seg3_g:
            c = "G"
        elif huge_start <= i < huge_end:
            # mixed: 3 R then 3 B repeating
            c = "R" if ((i - huge_start) % 6 < 3) else "B"
        elif i == huge_g:
            c = "G"
        else:
            c = suffix_pattern[(i - suffix_start) % len(suffix_pattern)]

        w(f"{p} {c}\n")

        inc = base

        # Big gaps at key green boundaries
        if i in green_boundaries:
            inc += boundary_gap

        # Periodic big gaps inside huge segment
        if huge_start <= i < huge_end and ((i - huge_start) % 10000 == 0):
            inc += periodic_gap

        p += inc


def main():
    w = sys.stdout.write
    w("Test Cases:\n")

    w("Input 1:\n")
    gen_case_1()
    w("\n")

    w("Input 2:\n")
    gen_case_2()


if __name__ == "__main__":
    main()
