"""
Task 2 - Domino Tiling
Required Technique: Brute Force
Function: tileDominoes(n: int, missing1: (row, col), missing2: (row, col))
          -> (possible: bool, dominoes: list[tuple[tuple[int, int], tuple[int, int]]])

Given an n x n chessboard (2 <= n <= 8, 0-based indices) with two missing squares
of opposite colors, determine whether the remaining squares can be covered by
non-overlapping 2x1 dominoes using Brute Force exhaustive search.
"""
from typing import List, Tuple

Cell = Tuple[int, int]
Domino = Tuple[Cell, Cell]


def tileDominoes(n: int, missing1: Cell, missing2: Cell) -> Tuple[bool, List[Domino]]:
    """
    Exhaustively searches all valid domino placements cell-by-cell (Brute Force).
    Returns (possible, list of ((r1, c1), (r2, c2)) dominoes).
    """
    if not (2 <= n <= 8):
        raise ValueError("n must satisfy 2 <= n <= 8")
    if missing1 == missing2:
        return False, []

    # Necessary parity/color checks before exhaustive search
    remaining = n * n - 2
    if remaining % 2 != 0:
        return False, []

    color1 = (missing1[0] + missing1[1]) % 2
    color2 = (missing2[0] + missing2[1]) % 2
    # On an even x even board, remaining black and white counts are equal iff missing squares have opposite colors
    if color1 == color2:
        return False, []

    board = [[False] * n for _ in range(n)]
    board[missing1[0]][missing1[1]] = True
    board[missing2[0]][missing2[1]] = True

    dominoes: List[Domino] = []

    def backtrack(pos: int) -> bool:
        # Advance to the first uncovered square in row-major order
        while pos < n * n and board[pos // n][pos % n]:
            pos += 1
        if pos == n * n:
            return True

        r, c = divmod(pos, n)

        # Brute-force choice 1: place horizontal domino (r, c) - (r, c + 1)
        if c + 1 < n and not board[r][c + 1]:
            board[r][c] = board[r][c + 1] = True
            dominoes.append(((r, c), (r, c + 1)))
            if backtrack(pos + 1):
                return True
            dominoes.pop()
            board[r][c] = board[r][c + 1] = False

        # Brute-force choice 2: place vertical domino (r, c) - (r + 1, c)
        if r + 1 < n and not board[r + 1][c]:
            board[r][c] = board[r + 1][c] = True
            dominoes.append(((r, c), (r + 1, c)))
            if backtrack(pos + 1):
                return True
            dominoes.pop()
            board[r][c] = board[r + 1][c] = False

        return False

    if backtrack(0):
        return True, dominoes
    return False, []


def verify_domino_tiling(n: int, m1: Cell, m2: Cell, possible: bool, dominoes: List[Domino]) -> bool:
    if not possible:
        return len(dominoes) == 0
    if len(dominoes) != (n * n - 2) // 2:
        return False
    covered = {m1, m2}
    for (r1, c1), (r2, c2) in dominoes:
        if not (0 <= r1 < n and 0 <= c1 < n and 0 <= r2 < n and 0 <= c2 < n):
            return False
        if abs(r1 - r2) + abs(c1 - c2) != 1:
            return False
        if (r1, c1) in covered or (r2, c2) in covered:
            return False
        covered.add((r1, c1))
        covered.add((r2, c2))
    return len(covered) == n * n


if __name__ == "__main__":
    for n, m1, m2 in [(4, (0, 0), (3, 3)), (4, (0, 1), (3, 2)), (3, (0, 0), (0, 1))]:
        ok, doms = tileDominoes(n, m1, m2)
        print(f"n={n}, m1={m1}, m2={m2} -> possible={ok}, count={len(doms)}, valid={verify_domino_tiling(n, m1, m2, ok, doms)}")
