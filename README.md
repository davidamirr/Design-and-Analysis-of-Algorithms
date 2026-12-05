# CSE431s: Design and Analysis of Algorithms — Course Project

**Ain Shams University — Faculty of Engineering**  
**Computer Engineering and Software Systems Program · 2026/2027**

## Overview

This repository contains complete Python implementations, structured test suites, and automated invariant verifiers for all eight algorithmic problems in the **CSE431s: Design and Analysis of Algorithms** course project. Every task strictly adheres to its assigned algorithmic design paradigm and runs using only the Python 3 standard library.

## Tasks & Complexity Summary

| # | Task | Required Technique | Function Signature | Time Complexity | Space Complexity |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | Coin Removal | Greedy | `removeCoins(n, coins)` | $O(n)$ | $O(n)$ |
| 2 | Domino Tiling | Brute Force | `tileDominoes(n, missing1, missing2)` | $O(2^{n^2/2})$ | $O(n^2)$ |
| 3 | Security Switches | Decrease and Conquer | `turnOffSwitches(n)` | $\Theta(2^n)$ | $\Theta(2^n)$ |
| 4 | Point Coloring | Iterative Improvement | `colorPoints(n, points)` | $O(n^2)$ | $O(n)$ |
| 5 | King Arthur's Round Table | Dynamic Programming | `seatKnights(n, friends)` | $O(n^2 \cdot 2^n)$ | $O(n \cdot 2^n)$ |
| 6 | Killing Squares | Dynamic Programming | `breakAllSquares(n)` | $O(R \cdot n)$ | $O(R)$ |
| 7 | Poisoned Wine | Divide and Conquer | `designWineTests(testers)` | $O(B \cdot T)$ / $O(T)$ | $O(B \cdot T)$ |
| 8 | Colored Tromino Tiling | Divide and Conquer | `tileTromino(n, missingRow, missingCol)` | $\Theta(4^n)$ | $\Theta(4^n)$ |

## Team Members & Responsibilities

| Student Name | Student ID | Responsibilities |
| :--- | :---: | :--- |
| **David Amir Mahrous** | 2300228 | Task 1 (Coin Removal), Task 8 (Colored Tromino Tiling), Project Integration & Demo Runner |
| **Micheal Ehab Tawfik** | 2300916 | Task 2 (Domino Tiling), Task 7 (Poisoned Wine) |
| **Youssef Kamel Ibrahim** | 2300651 | Task 3 (Security Switches), Automated Test Suite & Complexity Verification |
| **Kirollos Elkess Antonious** | 2300411 | Task 4 (Point Coloring), Algorithm Diagrams & Visual Figures |
| **Kerolos Nady Azmy** | 2300375 | Task 5 (King Arthur's Round Table), Technical Report Compilation |
| **George Wanis Ayed** | 2300280 | Task 6 (Killing Squares), Presentation & Demo Preparation |

## Repository Structure

```text
.
├── task1_coin_removal.py       # Task 1 — Greedy
├── task2_domino_tiling.py      # Task 2 — Brute Force
├── task3_security_switches.py  # Task 3 — Decrease and Conquer
├── task4_point_coloring.py     # Task 4 — Iterative Improvement
├── task5_king_arthur.py        # Task 5 — Dynamic Programming (Held-Karp Bitmask DP)
├── task6_killing_squares.py    # Task 6 — Dynamic Programming (Memoized Hitting-Set DP)
├── task7_poisoned_wine.py      # Task 7 — Divide and Conquer
├── task8_colored_tromino.py    # Task 8 — Divide and Conquer (3-Coloring)
├── tests/
│   └── test_inputs.json        # Structured test cases (3–4 cases per task)
├── run_all_tests.py            # Automated execution & invariant verification suite
├── demo.py                     # Interactive CLI demo runner
└── README.md
```

## Usage

Requires **Python 3.8+** (standard library only — no external packages needed).

```bash
# Run all 8 tasks and verify every test case and invariant
python3 run_all_tests.py

# Run verification for a single task (1–8)
python3 run_all_tests.py 8

# Launch the interactive CLI demo
python3 demo.py
```
