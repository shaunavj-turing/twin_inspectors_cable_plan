**Twin Inspectors’ Cable Plan**

Time Limit: **1 second**

Memory Limit: **32 MB**

Along a straight line there are $n$ towers. Tower $i$ is located at coordinate $p_i$ and has a color $c_i \in \{\text{"R"},\text{"G"},\text{"B"}\}$. The coordinates are strictly increasing:
$$
p_1 < p_2 < \dots < p_n.
$$

You must connect all towers with undirected cables so that the resulting graph is a **tree** (connected and has exactly $n-1$ cables). A cable may connect any two towers, and its cost equals the distance between their coordinates:
$$
|p_i - p_j|.
$$

Two inspectors enforce the following rules:

1. If all towers of color `"R"` (and all cables incident to them) are removed, the remaining towers must still be connected.
2. If all towers of color `"B"` (and all cables incident to them) are removed, the remaining towers must still be connected.

If, after removing a color, there are $0$ or $1$ towers left, it is considered connected.

Find the minimum possible total cost of the cables.

**Input Format:-**

- The first line contains an integer $n$.
- The next $n$ lines contain an integer $p_i$ and a character $c_i$ (`R`, `G`, or `B`) describing tower $i$.

**Output Format:-**

Print one integer: the minimum total cost of a valid cable plan.

**Constraints:-**

- $1 \le n \le 300000$
- $1 \le p_i \le 10^9$
- $p_1 < p_2 < \dots < p_n$
- $c_i \in \{\text{"R"},\text{"G"},\text{"B"}\}$

**Examples:-**
 - **Input:**
```
9
1 G
2 R
3 R
4 G
5 R
6 B
7 R
8 G
9 R
```

 - **Output:**
```
14
```

 - **Input:**
```
10
1 G
2 R
3 B
100000000 R
500000000 B
700000000 G
800000000 R
900000000 B
999999999 R
1000000000 G
```

 - **Output:**
```
1500000001
```

**Note:-**  

In the first example, one optimal plan is to use the green towers as “anchors” and connect each color chain to the nearest relevant anchor so that both deletions still leave a connected graph:
- Connect the green towers in order: $(1\text{G})\!-\!(4\text{G})\!-\!(8\text{G})$ with cost $(4-1)+(8-4)=3+4$.
- Make all non-green towers attach in a way that keeps connectivity after deleting all "R" and after deleting all "B"; for instance, ensure every "B" is connected through greens (so removing all "R" still leaves a connected structure) and every "R" is connected through greens (so removing all "B" still leaves a connected structure).
- The minimum total cost achievable under these constraints is $14$, matching the sample output.

In the first example, the key idea is that after removing all "R", only "G" and "B" remain and must stay connected, so at least one path connecting the "B" tower at $p=6$ to the green backbone must exist without using any "R" towers; similarly, after removing all "B", the remaining "G" and "R" towers must still be connected.

In the first example, this is why simply connecting consecutive towers on the line is not always optimal: some edges incident to removed colors would disappear, potentially breaking connectivity among the remaining colors, so edges that directly link the remaining colors (typically via "G") may be required even if they look “non-local”.

In the first example, the optimal solution balances these requirements and the tree constraint (exactly $n-1$ cables), producing total cost $14$.

In the first example, note that the constraints after deletions are checked on the *remaining graph* after removing that color’s towers and all incident cables, so edges used to connect through a removed color do not help.

In the first example, the sample output confirms the minimum total cost that satisfies both inspectors.

In the first example, the existence of multiple "G" towers allows the solution to connect far-apart groups efficiently by sharing a “backbone” across both deletion scenarios.

In the second example, coordinates include very large gaps, so the cheapest valid tree must be careful about which long edges are unavoidable:
- The green towers at $p=1$, $p=700000000$, and $p=1000000000$ can serve as anchors to keep the non-removed colors connected after each deletion.
- When deleting all "R", the remaining "G" and "B" towers must still be connected, so at least one structure connecting the "B" towers (e.g., at $p=5\cdot 10^8$ and $p=9\cdot 10^8$) to the green anchors without relying on "R" towers is necessary.
- When deleting all "B", the remaining "G" and "R" towers must still be connected, so the "R" towers (e.g., at $p=10^8$, $p=8\cdot 10^8$, $p=999999999$) must also connect through greens without needing any "B" tower.

In the second example, because some gaps are on the order of $10^8$–$10^9$, the final minimum cost becomes very large; the sample output shows the optimal total is $1500000001$, illustrating why $64$-bit integer arithmetic is required for the sum of cable lengths.