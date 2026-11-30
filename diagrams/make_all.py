"""Draw every course diagram in one consistent style. Run: python3 diagrams/make_all.py"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)

NAVY, TEAL, ORANGE, PURPLE, GREEN, GREY = "#1F2A44", "#1A9E8F", "#F26B3A", "#8E44AD", "#2E9E4F", "#9CA3AF"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 15, "axes.edgecolor": NAVY, "axes.labelcolor": NAVY,
    "xtick.color": NAVY, "ytick.color": NAVY, "axes.spines.top": False, "axes.spines.right": False,
    "axes.linewidth": 2, "figure.facecolor": "#FFF8F0", "axes.facecolor": "#FFF8F0", "savefig.facecolor": "#FFF8F0",
})


def fig(w=6.4, h=4.6):
    f, ax = plt.subplots(figsize=(w, h), dpi=150)
    return f, ax


def save(f, name):
    f.tight_layout()
    f.savefig(OUT / f"{name}.png")
    plt.close(f)


def axes_pq(ax, xlabel="Quantity (how many)", ylabel="Price (Rs)"):
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


# 1. Graph reading basics: mango price table
def graph_basics():
    f, ax = fig()
    prices, qty = [80, 60, 40, 20], [10, 20, 30, 40]
    ax.plot(qty, prices, "o-", color=TEAL, lw=3, ms=10)
    for q, p in zip(qty, prices):
        ax.annotate(f"Rs {p}: {q} kg", (q, p), textcoords="offset points", xytext=(8, 6), color=NAVY, fontsize=13)
    ax.set_xlim(0, 52)
    ax.set_ylim(0, 95)
    axes_pq(ax, "Mangoes bought (kg)", "Price per kg (Rs)")
    ax.set_title("Price goes UP the side.  Amount goes ALONG the bottom.", fontsize=13, color=NAVY)
    save(f, "graph_basics")


# 2. Shift vs movement along
def shift_vs_move():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4.4), dpi=150)
    for ax in (a1, a2):
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.set_xticks([])
        ax.set_yticks([])
        axes_pq(ax, "Quantity (Q)", "Price (P)")
    a1.plot([1, 9], [9, 1], color=TEAL, lw=3)
    a1.text(9.1, 1.2, "D", fontsize=16, color=NAVY, weight="bold")
    a2.text(7.1, 1.2, "D1", fontsize=16, color=NAVY, weight="bold")
    a2.text(9.1, 3.2, "D2", fontsize=16, color=PURPLE, weight="bold")
    a1.annotate("", xy=(6.5, 3.5), xytext=(3.5, 6.5), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=3))
    a1.set_title("Price changes:\nslide ALONG the line", fontsize=13, color=NAVY)
    a2.plot([1, 7], [7, 1], color=TEAL, lw=3)
    a2.plot([3, 9], [9, 3], color=PURPLE, lw=3, ls="--")
    a2.annotate("", xy=(6, 6), xytext=(4, 4), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=3))
    a2.set_title("Something else changes:\nthe WHOLE line moves", fontsize=13, color=NAVY)
    save(f, "shift_vs_move")


# 3. Pizza satisfaction points chart
def mu_chart():
    f, ax = fig()
    mu = [100, 90, 70, 60, 45, 38, 25, 10, -10]
    colors = [TEAL if m >= 50 else (ORANGE if m >= 0 else PURPLE) for m in mu]
    ax.bar(range(1, 10), mu, color=colors)
    ax.axhline(50, color=NAVY, ls="--", lw=2)
    ax.text(9.4, 53, "Price Rs 50", ha="right", color=NAVY, fontsize=13)
    ax.axhline(0, color=NAVY, lw=1)
    ax.set_xticks(range(1, 10))
    ax.set_xlabel("Slice number")
    ax.set_ylabel("Satisfaction points")
    save(f, "mu_chart")


# 4. Demand curve from class survey (sample data)
SURVEY = [(80, 4), (60, 10), (40, 20), (20, 34)]


def demand_survey():
    f, ax = fig()
    p = [x[0] for x in SURVEY]
    q = [x[1] for x in SURVEY]
    ax.plot(q, p, "o-", color=TEAL, lw=3, ms=11)
    for qq, pp in zip(q, p):
        ax.annotate(f"{qq} hands", (qq, pp), textcoords="offset points", xytext=(8, 6), fontsize=13, color=NAVY)
    ax.set_xlim(0, 42)
    ax.set_ylim(0, 95)
    axes_pq(ax, "Students who would buy", "Price of a slice (Rs)")
    ax.set_title("Our class demand curve (sample)", fontsize=13, color=NAVY)
    save(f, "demand_survey")


# 5. Supply and the market price (mango market numbers, see content S03)
MANGO = [(20, 90, 30), (40, 60, 60), (60, 40, 85), (80, 25, 100)]


def market():
    f, ax = fig()
    p = [m[0] for m in MANGO]
    ax.plot([m[1] for m in MANGO], p, "o-", color=TEAL, lw=3)
    ax.plot([m[2] for m in MANGO], p, "s--", color=ORANGE, lw=3)
    ax.text(92, 15, "D", fontsize=16, color=NAVY, weight="bold")
    ax.text(102, 82, "S", fontsize=16, color=NAVY, weight="bold")
    ax.plot(60, 40, "o", ms=16, mfc="none", mec=NAVY, mew=3)
    ax.annotate("Market price\nRs 40, 60 kg", (60, 40), xytext=(4, 8), fontsize=13, color=NAVY,
                arrowprops=dict(arrowstyle="->", color=NAVY))
    ax.set_xlim(0, 110)
    ax.set_ylim(0, 95)
    axes_pq(ax, "Quantity of mangoes (kg)", "Price per kg (Rs)")
    save(f, "market")


def supply_curve():
    f, ax = fig()
    p = [m[0] for m in MANGO]
    ax.plot([m[2] for m in MANGO], p, "o-", color=ORANGE, lw=3)
    ax.plot([100, 100], [80, 95], color=ORANGE, lw=3, ls="--")
    ax.text(97, 88, "Full capacity:\nline stands up", ha="right", color=NAVY, fontsize=12)
    ax.text(103, 70, "S", fontsize=16, color=NAVY, weight="bold")
    ax.set_xlim(0, 110)
    ax.set_ylim(0, 100)
    axes_pq(ax, "Quantity offered (kg)", "Price per kg (Rs)")
    ax.set_title("Higher price: sellers offer more", fontsize=13, color=NAVY)
    save(f, "supply_curve")


def shortage_surplus():
    f, ax = fig()
    p = [m[0] for m in MANGO]
    ax.plot([m[1] for m in MANGO], p, "-", color=TEAL, lw=3)
    ax.plot([m[2] for m in MANGO], p, "--", color=ORANGE, lw=3)
    ax.text(92, 15, "D", fontsize=16, color=NAVY, weight="bold")
    ax.text(102, 82, "S", fontsize=16, color=NAVY, weight="bold")
    ax.hlines(60, 40, 85, color=PURPLE, lw=5)
    ax.text(62, 64, "Excess supply (45 kg)", color=PURPLE, fontsize=13, ha="center")
    ax.hlines(20, 30, 90, color=NAVY, lw=5)
    ax.text(60, 10, "Excess demand (60 kg)", color=NAVY, fontsize=13, ha="center")
    ax.set_xlim(0, 110)
    ax.set_ylim(0, 95)
    axes_pq(ax, "Quantity of mangoes (kg)", "Price per kg (Rs)")
    save(f, "shortage_surplus")


# 6. Price sensitive vs not
def sensitivity():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4.4), dpi=150)
    a1.plot([4.5, 5.5], [9, 1], color=TEAL, lw=4)
    a1.set_title("Salt: price changes,\npeople buy about the same", fontsize=13, color=NAVY)
    a2.plot([1, 9], [6, 4], color=ORANGE, lw=4)
    a2.set_title("One brand of sneakers:\nsmall price rise, many leave", fontsize=13, color=NAVY)
    for ax in (a1, a2):
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.set_xticks([])
        ax.set_yticks([])
        axes_pq(ax, "Quantity", "Price")
    save(f, "sensitivity")


# 7. Pizza stall output per cook
COOKS = [(1, 10), (2, 24), (3, 36), (4, 44), (5, 48), (6, 46)]


def production():
    f, ax = fig()
    ax.plot([0] + [c[0] for c in COOKS], [0] + [c[1] for c in COOKS], "o-", color=TEAL, lw=3, ms=9)
    ax.annotate("Too many cooks!", (6, 46), xytext=(4.2, 30), color=PURPLE, fontsize=13,
                arrowprops=dict(arrowstyle="->", color=PURPLE))
    ax.set_xlabel("Number of cooks")
    ax.set_ylabel("Pizzas per hour")
    ax.set_ylim(0, 55)
    save(f, "production")


# 8. Average cost U-shape for the stall
def avg_cost():
    f, ax = fig()
    q = [10, 20, 30, 40]
    total = [300 + v for v in (400, 700, 1100, 1700)]
    ac = [t / x for t, x in zip(total, q)]
    ax.plot(q, ac, "o-", color=ORANGE, lw=3, ms=10)
    for x, a in zip(q, ac):
        ax.annotate(f"Rs {a:.0f}", (x, a), textcoords="offset points", xytext=(0, 10), ha="center", color=NAVY)
    ax.set_xlim(0, 45)
    ax.set_ylim(0, 85)
    ax.set_xlabel("Slices made in a day")
    ax.set_ylabel("Cost per slice (Rs)")
    ax.set_title("Cost per slice falls, then rises", fontsize=13, color=NAVY)
    save(f, "avg_cost")


# 9. Consumer and producer surplus
def surplus():
    f, ax = fig()
    ax.plot([0, 10], [10, 0], color=TEAL, lw=3, label="D: what buyers will pay")
    ax.plot([0, 10], [0, 10], color=ORANGE, lw=3, label="S: sellers' cost", ls="--")
    ax.fill([0, 5, 0], [10, 5, 5], color=TEAL, alpha=0.3)
    ax.fill([0, 5, 0], [0, 5, 5], color=ORANGE, alpha=0.3)
    ax.text(1.2, 6.2, "Buyers'\nbargain", color=NAVY, fontsize=13)
    ax.text(1.2, 3.0, "Sellers'\ngain", color=NAVY, fontsize=13)
    ax.hlines(5, 0, 5, color=NAVY, ls="--")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10.5)
    ax.set_xticks([])
    ax.set_yticks([5])
    ax.set_yticklabels(["Price"])
    axes_pq(ax, "Quantity", "")
    ax.legend(loc="upper right", fontsize=10, frameon=False)
    save(f, "surplus")


# 10. Price cap and price floor
def cap_floor():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4.4), dpi=150)
    for ax, line, title, col in ((a1, 3, "Maximum price (too low):\nexcess demand", NAVY), (a2, 7, "Minimum price (too high):\nexcess supply", PURPLE)):
        ax.plot([1, 9], [9, 1], color=TEAL, lw=3)
        ax.plot([1, 9], [1, 9], color=ORANGE, lw=3, ls="--")
        ax.text(9.1, 0.8, "D", fontsize=15, color=NAVY, weight="bold")
        ax.text(9.1, 9.0, "S", fontsize=15, color=NAVY, weight="bold")
        ax.axhline(line, color=col, lw=2, ls=":")
        lo, hi = (line, 10 - line)
        ax.hlines(line, min(lo, hi), max(lo, hi), color=col, lw=7)
        ax.set_title(title, fontsize=13, color=NAVY)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.set_xticks([])
        ax.set_yticks([])
        axes_pq(ax, "Quantity (Q)", "Price (P)")
    save(f, "cap_floor")


# 10b. Labelled supply shift (onions after a poor monsoon), drawn the exam way
def supply_shift():
    f, ax = fig()
    ax.plot([1, 9], [9, 1], color=TEAL, lw=3)
    ax.plot([1, 9], [1, 9], color=ORANGE, lw=3)
    ax.plot([0, 7], [2, 9], color=PURPLE, lw=3, ls="--")
    ax.text(9.1, 0.8, "D", fontsize=16, color=NAVY, weight="bold")
    ax.text(9.1, 9.0, "S1", fontsize=16, color=NAVY, weight="bold")
    ax.text(7.1, 9.0, "S2", fontsize=16, color=PURPLE, weight="bold")
    ax.annotate("", xy=(5.6, 7.6), xytext=(7.2, 7.2), arrowprops=dict(arrowstyle="->", color=NAVY, lw=2.5))
    for q, pr in ((5, 5), (4, 6)):
        ax.plot([0, q], [pr, pr], color=GREY, ls=":", lw=1.5)
        ax.plot([q, q], [0, pr], color=GREY, ls=":", lw=1.5)
    ax.set_xticks([4, 5])
    ax.set_xticklabels(["Q2", "Q1"])
    ax.set_yticks([5, 6])
    ax.set_yticklabels(["P1", "P2"])
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    axes_pq(ax, "Quantity of onions (Q)", "Price (P)")
    ax.set_title("Poor monsoon: supply decreases", fontsize=13, color=NAVY)
    save(f, "supply_shift")


# 11. Monopoly vs competition (table numbers from S07)
def monopoly():
    f, ax = fig()
    prices = [100, 90, 80, 70, 60, 50, 40, 30]
    ax.plot(range(1, 9), prices, "o-", color=TEAL, lw=3, label="Demand")
    ax.axhline(30, color=ORANGE, lw=3, label="Cost of one more = Rs 30")
    ax.plot(4, 70, "o", ms=16, mfc="none", mec=PURPLE, mew=3)
    ax.annotate("Only shop: 4 sold at Rs 70", (4, 70), xytext=(4.6, 85), color=PURPLE, fontsize=12,
                arrowprops=dict(arrowstyle="->", color=PURPLE))
    ax.plot(8, 30, "o", ms=16, mfc="none", mec=NAVY, mew=3)
    ax.annotate("Many shops: 8 sold at Rs 30", (8, 30), xytext=(3.2, 12), color=NAVY, fontsize=12,
                arrowprops=dict(arrowstyle="->", color=NAVY))
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 110)
    axes_pq(ax, "Units sold", "Price (Rs)")
    ax.legend(loc="upper right", fontsize=11, frameon=False)
    save(f, "monopoly")


# 12. Side-effect gap
def side_effect():
    f, ax = fig()
    ax.plot([0, 10], [10, 0], color=TEAL, lw=3, label="What buyers will pay")
    ax.plot([0, 10], [1, 7], color=ORANGE, lw=3, label="Factory's own cost")
    ax.plot([0, 10], [3, 9], color=PURPLE, lw=3, ls="--", label="Cost to everyone (with smoke)")
    ax.plot(5.625, 4.375, "o", color=ORANGE, ms=11)
    ax.plot(4.375, 5.625, "o", color=PURPLE, ms=11)
    ax.text(6.4, 2.0, "Market makes\nthis much", color=ORANGE, fontsize=11)
    ax.text(1.2, 6.5, "Best for\neveryone", color=PURPLE, fontsize=11)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10.5)
    ax.set_xticks([])
    ax.set_yticks([])
    axes_pq(ax, "Quantity made", "Price / cost")
    ax.legend(loc="upper right", fontsize=10, frameon=False)
    save(f, "side_effect")


# 13. Lemons spiral (used phones)
def lemons():
    f, ax = fig()
    steps = ["Start", "Good sellers\nleave", "Buyers\nnotice"]
    price = [7000, 7000, 4000]
    good = [50, 0, 0]
    ax.bar([0, 1, 2], price, color=[TEAL, ORANGE, PURPLE])
    for i, (p, g) in enumerate(zip(price, good)):
        ax.text(i, p + 200, f"Rs {p:,}\n{g}% of phones good", ha="center", color=NAVY, fontsize=12)
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels(steps)
    ax.set_ylabel("Price buyers offer (Rs)")
    ax.set_ylim(0, 9000)
    save(f, "lemons")


# 14. Prius vs Civic Hybrid sales shape (illustrative, not exact data)
def prius():
    f, ax = fig()
    yrs = list(range(2001, 2008))
    ax.plot(yrs, [15, 20, 25, 55, 105, 105, 180], "o-", color=GREEN, lw=3, label="Prius (looks different)")
    ax.plot(yrs, [0, 14, 22, 26, 26, 31, 33], "o-", color=GREY, lw=3, label="Civic Hybrid (looks normal)")
    ax.set_ylabel("Cars sold in USA (thousands)")
    ax.set_title("US sales, rounded to thousands", fontsize=12, color=NAVY)
    ax.legend(loc="upper left", fontsize=11, frameon=False)
    save(f, "prius")


if __name__ == "__main__":
    for fn in (graph_basics, shift_vs_move, mu_chart, demand_survey, market, supply_curve, shortage_surplus,
               sensitivity, production, avg_cost, surplus, cap_floor, supply_shift, monopoly, side_effect, lemons, prius):
        fn()
    print("diagrams:", len(list(OUT.glob("*.png"))))
