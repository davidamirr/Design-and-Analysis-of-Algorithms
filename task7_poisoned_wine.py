"""
Task 7 - Poisoned Wine
Required Technique: Divide and Conquer
Function: designWineTests(testers: int) -> tuple[bool, dict, callable]

One of 1,000 wine barrels (indexed 0..999) is poisoned.
Poison kills EXACTLY 30 days after tasting. The feast is in 5 weeks (35 days).
Tasting on Day d in {0, 1, 2, 3, 4} reveals death on Day (30 + d) <= Day 34 (before Day 35 feast).
Thus each tester yields up to 6 distinguishable outcomes:
  outcome 0: survives (never dies before feast)
  outcome 1..5: dies on Day 30, 31, 32, 33, or 34 (corresponding to tasting on Day 0..4).

Divide and Conquer Strategy:
  Choose the minimal branching factor k in {2..6} such that k^testers >= 1000:
    - testers = 10 -> k = 2 (1 tasting day, Day 0; 2^10 = 1024 >= 1000, results by Day 30)
    - testers = 8  -> k = 3 (2 tasting days, Days 0-1; 3^8 = 6561 >= 1000, results by Day 31)
    - testers = 4  -> k = 6 (5 tasting days, Days 0-4; 6^4 = 1296 >= 1000, results by Day 34)
    - testers <= 3 -> impossible (6^3 = 216 < 1000).
  Recursively DIVIDE the candidate barrel list B into k disjoint, nearly equal subsets
  B_0, B_1, ..., B_{k-1}. Tester t skips B_0 and tastes B_j on Day (j - 1) for j=1..k-1.
  CONQUER each subset B_j recursively using the remaining (t - 1) testers.
  The decoder mirrors the same recursive divide-and-conquer tree to locate the unique barrel.
"""
from typing import Callable, Dict, List, Optional, Tuple

NUM_BARRELS = 1000
POISON_DELAY_DAYS = 30
FEAST_DAY = 35
MAX_TASTING_DAYS = FEAST_DAY - POISON_DELAY_DAYS  # 5 tasting days: Day 0..4 -> results Day 30..34
MAX_OUTCOMES = MAX_TASTING_DAYS + 1               # 6 outcomes per tester


def designWineTests(testers: int) -> Tuple[bool, Dict[int, Dict[int, List[int]]], Optional[Callable]]:
    """
    Designs a Divide-and-Conquer wine testing plan for 1,000 barrels.
    Returns (possible, schedule, decoder):
      - possible: True iff `testers` can identify the poisoned barrel before Day 35.
      - schedule: dict mapping tester_id (0..testers-1) -> {day (0..k-2): sorted list of barrel IDs}.
      - decoder: function(death_days: dict[int, Optional[int]]) -> int returning the poisoned barrel ID,
                 where death_days[t] is the day tester t died (30..34) or None if survived.
    """
    if testers <= 0:
        return False, {}, None

    # Find smallest branching factor k in [2..MAX_OUTCOMES] such that k^testers >= NUM_BARRELS
    k = None
    for cand_k in range(2, MAX_OUTCOMES + 1):
        if cand_k ** testers >= NUM_BARRELS:
            k = cand_k
            break

    if k is None:
        return False, {}, None

    # schedule[tester_id][day] = list of barrels tasted by tester_id on `day`
    schedule: Dict[int, Dict[int, List[int]]] = {
        t: {d: [] for d in range(k - 1)} for t in range(testers)
    }

    # Build the Divide and Conquer partition tree
    def build_tree(barrels: List[int], tester_idx: int) -> dict:
        if len(barrels) <= 1 or tester_idx == testers:
            return {"leaf": True, "barrel": barrels[0] if barrels else None}

        # DIVIDE barrels into k disjoint, nearly equal subsets
        n = len(barrels)
        base, rem = divmod(n, k)
        subsets: List[List[int]] = []
        start = 0
        for j in range(k):
            sz = base + (1 if j < rem else 0)
            subsets.append(barrels[start:start + sz])
            start += sz

        # Tester `tester_idx` skips subsets[0] and tastes subsets[j] on Day (j - 1)
        for j in range(1, k):
            schedule[tester_idx][j - 1].extend(subsets[j])

        # CONQUER each subset recursively with remaining testers
        children = [build_tree(sub, tester_idx + 1) for sub in subsets]
        return {"leaf": False, "tester": tester_idx, "children": children}

    root = build_tree(list(range(NUM_BARRELS)), 0)

    # Sort barrel lists for clean presentation
    for t in schedule:
        for d in schedule[t]:
            schedule[t][d].sort()

    def decoder(death_days: Dict[int, Optional[int]]) -> int:
        """Recursively descend the Divide-and-Conquer tree using observed death days."""
        node = root
        while not node["leaf"]:
            t = node["tester"]
            death_day = death_days.get(t, None)
            if death_day is None:
                branch = 0  # Survived -> in subset 0
            else:
                tasting_day = death_day - POISON_DELAY_DAYS
                branch = tasting_day + 1
            node = node["children"][branch]
        return node["barrel"]

    return True, schedule, decoder


def verify_wine_plan(testers: int, possible: bool, schedule: dict, decoder: Optional[Callable]) -> bool:
    if not possible:
        return (MAX_OUTCOMES ** testers) < NUM_BARRELS and decoder is None
    # Simulate all 1,000 possible poisoned barrels!
    for poisoned in range(NUM_BARRELS):
        death_days: Dict[int, Optional[int]] = {}
        for t, day_map in schedule.items():
            death_day = None
            for d in sorted(day_map.keys()):
                if poisoned in day_map[d]:
                    death_day = POISON_DELAY_DAYS + d
                    break  # Dies from earliest poisoned tasting
            death_days[t] = death_day
        if decoder(death_days) != poisoned:
            return False
    return True


if __name__ == "__main__":
    for t in [10, 8, 4, 3]:
        ok, sched, dec = designWineTests(t)
        valid = verify_wine_plan(t, ok, sched, dec)
        days_used = len(sched[0]) if ok else 0
        print(f"testers={t} -> possible={ok}, tasting_days={days_used}, all_1000_verified={valid}")
