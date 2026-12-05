"""
Task 8 - Colored Tromino Tiling
Required Technique: Divide and Conquer
Function: tileTromino(n: int, missingRow: int, missingCol: int) -> list[dict]

Given a 2^n x 2^n board (n > 1) with one missing square, tile every remaining
square with non-overlapping right trominoes using only 3 colors ('R', 'G', 'B')
such that no two trominoes sharing an edge have the same color.

Divide and Conquer Algorithm & 3-Coloring Proof:
  1. Divide the 2^k x 2^k board into four 2^(k-1) x 2^(k-1) quadrants.
  2. Base case (s == 2): Place the single leaf tromino covering the 3 non-missing
     cells of the 2x2 block at block-coordinates (r//2, c//2). Assign it color
     'R' if (r//2 + c//2) is even, else 'G' (checkerboard 2-coloring of 2x2 blocks).
  3. Recursive step (s >= 4): Place a center tromino covering the 3 inner corners
     of the 3 quadrants without the hole, and assign it color 'B'.
     Then recursively tile and color all 4 quadrants.
  Why this is ALWAYS a valid 3-coloring:
    - Adjacent 2x2 blocks have opposite parity, so no two leaf trominoes ('R'/'G')
      can ever share an edge with the same color.
    - Every center tromino (s >= 4) occupies 3 of the 4 center cells of a >= 4x4
      sub-board and never touches its outer boundary; therefore no two 'B' center
      trominoes ever share an edge!
"""
from typing import Dict, List, Tuple

COLOR_NAMES = ['R', 'G', 'B']


def tileTromino(n: int, missingRow: int, missingCol: int) -> List[Dict]:
    """
    Returns a list of Tromino dicts:
      {"id": int, "cells": [(r1, c1), (r2, c2), (r3, c3)], "color": 'R'|'G'|'B'}
    """
    if n <= 1:
        raise ValueError("n must satisfy n > 1")
    size = 1 << n
    if not (0 <= missingRow < size and 0 <= missingCol < size):
        raise ValueError(f"Missing cell ({missingRow}, {missingCol}) out of bounds for {size}x{size} board")

    tiles: List[Dict] = []

    def divide_and_conquer(r: int, c: int, s: int, hr: int, hc: int) -> None:
        if s == 2:
            # Base case: leaf tromino inside a 2x2 block -> checkerboard color 'R' or 'G'
            color = COLOR_NAMES[((r // 2) + (c // 2)) % 2]
            cells = [
                (r + dr, c + dc)
                for dr in (0, 1)
                for dc in (0, 1)
                if (r + dr, c + dc) != (hr, hc)
            ]
            tiles.append({"id": len(tiles), "cells": cells, "color": color})
            return

        half = s // 2
        # Quadrant index: 0=TL, 1=TR, 2=BL, 3=BR
        quad = (0 if hr < r + half else 2) + (0 if hc < c + half else 1)
        centers = [
            (r + half - 1, c + half - 1),
            (r + half - 1, c + half),
            (r + half, c + half - 1),
            (r + half, c + half),
        ]

        # Place center tromino across the 3 quadrants not containing the hole -> color 'B'
        center_cells = [centers[q] for q in range(4) if q != quad]
        tiles.append({"id": len(tiles), "cells": center_cells, "color": COLOR_NAMES[2]})

        # Conquer all 4 quadrants recursively
        q_origins = [(r, c), (r, c + half), (r + half, c), (r + half, c + half)]
        for q in range(4):
            qr, qc = q_origins[q]
            if q == quad:
                divide_and_conquer(qr, qc, half, hr, hc)
            else:
                cr, cc = centers[q]
                divide_and_conquer(qr, qc, half, cr, cc)

    divide_and_conquer(0, 0, size, missingRow, missingCol)
    return tiles


def verify_tromino_tiling(n: int, mr: int, mc: int, tiles: List[Dict]) -> bool:
    size = 1 << n
    expected_tiles = (size * size - 1) // 3
    if len(tiles) != expected_tiles:
        return False
    board_id = [[-1] * size for _ in range(size)]
    board_col = [[None] * size for _ in range(size)]
    board_id[mr][mc] = -2

    for t in tiles:
        cells = t["cells"]
        col = t["color"]
        if len(cells) != 3 or col not in COLOR_NAMES:
            return False
        # Check L-shape (bounding box 2x2)
        rs = [p[0] for p in cells]
        cs = [p[1] for p in cells]
        if max(rs) - min(rs) != 1 or max(cs) - min(cs) != 1:
            return False
        for r, c in cells:
            if not (0 <= r < size and 0 <= c < size) or board_id[r][c] != -1:
                return False
            board_id[r][c] = t["id"]
            board_col[r][c] = col

    # Check every cell covered and no edge-adjacent trominoes share a color
    for r in range(size):
        for c in range(size):
            if board_id[r][c] == -1:
                return False
            if board_id[r][c] == -2:
                continue
            for dr, dc in ((0, 1), (1, 0)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < size and 0 <= nc < size and board_id[nr][nc] >= 0:
                    if board_id[r][c] != board_id[nr][nc] and board_col[r][c] == board_col[nr][nc]:
                        return False
    return True


if __name__ == "__main__":
    for n, mr, mc in [(2, 0, 0), (3, 2, 5), (4, 7, 7)]:
        ts = tileTromino(n, mr, mc)
        print(f"n={n} ({1<<n}x{1<<n}), hole=({mr},{mc}) -> tiles={len(ts)}, valid={verify_tromino_tiling(n, mr, mc, ts)}")
