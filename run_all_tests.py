"""
Automated Test & Verification Runner for EED461 Algorithms Project.
Runs all 8 tasks on tests/test_inputs.json and verifies every mathematical invariant.
"""
import json
import sys
from pathlib import Path

from task1_coin_removal import removeCoins, verify_coin_removal
from task2_domino_tiling import tileDominoes, verify_domino_tiling
from task3_security_switches import turnOffSwitches, verify_switches
from task4_point_coloring import colorPoints, verify_point_coloring
from task5_king_arthur import seatKnights, verify_seating
from task6_killing_squares import breakAllSquares, verify_killing_squares
from task7_poisoned_wine import designWineTests, verify_wine_plan, POISON_DELAY_DAYS
from task8_colored_tromino import tileTromino, verify_tromino_tiling


def run_task(task_id: int, data: dict) -> str:
    lines = []
    if task_id == 1:
        lines.append("=== TASK 1: COIN REMOVAL (Technique: Greedy) ===")
        for tc in data["task1_coin_removal"]:
            ok, flips = removeCoins(tc["n"], tc["coins"])
            valid = verify_coin_removal(tc["n"], tc["coins"], ok, flips)
            assert valid, f"Task 1 failed on {tc['name']}"
            lines.append(f"\n[{tc['name']}]")
            lines.append(f"  Input : n = {tc['n']}, coins = {''.join(tc['coins'])}")
            lines.append(f"  Output: possible = {ok}, flips = {flips}")
            lines.append(f"  Status: VERIFIED (PASS)")

    elif task_id == 2:
        lines.append("=== TASK 2: DOMINO TILING (Technique: Brute Force) ===")
        for tc in data["task2_domino_tiling"]:
            m1, m2 = tuple(tc["missing1"]), tuple(tc["missing2"])
            ok, doms = tileDominoes(tc["n"], m1, m2)
            valid = verify_domino_tiling(tc["n"], m1, m2, ok, doms)
            assert valid, f"Task 2 failed on {tc['name']}"
            lines.append(f"\n[{tc['name']}]")
            lines.append(f"  Input : n = {tc['n']}, missing1 = {m1}, missing2 = {m2}")
            preview = str(doms[:5])[:-1] + ", ...]" if len(doms) > 5 else str(doms)
            lines.append(f"  Output: possible = {ok}, domino_count = {len(doms)}")
            lines.append(f"  Sample: {preview}")
            lines.append(f"  Status: VERIFIED (PASS)")

    elif task_id == 3:
        lines.append("=== TASK 3: SECURITY SWITCHES (Technique: Decrease & Conquer) ===")
        for tc in data["task3_security_switches"]:
            moves, toggles = turnOffSwitches(tc["n"])
            valid = verify_switches(tc["n"], moves, toggles)
            assert valid, f"Task 3 failed on {tc['name']}"
            lines.append(f"\n[{tc['name']}]")
            lines.append(f"  Input : n = {tc['n']}")
            seq_str = str(toggles) if len(toggles) <= 22 else str(toggles[:16])[:-1] + ", ...]"
            lines.append(f"  Output: minMoves = {moves}, toggles = {seq_str}")
            lines.append(f"  Status: VERIFIED (PASS)")

    elif task_id == 4:
        lines.append("=== TASK 4: POINT COLORING (Technique: Iterative Improvement) ===")
        for tc in data["task4_point_coloring"]:
            pts = [tuple(p) for p in tc["points"]]
            colors = colorPoints(len(pts), pts)
            valid = verify_point_coloring(pts, colors)
            assert valid, f"Task 4 failed on {tc['name']}"
            lines.append(f"\n[{tc['name']}]")
            lines.append(f"  Input : n = {len(pts)}, points = {pts[:6]}{'...' if len(pts)>6 else ''}")
            lines.append(f"  Output: colors = {''.join(colors)} (B={colors.count('B')}, W={colors.count('W')})")
            lines.append(f"  Status: VERIFIED (all horizontal & vertical lines balanced, PASS)")

    elif task_id == 5:
        lines.append("=== TASK 5: KING ARTHUR'S ROUND TABLE (Technique: Dynamic Programming) ===")
        for tc in data["task5_king_arthur"]:
            n = tc["n"]
            mat = [[False] * n for _ in range(n)]
            for u, v in tc["edges"]:
                mat[u][v] = mat[v][u] = True
            seating = seatKnights(n, mat)
            valid = verify_seating(n, mat, seating)
            assert valid, f"Task 5 failed on {tc['name']}"
            lines.append(f"\n[{tc['name']}]")
            lines.append(f"  Input : n = {n}, mutual_friend_pairs = {len(tc['edges'])}")
            lines.append(f"  Output: seating = {seating} (circular: {seating[-1]} <-> {seating[0]})")
            lines.append(f"  Status: VERIFIED (PASS)")

    elif task_id == 6:
        lines.append("=== TASK 6: KILLING SQUARES (Technique: Dynamic Programming) ===")
        for tc in data["task6_killing_squares"]:
            n = tc["n"]
            removed = breakAllSquares(n)
            valid = verify_killing_squares(n, removed)
            assert valid, f"Task 6 failed on {tc['name']}"
            total_sq = n * (n + 1) * (2 * n + 1) // 6
            lines.append(f"\n[{tc['name']}]")
            lines.append(f"  Input : n = {n} ({2*n*(n+1)} toothpicks, {total_sq} squares of all sizes)")
            lines.append(f"  Output: min_removed = {len(removed)}, toothpicks = {removed}")
            lines.append(f"  Status: VERIFIED (all {total_sq} squares broken, PASS)")

    elif task_id == 7:
        lines.append("=== TASK 7: POISONED WINE (Technique: Divide & Conquer) ===")
        for tc in data["task7_poisoned_wine"]:
            t = tc["testers"]
            ok, sched, dec = designWineTests(t)
            valid = verify_wine_plan(t, ok, sched, dec)
            assert valid, f"Task 7 failed on {tc['name']}"
            lines.append(f"\n[{tc['name']}]")
            lines.append(f"  Input : testers = {t}, barrels = 1000, feast_day = 35, poison_delay = 30")
            if ok:
                days = len(sched[0])
                p = tc["sample_poisoned"]
                death_days = {}
                for tid, dmap in sched.items():
                    dd = None
                    for d in sorted(dmap):
                        if p in dmap[d]:
                            dd = POISON_DELAY_DAYS + d
                            break
                    death_days[tid] = dd
                decoded = dec(death_days)
                lines.append(f"  Output: possible = True, tasting_days = {days}, result_by = Day {29 + days}")
                lines.append(f"  Decode: poisoned={p} -> decoded={decoded} (all 1000 barrels verified)")
            else:
                lines.append(f"  Output: possible = False (max capacity 6^{t} = {6**t} < 1000)")
            lines.append(f"  Status: VERIFIED (PASS)")

    elif task_id == 8:
        lines.append("=== TASK 8: COLORED TROMINO TILING (Technique: Divide & Conquer) ===")
        for tc in data["task8_colored_tromino"]:
            n, mr, mc = tc["n"], tc["missingRow"], tc["missingCol"]
            tiles = tileTromino(n, mr, mc)
            valid = verify_tromino_tiling(n, mr, mc, tiles)
            assert valid, f"Task 8 failed on {tc['name']}"
            c_counts = {c: sum(1 for x in tiles if x["color"] == c) for c in ("R", "G", "B")}
            lines.append(f"\n[{tc['name']}]")
            lines.append(f"  Input : n = {n} ({1<<n}x{1<<n} board), missing = ({mr}, {mc})")
            lines.append(f"  Output: total_trominoes = {len(tiles)}, color_counts = {c_counts}")
            lines.append(f"  Sample: {tiles[0]}, {tiles[1]}")
            lines.append(f"  Status: VERIFIED (0 adjacent color conflicts, PASS)")

    return "\n".join(lines)


def main():
    data = json.loads((Path(__file__).parent / "tests" / "test_inputs.json").read_text())
    if len(sys.argv) > 1:
        tid = int(sys.argv[1])
        print(run_task(tid, data))
    else:
        for tid in range(1, 9):
            print(run_task(tid, data))
            print()


if __name__ == "__main__":
    main()
