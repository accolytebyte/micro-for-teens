"""Recompute every numeric table in content/ and assert the economics lesson still holds.
Tables are found by their Table: id. Exit code 1 on any failure."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "build"))
from parse import load_all  # noqa: E402

T = {}
for sess in load_all(Path(__file__).resolve().parent.parent / "content"):
    for s in sess["slides"]:
        if s.get("table_id"):
            T[s["table_id"]] = s["table"]


def num(x):
    m = re.search(r"-?\d[\d,]*\.?\d*", x)
    return float(m.group().replace(",", "")) if m else None


def col(t, i):
    return [num(r[i]) for r in t[1:]]


fails = []


def check(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


# S02 pizza: extra points fall; totals are running sums; buy 4 at Rs 50
mu, tot = col(T["pizza_mu"], 1), col(T["pizza_mu"], 2)
check(all(a > b for a, b in zip(mu, mu[1:])), "pizza: extra points strictly fall")
check(all(abs(sum(mu[:i + 1]) - tot[i]) < 1e-9 for i in range(len(mu))), "pizza: totals = running sum")
check(sum(m > 50 for m in mu) == 4 and sum(m > 40 for m in mu) == 5, "pizza: buy 4 at Rs 50, 5 at Rs 40")
check(mu[-1] < 0 and tot.index(max(tot)) == 7, "pizza: slice 9 negative, total peaks at slice 8")
check(all(m not in (50, 40, 30) for m in mu), "pizza: no slice value ties a quoted price")

# S03 mango market: demand falls, supply rises, meet at Rs 40; gaps 45 and 60
m = T["mango_market"]
p, d, s = col(m, 0), col(m, 1), col(m, 2)
check(all(a > b for a, b in zip(d, d[1:])) and all(a < b for a, b in zip(s, s[1:])), "mango: demand down, supply up")
eq = [pp for pp, dd, ss in zip(p, d, s) if dd == ss]
check(eq == [40], "mango: market price Rs 40")
check(s[p.index(60)] - d[p.index(60)] == 45 and d[p.index(20)] - s[p.index(20)] == 60, "mango: 45 left over, 60 short")

# S04 cooks: extra column, falling extra after cook 2, negative 6th, average rule
c = T["cooks"]
out, extra = col(c, 1), col(c, 2)
check(all(abs(out[i] - (out[i - 1] if i else 0) - extra[i]) < 1e-9 for i in range(len(out))), "cooks: extra = difference")
check(extra[-1] < 0, "cooks: 6th cook lowers output")
a = T["avg_extra"]
n, q, av, ex = col(a, 0), col(a, 1), col(a, 2), col(a, 3)
check(all(abs(q[i] / n[i] - av[i]) < 0.05 for i in range(len(n))), "avg_extra: average = pizzas / cooks")
check(all((ex[i] > av[i - 1]) == (av[i] > av[i - 1]) for i in range(1, len(n)) if ex[i] != av[i - 1]),
      "avg_extra: extra above average raises average")
check(abs(60 / 10 - 6) < 1e-9 and 72 / 11 > 6 > 62 / 11, "cricket: run rate up with 12, down with 2")

# S05 costs and rainy day
sc = T["stall_costs"]
qq, fc, vc, tc = col(sc, 0), col(sc, 1), col(sc, 2), col(sc, 3)
check(all(f + v == t for f, v, t in zip(fc, vc, tc)), "costs: fixed + variable = total")
acs = [t / x for t, x in zip(tc, qq)]
check(acs[0] > acs[1] > acs[2] < acs[3], "costs: cost per pizza falls then rises")
check(round(acs[0]) == 70 and round(acs[1]) == 50 and round(acs[2]) == 47 and round(acs[3]) == 50, "costs: per-pizza values")
check((1700 - 1100) / 10 == 60, "costs: extra cost from 30 to 40 is Rs 60 each")
open_res, shut_res = 20 * 45 - 700 - 300, -300
check(open_res == -100 and open_res > shut_res, "rainy day: open loses 100 < shut 300")
check(20 * 30 - 700 - 300 == -400 < shut_res, "rainy day at Rs 30: shut is better")

# S07 monopoly revenue table
mr = T["monopoly_revenue"]
pr, sold, rev, extra = col(mr, 0), col(mr, 1), col(mr, 2), col(mr, 3)
check(all(pp * ss == rr for pp, ss, rr in zip(pr, sold, rev)), "monopoly: money in = price x sold")
check(all(rev[i] - (rev[i - 1] if i else 0) == extra[i] for i in range(len(rev))), "monopoly: extra money = difference")
check(all(e < pp for e, pp in zip(extra[1:], pr[1:])), "monopoly: extra money < price")
profit = [r - 30 * s_ for r, s_ in zip(rev, sold)]
check(profit.index(max(profit)) == 3 and max(profit) == 160, "monopoly: best is 4 units, profit 160")
check((60 - 30) + (50 - 30) + (40 - 30) == 60, "monopoly: lost value Rs 60")

# S08 two-part price
vals = col(T["park"], 1)
plan_a = 3 * 60 - 3 * 20
rides_b = sum(v > 20 for v in vals)          # strictly worth more than the ride price: no ties
fee = 195
asha_gain = sum(vals[:rides_b]) - 20 * rides_b - fee
plan_b = fee + 20 * rides_b - 20 * rides_b
check(sum(v >= 60 for v in vals) == 3 and plan_a == 120, "park: plan A profit 120")
check(all(v != 20 and v != 60 for v in vals), "park: no ride value ties a price")
check(rides_b == 4 and asha_gain == 10 and plan_b == 195 > plan_a, "park: plan B profit 195, Asha still gains 10")


def best_separate(t, cost=(0, 0)):
    vals_ = [[num(x) for x in r[1:]] for r in t[1:]]
    total = 0
    for j in range(len(vals_[0])):
        col_ = [v[j] for v in vals_]
        total += max((p_ - cost[j]) * sum(v >= p_ for v in col_) for p_ in col_)
    return total, vals_


sep, v = best_separate(T["bundle_works"])
bund = min(sum(r) for r in v) * len(v)
check(sep == 400 and bund == 440, "bundle works: 400 separate vs 440 bundle")
sep, v = best_separate(T["bundle_fails"])
bund = max(b * sum(sum(r) >= b for r in v) for b in [sum(r) for r in v])
check(sep == 420 and bund == 420, "bundle fails: 420 vs 420")
sep, v = best_separate(T["mixed_bundle"], cost=(25, 15))
pure = 4 * (100 - 40)
# buyers pick the option with the largest (value - price) >= 0; burger 89, fries 89, combo 100
opts = {"burger": (89, 25), "fries": (89, 15), "combo": (100, 40)}
mixed = 0
for b, fr in v:
    worth = {"burger": b, "fries": fr, "combo": b + fr}
    best = max(opts, key=lambda k: worth[k] - opts[k][0])
    if worth[best] - opts[best][0] >= 0:
        mixed += opts[best][0] - opts[best][1]
check(sep == 160 and pure == 240 and mixed == 258, "mixed bundle: 160 < 240 < 258")

# S09 games: dominant strategies and prisoners' dilemma
g = {"AA": (2, 2), "AB": (4, 1), "BA": (1, 4), "BB": (3, 3)}
check(g["AA"][0] > g["BA"][0] and g["AB"][0] > g["BB"][0] and g["BB"][0] > g["AA"][0], "grade game: ALPHA dominant, BB better")
check(abs(3 / (1 - 0.5) - (4 + 2 * 0.5 / (1 - 0.5))) < 1e-9, "repeated game: threshold p = 1/2")
ca = [[num(x) for x in re.findall(r"\d+", r[1] + " " + r[2])] for r in T["cola_ads"][1:]]
check(ca[0][0] > ca[1][0] and ca[0][2] > ca[1][2] and ca[1][2] > ca[0][0], "cola: advertising dominant, both worse off")
co = [[num(x) for x in re.findall(r"\d+", r[1] + " " + r[2])] for r in T["console"][1:]]
check(co[1][0] > co[0][0] and co[1][2] > co[0][2], "console: Sony low dominant")
check(co[0][3] > co[0][1] and co[1][3] > co[1][1], "console: Microsoft low dominant")
check(co[1][2] + co[1][3] < co[0][0] + co[0][1], "console: both low is worse than both high")

# S10 pond
pond = T["pond"]
tot = col(pond, 3)
check(all(num(r[1]) + num(r[2]) == num(r[3]) for r in pond[1:]), "pond: totals add up")
check(tot.index(max(tot)) == 1, "pond: filter gives the largest total")
check(500 - (400 - 200) == 300 > 200, "pond: village pays up to 300 > filter cost 200")

# S11 signal range
check(40000 * 2.5 == 100000 and 20000 * 5 == 100000, "signal: separating range 2.5 to 5 years")
check(0.5 * 10000 + 0.5 * 4000 == 7000, "lemons: average phone worth 7000 to buyers")
check(9000 > 7000 > 3000 and 10000 > 9000 and 4000 > 3000, "lemons: buyers value phones above sellers; good sellers exit at 7000")

print()
if fails:
    print(f"{len(fails)} number checks FAILED")
    sys.exit(1)
print("All number checks passed.")
