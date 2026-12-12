"""
Task 3 - Security Switches (Baguenaudier / Chinese Rings)
Required Technique: Decrease and Conquer
Function: turnOffSwitches(n: int) -> tuple[int, list[int]]

Switches are 1-indexed from left (1) to right (n). Switch n (rightmost) may be toggled
at any time. Switch i (1 <= i < n) may be toggled iff switch i+1 is ON and all switches
i+2..n are OFF.
Decrease and Conquer Recurrence:
  To turn OFF the rightmost k switches (from all ON to all OFF):
    1. Turn OFF the rightmost k-2 switches -> state: [1, 1, 0, ..., 0]
    2. Toggle the leftmost of these k switches (index n - k + 1) -> [0, 1, 0, ..., 0]
    3. Turn ON the rightmost k-2 switches -> [0, 1, 1, ..., 1]
    4. Turn OFF the rightmost k-1 switches -> [0, 0, 0, ..., 0]
  Minimum moves: M(0)=0, M(1)=1, M(k) = M(k-1) + 2*M(k-2) + 1 = floor((2^(k+1) - 1) / 3).
"""
from typing import List, Tuple


def turnOffSwitches(n: int) -> Tuple[int, List[int]]:
    """
    Returns (minMoves, toggles) where toggles is the 1-indexed sequence of
    switches toggled (1 = leftmost, n = rightmost) to turn all n switches off.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0, []

    toggles: List[int] = []

    def turn_off(k: int) -> None:
        """Turn off the rightmost k switches (currently all ON)."""
        if k <= 0:
            return
        if k == 1:
            toggles.append(n)  # rightmost switch
            return
        # Decrease problem size to k-2 and k-1
        turn_off(k - 2)
        toggles.append(n - k + 1)
        turn_on(k - 2)
        turn_off(k - 1)

    def turn_on(k: int) -> None:
        """Turn on the rightmost k switches (currently all OFF) — exact reverse of turn_off."""
        if k <= 0:
            return
        if k == 1:
            toggles.append(n)
            return
        turn_on(k - 1)
        turn_off(k - 2)
        toggles.append(n - k + 1)
        turn_on(k - 2)

    turn_off(n)
    return len(toggles), toggles


def verify_switches(n: int, min_moves: int, toggles: List[int]) -> bool:
    expected = ((1 << (n + 1)) - 1) // 3
    if min_moves != expected or len(toggles) != expected:
        return False
    state = [1] * n  # 0-based internal array; switch idx = s - 1
    for s in toggles:
        idx = s - 1
        if idx < 0 or idx >= n:
            return False
        if idx != n - 1:
            if state[idx + 1] != 1:
                return False
            if any(state[j] != 0 for j in range(idx + 2, n)):
                return False
        state[idx] ^= 1
    return all(v == 0 for v in state)


if __name__ == "__main__":
    for n in [1, 3, 4, 5]:
        m, seq = turnOffSwitches(n)
        print(f"n={n} -> minMoves={m}, toggles={seq}, valid={verify_switches(n, m, seq)}")
