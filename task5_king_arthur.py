"""
Task 5 - King Arthur's Round Table
Required Technique: Dynamic Programming (Held-Karp Bitmask DP for Hamiltonian Cycle)
Function: seatKnights(n: int, friends: list[list[bool]]) -> list[int]

Given n > 2 knights with symmetric friendship matrix where every knight has
at least n/2 friends (Dirac's theorem guarantees a Hamiltonian cycle), find a
valid circular seating using Bitmask Dynamic Programming.
  State: dp[mask][u] = True iff there is a valid path starting at knight 0,
         visiting exactly the subset `mask` (with bit 0 set), and ending at knight u.
  Parent table reconstructs the circular seating.
"""
from typing import List


def seatKnights(n: int, friends: List[List[bool]]) -> List[int]:
    """
    Returns a 0-indexed list of length n representing a valid circular seating
    around the Round Table so every adjacent pair (including last and first) are friends.
    """
    if n <= 2:
        raise ValueError("n must be > 2")
    if len(friends) != n or any(len(row) != n for row in friends):
        raise ValueError("friends must be an n x n matrix")

    full_mask = (1 << n) - 1
    # parent[mask][u] = predecessor of u on a valid path from 0 covering `mask`, or -1
    parent = [[-1] * n for _ in range(1 << n)]
    # Sentinel: -2 marks the start state (mask = 1, u = 0)
    parent[1][0] = -2

    # Iterate over all subsets containing knight 0
    for mask in range(1, 1 << n, 2):
        row = parent[mask]
        for u in range(n):
            if row[u] == -1:
                continue
            # Try extending path from u to an unvisited friend v
            for v in range(1, n):
                if not (mask & (1 << v)) and friends[u][v]:
                    nmask = mask | (1 << v)
                    if parent[nmask][v] == -1:
                        parent[nmask][v] = u

    # Find an ending knight u that can close the cycle back to knight 0
    end_knight = -1
    for u in range(1, n):
        if parent[full_mask][u] != -1 and friends[u][0]:
            end_knight = u
            break

    if end_knight == -1:
        return []  # No valid circular seating exists

    # Reconstruct circular seating via parent pointers
    seating: List[int] = []
    mask = full_mask
    curr = end_knight
    while curr != -2:
        seating.append(curr)
        prev = parent[mask][curr]
        mask ^= (1 << curr)
        curr = prev

    seating.reverse()
    return seating


def verify_seating(n: int, friends: List[List[bool]], seating: List[int]) -> bool:
    if len(seating) != n or set(seating) != set(range(n)):
        return False
    for i in range(n):
        u = seating[i]
        v = seating[(i + 1) % n]
        if not friends[u][v] or not friends[v][u]:
            return False
    return True


if __name__ == "__main__":
    # 4-knight cycle
    f4 = [
        [False, True, False, True],
        [True, False, True, False],
        [False, True, False, True],
        [True, False, True, False],
    ]
    s = seatKnights(4, f4)
    print(f"n=4 -> seating={s}, valid={verify_seating(4, f4, s)}")
