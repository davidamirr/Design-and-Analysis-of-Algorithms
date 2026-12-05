"""
Interactive CLI Demo for CSE431s Recorded Presentation.
Run: python3 demo.py
"""
import json
from pathlib import Path
from run_all_tests import run_task


def main():
    data = json.loads((Path(__file__).parent / "tests" / "test_inputs.json").read_text())
    print("=" * 64)
    print("  CSE431s: Design and Analysis of Algorithms - Live Project Demo")
    print("  Ain Shams University | Computer Engineering & Software Systems")
    print("=" * 64)
    while True:
        print("\nSelect a task to demonstrate (1-8), 'a' for ALL, or 'q' to quit:")
        print("  1. Coin Removal (Greedy)")
        print("  2. Domino Tiling (Brute Force)")
        print("  3. Security Switches (Decrease & Conquer)")
        print("  4. Point Coloring (Iterative Improvement)")
        print("  5. King Arthur's Round Table (Dynamic Programming)")
        print("  6. Killing Squares (Dynamic Programming)")
        print("  7. Poisoned Wine (Divide & Conquer)")
        print("  8. Colored Tromino Tiling (Divide & Conquer)")
        choice = input("\n> ").strip().lower()
        if choice == 'q':
            break
        elif choice == 'a':
            for tid in range(1, 9):
                print("\n" + run_task(tid, data))
        elif choice.isdigit() and 1 <= int(choice) <= 8:
            print("\n" + run_task(int(choice), data))
        else:
            print("Invalid selection. Enter 1-8, 'a', or 'q'.")


if __name__ == "__main__":
    main()
