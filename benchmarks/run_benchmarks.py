"""Print the seven headline-check tables."""
import sys
sys.path.insert(0, ".")
from fractions import Fraction as F
from indicreason_lab.core import *  # noqa: F401,F403
from indicreason_lab import core as c

print("1. Census:", c.census())
print("2. Consistency:", {k: str(v) for k, v in c.internal_consistency().items()})
g = c.leader_gaps()
print("3. Leader gaps (pts):", [str(x) for x in g["gaps"]],
      "span", g["span"], "error ratio", float(g["error_ratio_last_first"]))
print("4. SE at 85% by unit (65949/3471/19):",
      {n: round(v, 3) for n, v in c.standard_errors(F(85)).items()})
print("5. McNemar z bounds open pair n=65949:",
      tuple(round(x, 2) for x in c.mcnemar_z_bounds(F(759, 10), F(754, 10), 65949)),
      "leader pair n=3471:",
      tuple(round(x, 2) for x in c.mcnemar_z_bounds(F(85), F(777, 10), 3471)))
print("6. Mean bounds:", {k: str(v) for k, v in c.mean_bounds().items()})
print("7. Tiers:", c.tier_pigeonhole(),
      "closing-gap toy x", round(float(c.closing_remaining_gap()), 3))
