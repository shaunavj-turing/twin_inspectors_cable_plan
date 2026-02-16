
def min_distance(A, B):
    # Find minimum distance between any pair from two sorted arrays
    if not A or not B:
        return float('inf')
    min_dist = float('inf')
    i, j = 0, 0
    while i < len(A) and j < len(B):
        min_dist = min(min_dist, abs(A[i] - B[j]))
        if A[i] < B[j]:
            i += 1
        else:
            j += 1
    return min_dist

def solve(towers):
    n = len(towers)
    if n == 1:
        return 0
    
    # Separate by color
    G_pos = [p for p, c in towers if c == 'G']
    B_pos = [p for p, c in towers if c == 'B']
    R_pos = [p for p, c in towers if c == 'R']
    
    def mst_cost(positions):
        if len(positions) <= 1:
            return 0
        return max(positions) - min(positions)
    
    if len(G_pos) > 0:
        cost_G = mst_cost(G_pos)
        cost_GB = mst_cost(G_pos + B_pos)
        cost_GR = mst_cost(G_pos + R_pos)
        return cost_GB + cost_GR - cost_G
    else:
        # No green vertices
        cost_B = mst_cost(B_pos)
        cost_R = mst_cost(R_pos)
        
        # If both B and R exist, need a bridge edge
        if len(B_pos) > 0 and len(R_pos) > 0:
            min_RB = min_distance(R_pos, B_pos)
            return cost_B + cost_R + min_RB
        else:
            # One of them is empty
            return cost_B + cost_R

# Read input
n = int(input())
towers = []
for _ in range(n):
    line = input().split()
    p = int(line[0])
    c = line[1]
    towers.append((p, c))

# Solve and print answer
print(solve(towers))
