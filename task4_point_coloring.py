"""
Task 4 - Point Coloring
Required Technique: Iterative Improvement
Function: colorPoints(n: int, points: list[tuple[int, int]]) -> list[str]

Given n distinct points (x, y), color each 'B' (black) or 'W' (white) so that
on every horizontal and vertical line, |count('B') - count('W')| <= 1.

Iterative Improvement Formulation:
  Model points as edges in a bipartite graph between vertical lines (x-coords)
  and horizontal lines (y-coords).
  Start with an initial coloring (all 'W'). Define total excess imbalance:
      Phi = sum_L max(0, |B(L) - W(L)| - 1).
  While any line L has |B(L) - W(L)| >= 2:
    Construct a maximal color-alternating trail starting from L on an excess-color
    edge. Because the graph is bipartite, any return to L arrives on the opposite
    color, and every intermediate vertex with excess opposing color has an unused
    exit edge. Flipping all edges along this trail strictly decreases Phi by at
    least 1 (and up to 4) without worsening any other line.
"""
from collections import defaultdict
from typing import Dict, List, Set, Tuple

Point = Tuple[int, int]


def colorPoints(n: int, points: List[Point]) -> List[str]:
    """
    Returns a list of 'B'/'W' colors of length n such that every horizontal
    and vertical line has |count('B') - count('W')| <= 1.
    """
    if len(points) != n:
        raise ValueError(f"Expected {n} points, got {len(points)}")
    if n == 0:
        return []

    # Initial coloring: all White ('W')
    colors: List[str] = ['W'] * n

    # Bipartite graph nodes: ('X', x) for vertical lines, ('Y', y) for horizontal lines
    # Each point i connects ('X', x_i) and ('Y', y_i)
    adj_by_color: Dict[Tuple[str, int], Dict[str, Set[int]]] = defaultdict(lambda: {'B': set(), 'W': set()})
    endpoints: List[Tuple[Tuple[str, int], Tuple[str, int]]] = []

    for i, (x, y) in enumerate(points):
        u = ('X', x)
        v = ('Y', y)
        endpoints.append((u, v))
        adj_by_color[u]['W'].add(i)
        adj_by_color[v]['W'].add(i)

    def flip_edge(edge_idx: int) -> None:
        old_c = colors[edge_idx]
        new_c = 'B' if old_c == 'W' else 'W'
        colors[edge_idx] = new_c
        u, v = endpoints[edge_idx]
        adj_by_color[u][old_c].remove(edge_idx)
        adj_by_color[u][new_c].add(edge_idx)
        adj_by_color[v][old_c].remove(edge_idx)
        adj_by_color[v][new_c].add(edge_idx)

    # Iterative improvement loop
    while True:
        # Find any line with imbalance >= 2
        start_node = None
        excess_color = None
        for node, buckets in adj_by_color.items():
            b_cnt = len(buckets['B'])
            w_cnt = len(buckets['W'])
            if b_cnt - w_cnt >= 2:
                start_node = node
                excess_color = 'B'
                break
            elif w_cnt - b_cnt >= 2:
                start_node = node
                excess_color = 'W'
                break

        if start_node is None:
            break  # Global optimum reached: Phi == 0

        # Build an improving alternating trail starting from start_node
        used_edges: Set[int] = set()
        trail: List[int] = []
        curr = start_node
        need_color = excess_color

        while True:
            # Pick an unused edge incident to curr with color need_color
            chosen = None
            for e in adj_by_color[curr][need_color]:
                if e not in used_edges:
                    chosen = e
                    break
            if chosen is None:
                break

            used_edges.add(chosen)
            trail.append(chosen)
            u, v = endpoints[chosen]
            nxt = v if curr == u else u
            other_color = 'B' if need_color == 'W' else 'W'

            # Check if stopping at nxt is valid (does not increase nxt's excess imbalance)
            # Flipping `chosen` removes 1 need_color and adds 1 other_color at nxt.
            # This is safe/improving at nxt iff currently count(other_color) <= count(need_color)
            # (wait: if nxt != start_node, checking current counts determines if stopping is safe).
            if nxt != start_node:
                c_need = len(adj_by_color[nxt][need_color])
                c_other = len(adj_by_color[nxt][other_color])
                if c_other <= c_need:
                    break

            curr = nxt
            need_color = other_color

        # Apply the improving step: flip every edge along the alternating trail
        for e in trail:
            flip_edge(e)

    return colors


def verify_point_coloring(points: List[Point], colors: List[str]) -> bool:
    if len(points) != len(colors):
        return False
    row_cnt = defaultdict(lambda: [0, 0])
    col_cnt = defaultdict(lambda: [0, 0])
    for (x, y), c in zip(points, colors):
        if c not in ('B', 'W'):
            return False
        idx = 0 if c == 'B' else 1
        col_cnt[x][idx] += 1
        row_cnt[y][idx] += 1
    for b, w in list(row_cnt.values()) + list(col_cnt.values()):
        if abs(b - w) > 1:
            return False
    return True


if __name__ == "__main__":
    pts = [(0,0), (1,0), (2,0), (0,1), (1,1), (2,1), (1,2), (2,2)]
    cols = colorPoints(len(pts), pts)
    print(f"colors={cols}, valid={verify_point_coloring(pts, cols)}")
