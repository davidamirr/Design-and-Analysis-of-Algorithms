"""
Task 1 - Coin Removal
Required Technique: Greedy
Function: removeCoins(n: int, coins: list[str]) -> tuple[bool, list[int]]

A line of n coins shows 'H' (heads) or 'T' (tails).
A move removes any 'H' coin and flips its immediate original neighbors (if still present).
Theorem: A row of coins can be cleared if and only if the number of 'H' coins is ODD.
Greedy Strategy:
  Scan left-to-right; whenever we reach the leftmost remaining 'H' at index i,
  remove index i (flipping original neighbors i-1 and i+1 if present).
  Because every coin to the left of i was 'T' (and unremoved), flipping i-1 turns it
  into 'H', triggering an immediate leftward greedy cascade i-1, i-2, ..., down to the
  start of the current segment, while flipping i+1 preserves odd 'H' parity in the suffix.
"""
from typing import List, Tuple


def removeCoins(n: int, coins: List[str]) -> Tuple[bool, List[int]]:
    """
    Determine whether the coin row can be cleared and return a valid 0-indexed
    removal sequence using a Greedy algorithm.
    """
    if n == 0:
        return True, []
    if len(coins) != n:
        raise ValueError(f"Expected {n} coins, got {len(coins)}")

    state = [c.upper() for c in coins]
    heads_count = sum(1 for c in state if c == 'H')

    # Necessary and sufficient condition: odd number of heads
    if heads_count % 2 == 0:
        return False, []

    flips: List[int] = []
    # Track the start of the current uncleared segment of tails
    seg_start = 0

    for i in range(n):
        if state[i] == 'H':
            # Greedily remove the leftmost heads-up coin at index i
            state[i] = '.'
            flips.append(i)

            # Flip right neighbor if present
            if i + 1 < n and state[i + 1] != '.':
                state[i + 1] = 'T' if state[i + 1] == 'H' else 'H'

            # Flipping left neighbor turns the preceding 'T' into 'H',
            # allowing an immediate greedy leftward cascade back to seg_start
            for j in range(i - 1, seg_start - 1, -1):
                state[j] = 'H'  # flipped from 'T' by removal of j+1
                state[j] = '.'  # immediately removed
                flips.append(j)

            seg_start = i + 1

    return True, flips


def verify_coin_removal(n: int, coins: List[str], possible: bool, flips: List[int]) -> bool:
    """Simulate the removal sequence to independently verify correctness."""
    state = [c.upper() for c in coins]
    heads_count = sum(1 for c in state if c == 'H')
    if not possible:
        return heads_count % 2 == 0 and len(flips) == 0
    if len(flips) != n:
        return False
    for idx in flips:
        if idx < 0 or idx >= n or state[idx] != 'H':
            return False
        state[idx] = '.'
        if idx - 1 >= 0 and state[idx - 1] != '.':
            state[idx - 1] = 'T' if state[idx - 1] == 'H' else 'H'
        if idx + 1 < n and state[idx + 1] != '.':
            state[idx + 1] = 'T' if state[idx + 1] == 'H' else 'H'
    return all(c == '.' for c in state)


if __name__ == "__main__":
    samples = [
        (5, ['T', 'H', 'T', 'H', 'H']),
        (6, ['T', 'H', 'H', 'T', 'H', 'H']),
        (4, ['T', 'T', 'T', 'H']),
    ]
    for n, c in samples:
        ok, seq = removeCoins(n, c)
        print(f"n={n}, coins={''.join(c)} -> possible={ok}, flips={seq}, valid={verify_coin_removal(n, c, ok, seq)}")
