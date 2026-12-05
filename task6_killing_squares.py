"""
Task 6 - Killing Squares
Required Technique: Dynamic Programming
Function: breakAllSquares(n: int) -> list[tuple[int, int]]

An n x n grid is formed from 2*n*(n+1) toothpicks outlining unit squares.
Coordinate convention on a (2n+1) x (2n+1) lattice:
  - Horizontal toothpicks: (2*r, 2*c + 1) for 0 <= r <= n, 0 <= c < n
  - Vertical toothpicks:   (2*r + 1, 2*c) for 0 <= r < n, 0 <= c <= n

Dynamic Programming Formulation (Top-Down Memoized Bitmask DP):
  Let `mask` be the bitmask of all remaining unbroken squares (across all sizes
  1x1, 2x2, ..., nxn; total S = n(n+1)(2n+1)/6 squares).
  dp(mask) = minimum number of toothpicks needed to break all squares in `mask`.
  Base case: dp(0) = 0.
  Transition: Pick the first unbroken square q in `mask` (lowest set bit = smallest
  unit square first) and consider every non-dominated toothpick t on q's boundary:
      dp(mask) = 1 + min_{t in boundary(q)} dp(mask & ~hits[t]).
"""
from typing import Dict, List, Tuple

Coord = Tuple[int, int]


def breakAllSquares(n: int) -> List[Coord]:
    """
    Returns a minimum-size list of toothpick (row, col) coordinates whose removal
    breaks every square of every size on an n x n toothpick board.
    """
    if n <= 0:
        return []

    # Enumerate all 2*n*(n+1) toothpicks
    toothpicks: List[Coord] = []
    tp_idx: Dict[Coord, int] = {}
    for r in range(n + 1):
        for c in range(n):
            coord = (2 * r, 2 * c + 1)
            tp_idx[coord] = len(toothpicks)
            toothpicks.append(coord)
    for r in range(n):
        for c in range(n + 1):
            coord = (2 * r + 1, 2 * c)
            tp_idx[coord] = len(toothpicks)
            toothpicks.append(coord)

    # Enumerate all squares of sizes 1..n and map each toothpick to the bitmask of squares it breaks
    squares: List[List[int]] = []
    tp_hits: List[int] = [0] * len(toothpicks)
    for s in range(1, n + 1):
        for r in range(n - s + 1):
            for c in range(n - s + 1):
                sq_id = len(squares)
                perim: List[int] = []
                for k in range(s):
                    for coord in (
                        (2 * r, 2 * (c + k) + 1),          # top
                        (2 * (r + s), 2 * (c + k) + 1),    # bottom
                        (2 * (r + k) + 1, 2 * c),          # left
                        (2 * (r + k) + 1, 2 * (c + s)),    # right
                    ):
                        ti = tp_idx[coord]
                        perim.append(ti)
                        tp_hits[ti] |= (1 << sq_id)
                squares.append(perim)

    full_mask = (1 << len(squares)) - 1
    memo: Dict[int, Tuple[int, Tuple[int, ...]]] = {0: (0, ())}

    def dp(mask: int) -> Tuple[int, Tuple[int, ...]]:
        if mask in memo:
            return memo[mask]

        # Select the first unbroken square (smallest size first)
        lsb = mask & -mask
        sq_id = lsb.bit_length() - 1

        # Collect distinct non-dominated hit masks among boundary toothpicks of sq_id
        seen_hit: Dict[int, int] = {}
        for ti in squares[sq_id]:
            h = tp_hits[ti] & mask
            if h not in seen_hit:
                seen_hit[h] = ti

        candidates = list(seen_hit.items())
        best_cnt = 10**9
        best_sol: Tuple[int, ...] = ()

        for h, ti in candidates:
            # Skip strictly dominated toothpicks (a toothpick whose hit set is a strict subset of another's)
            if any(h != h2 and (h & h2) == h for h2, _ in candidates):
                continue
            sub_cnt, sub_sol = dp(mask & ~h)
            if sub_cnt + 1 < best_cnt:
                best_cnt = sub_cnt + 1
                best_sol = (ti,) + sub_sol

        memo[mask] = (best_cnt, best_sol)
        return memo[mask]

    _, sol_indices = dp(full_mask)
    return [toothpicks[i] for i in sol_indices]


def verify_killing_squares(n: int, removed: List[Coord]) -> bool:
    removed_set = set(removed)
    for s in range(1, n + 1):
        for r in range(n - s + 1):
            for c in range(n - s + 1):
                broken = False
                for k in range(s):
                    for coord in (
                        (2 * r, 2 * (c + k) + 1),
                        (2 * (r + s), 2 * (c + k) + 1),
                        (2 * (r + k) + 1, 2 * c),
                        (2 * (r + k) + 1, 2 * (c + s)),
                    ):
                        if coord in removed_set:
                            broken = True
                            break
                    if broken:
                        break
                if not broken:
                    return False
    return True


if __name__ == "__main__":
    for n in [1, 2, 3, 4]:
        res = breakAllSquares(n)
        print(f"n={n} -> min_removed={len(res)}, coords={res}, valid={verify_killing_squares(n, res)}")
