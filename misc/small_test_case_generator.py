
def make_case(pairs):
    # pairs: list of (p, c)
    out = [str(len(pairs))]
    out += [f"{p} {c}" for p, c in pairs]
    return "\n".join(out)

cases = []

# 1) n=1, single R
cases.append(make_case([(5, "R")]))

# 2) n=1, single G
cases.append(make_case([(7, "G")]))

# 3) n=2, minimal mixed (R,G)
cases.append(make_case([(1, "R"), (2, "G")]))

# 4) n=2, no G, big gap (R,B)
cases.append(make_case([(1, "R"), (100, "B")]))

# 5) n=3, all three colors, G at end
cases.append(make_case([(1, "R"), (3, "B"), (10, "G")]))

# 6) n=4, no G, alternating R/B
cases.append(make_case([(1, "R"), (2, "B"), (3, "R"), (4, "B")]))

# 7) n=5, no G, blocks (RRRBB)
cases.append(make_case([(1, "R"), (2, "R"), (3, "R"), (4, "B"), (5, "B")]))

# 8) n=5, only R and G, single G in middle
cases.append(make_case([(1, "R"), (2, "R"), (3, "G"), (4, "R"), (5, "R")]))

# 9) n=5, only B and G, single G at start
cases.append(make_case([(1, "G"), (2, "B"), (3, "B"), (4, "B"), (5, "B")]))

# 10) n=6, adjacent greens (.. G, G ..)
cases.append(make_case([(1, "R"), (2, "G"), (3, "G"), (4, "B"), (5, "R"), (6, "B")]))

# 11) n=6, exactly one G total (tests "single green" handling)
cases.append(make_case([(1, "R"), (10, "B"), (20, "G"), (30, "B"), (40, "R"), (50, "B")]))

# 12) n=7, G ... G with only Rs inside
cases.append(make_case([(1, "G"), (2, "R"), (4, "R"), (7, "R"), (11, "R"), (16, "R"), (22, "G")]))

# 13) n=7, G ... G with only Bs inside
cases.append(make_case([(1, "G"), (5, "B"), (6, "B"), (8, "B"), (9, "B"), (15, "B"), (20, "G")]))

# 14) n=8, G ... G with mixed colors and large internal gaps
cases.append(make_case([
    (1, "G"),
    (2, "R"),
    (100000000, "B"),
    (100000001, "R"),
    (100000500, "R"),
    (100000900, "B"),
    (100001000, "R"),
    (100002000, "G"),
]))

# 15) n=8, many greens (frequent segmentation)
cases.append(make_case([(1, "G"), (2, "R"), (3, "G"), (4, "B"), (5, "G"), (6, "R"), (7, "G"), (8, "B")]))

# 16) n=9, only one R
cases.append(make_case([(1, "G"), (2, "B"), (3, "B"), (4, "G"), (5, "B"), (6, "R"), (7, "B"), (8, "G"), (9, "B")]))

# 17) n=9, only one B
cases.append(make_case([(1, "G"), (2, "R"), (3, "R"), (4, "G"), (5, "R"), (6, "B"), (7, "R"), (8, "G"), (9, "R")]))

# 18) n=10, extreme coordinates near 1e9 with multiple greens
cases.append(make_case([
    (1, "G"),
    (2, "R"),
    (3, "B"),
    (100000000, "R"),
    (500000000, "B"),
    (700000000, "G"),
    (800000000, "R"),
    (900000000, "B"),
    (999999999, "R"),
    (1000000000, "G"),
]))

print("Test Cases:")
for i, tc in enumerate(cases, 1):
    print(f"Input {i}:")
    print(tc)
    if i != len(cases):
        print()
