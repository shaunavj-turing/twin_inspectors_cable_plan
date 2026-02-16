# Twin Inspectors Cable Plan

A competitive programming solution for minimum-cost spanning tree with color-based connectivity constraints.

## Problem Summary

Given $n$ towers at strictly increasing coordinates with colors "R", "G", or "B", find the minimum-cost set of cables that:
- Forms a spanning tree (connected with exactly $n-1$ edges)
- Remains connected after removing all "R" towers
- Remains connected after removing all "B" towers

Cable cost between positions $x$ and $y$ is $|x - y|$.

## Solution Approach

The solution uses a **case split** based on whether green towers exist:

### Case A: With Green Towers
1. Connect all green towers with minimum cost: `span(greens) = max(greens) - min(greens)`
2. For reds: Model greens as a super-node, attach reds using MST of:
   - Edges between consecutive reds
   - Edges from each red to nearest green
3. For blues: Apply the same MST logic independently
4. **Total:** `span(greens) + MST(reds+green_supernode) + MST(blues+green_supernode)`

### Case B: No Green Towers
1. Connect all reds internally with minimum cost: `span(reds)`
2. Connect all blues internally with minimum cost: `span(blues)`
3. Connect red and blue components with one cross-color edge at minimum gap
4. **Total:** `span(reds) + span(blues) + min_cross_color_gap`

## Files

- `solution.py` - Main solution with FastScanner, DSU, and core algorithm
- `test_cases.txt` - Example test cases with explanations

## Complexity

- **Time:** $O(n \log n)$ - dominated by sorting edges in Kruskal's algorithm
- **Space:** $O(n)$ - for storing positions, colors, and DSU

## Key Classes

### FastScanner
Efficient byte-based input parsing for competitive programming, avoiding regex overhead.

### DisjointSetUnion (DSU)
Union-Find with path compression and union by rank for Kruskal's MST algorithm.

### Core Functions

- `span_cost(positions)` - Calculate span of sorted positions
- `nearest_distances_to_greens(points, greens)` - Linear-time nearest neighbor computation
- `mst_attach_to_green(points, greens)` - MST cost for attaching one color to green component
- `main()` - Input parsing and orchestration

## Running

```bash
python solution.py < input.txt > output.txt
```

Or with stdin redirection in competitive programming platforms.

## Algorithm Example

For input:
```
5
1 R
3 G
5 B
7 G
9 R
```

1. Collect positions: reds=[1,9], greens=[3,7], blues=[5]
2. Green span: 7-3 = 4
3. Attach reds: edges = [(1-to-3)=2, (9-to-7)=2, consecutive(1-9)=8] → pick 2+2 = 4
4. Attach blues: edges = [(5-to-3)=2, (5-to-7)=2, no consecutive] → pick 2
5. Total: 4 + 4 + 2 = 10

## References

- Minimum Spanning Tree (Kruskal's Algorithm)
- Disjoint Set Union (Union-Find)
- Linear time nearest neighbor on sorted 1D points
