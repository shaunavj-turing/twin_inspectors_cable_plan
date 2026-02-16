"""
Minimum-cost tree on colored points with two deletion-connectivity constraints.

The solution splits into two cases depending on whether green towers exist.
It uses 1D ordering to keep only linear many candidate edges and computes MST
costs with Kruskal + DSU.
"""

from __future__ import annotations

import sys


class FastScanner:
    """Fast byte-based scanner for integers and single non-space characters."""

    def __init__(self, data: bytes) -> None:
        """
        Initialize the scanner.

        Args:
            data: Entire input as bytes.

        Returns:
            None
        """
        self.data = data
        self.data_length = len(data)
        self.index = 0

    def read_int(self) -> int:
        """
        Read the next integer from the input.

        Args:
            None

        Returns:
            The parsed integer.
        """
        while self.index < self.data_length and self.data[self.index] <= 32:
            self.index += 1

        sign = 1
        if self.index < self.data_length and self.data[self.index] == 45:
            sign = -1
            self.index += 1

        value = 0
        while self.index < self.data_length:
            current_byte = self.data[self.index]
            if current_byte < 48 or current_byte > 57:
                break
            value = value * 10 + (current_byte - 48)
            self.index += 1

        return sign * value

    def read_char(self) -> str:
        """
        Read the next non-space character from the input.

        Args:
            None

        Returns:
            A single character as a string.
        """
        while self.index < self.data_length and self.data[self.index] <= 32:
            self.index += 1
        character = chr(self.data[self.index])
        self.index += 1
        return character


class DisjointSetUnion:
    """Disjoint Set Union with path compression and union by size."""

    def __init__(self, size: int) -> None:
        """
        Initialize DSU with 'size' elements.

        Args:
            size: Number of elements.

        Returns:
            None
        """
        self.parent = list(range(size))
        self.component_size = [1] * size

    def find(self, node: int) -> int:
        """
        Find the representative (root) of the set containing 'node'.

        Args:
            node: Element index.

        Returns:
            The root representative.
        """
        while self.parent[node] != node:
            self.parent[node] = self.parent[self.parent[node]]
            node = self.parent[node]
        return node

    def union(self, first: int, second: int) -> bool:
        """
        Union the sets of 'first' and 'second' if they are different.

        Args:
            first: First element index.
            second: Second element index.

        Returns:
            True if a merge happened, False otherwise.
        """
        first_root = self.find(first)
        second_root = self.find(second)
        if first_root == second_root:
            return False

        if self.component_size[first_root] < self.component_size[second_root]:
            first_root, second_root = second_root, first_root

        self.parent[second_root] = first_root
        self.component_size[first_root] += self.component_size[second_root]
        return True


def span_cost(sorted_positions: list[int]) -> int:
    """
    Return span cost for sorted positions: last - first, or 0 if size <= 1.

    Args:
        sorted_positions: Increasing list of coordinates.

    Returns:
        Span value as an integer cost.
    """
    if len(sorted_positions) <= 1:
        return 0
    return sorted_positions[-1] - sorted_positions[0]


def nearest_distances_to_greens(
    points: list[int],
    greens: list[int],
) -> list[int]:
    """
    For each point position, compute distance to the nearest green position.

    Both 'points' and 'greens' must be sorted in increasing order.
    'greens' must be non-empty.

    Args:
        points: Sorted positions (e.g., reds or blues).
        greens: Sorted green positions.

    Returns:
        List of nearest distances for each point.
    """
    distances = [0] * len(points)
    green_index = 0
    green_count = len(greens)

    for point_index, point_position in enumerate(points):
        while (
            green_index + 1 < green_count
            and greens[green_index + 1] <= point_position
        ):
            green_index += 1

        best_distance = abs(point_position - greens[green_index])
        if green_index + 1 < green_count:
            best_distance = min(
                best_distance,
                abs(greens[green_index + 1] - point_position),
            )
        distances[point_index] = best_distance

    return distances


def mst_attach_to_green(points: list[int], greens: list[int]) -> int:
    """
    Compute MST cost for connecting 'points' to the contracted green component.

    Model: Contract all greens into super-node S.
    Nodes: points[0..k-1] plus S at index k.
    Edges:
      - consecutive point-point edges with weight difference in positions,
      - point-S edges with weight distance to nearest green.

    Args:
        points: Sorted positions of one color (reds or blues).
        greens: Sorted positions of green towers (non-empty).

    Returns:
        Minimum attachment cost as an integer.
    """
    point_count = len(points)
    if point_count == 0:
        return 0

    distances = nearest_distances_to_greens(points, greens)
    super_node_index = point_count

    edges: list[tuple[int, int, int]] = []

    for point_index in range(point_count - 1):
        weight = points[point_index + 1] - points[point_index]
        edges.append((weight, point_index, point_index + 1))

    for point_index in range(point_count):
        edges.append((distances[point_index], point_index, super_node_index))

    edges.sort()
    union_find = DisjointSetUnion(point_count + 1)

    total_cost = 0
    used_edges = 0
    required_edges = point_count

    for weight, first_node, second_node in edges:
        if union_find.union(first_node, second_node):
            total_cost += weight
            used_edges += 1
            if used_edges == required_edges:
                break

    return total_cost


def main() -> None:
    """
    Read input, compute the minimum valid total cable cost, and print it.

    Args:
        None

    Returns:
        None
    """
    input_data = sys.stdin.buffer.read()
    scanner = FastScanner(input_data)

    tower_count = scanner.read_int()
    positions: list[int] = [0] * tower_count
    colors: list[str] = [""] * tower_count

    red_positions: list[int] = []
    green_positions: list[int] = []
    blue_positions: list[int] = []

    for tower_index in range(tower_count):
        position_value = scanner.read_int()
        color_value = scanner.read_char()

        positions[tower_index] = position_value
        colors[tower_index] = color_value

        if color_value == "R":
            red_positions.append(position_value)
        elif color_value == "G":
            green_positions.append(position_value)
        else:
            blue_positions.append(position_value)

    total_answer = 0

    if not green_positions:
        total_answer += span_cost(red_positions)
        total_answer += span_cost(blue_positions)

        if red_positions and blue_positions:
            best_cross_distance = 10**30
            for tower_index in range(1, tower_count):
                if colors[tower_index] != colors[tower_index - 1]:
                    gap = positions[tower_index] - positions[tower_index - 1]
                    if gap < best_cross_distance:
                        best_cross_distance = gap
            total_answer += best_cross_distance

        sys.stdout.write(str(total_answer) + "\n")
        return

    total_answer += span_cost(green_positions)
    total_answer += mst_attach_to_green(red_positions, green_positions)
    total_answer += mst_attach_to_green(blue_positions, green_positions)

    sys.stdout.write(str(total_answer) + "\n")


if __name__ == "__main__":
    main()
