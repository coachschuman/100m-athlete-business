"""
Monte Carlo experiment to rank 8 candidate businesses.

For each idea we draw N=20,000 samples of the noisy inputs and compute:

  customers_y1 = TAM * reachable * conv
  revenue_y1   = customers_y1 * price
  gross_y1     = revenue_y1 * gross_margin
  cac_total    = customers_y1 * cac
  fixed_y1     = build_cost + opex_monthly * 12
  contrib_y1   = gross_y1 - cac_total - fixed_y1

  ltv          = price * gross_margin * (1 / (1 - retention_year1))
  ltv_cac      = ltv / cac
  payback_mo   = cac / (price * gross_margin / 12)

We rank by P50 contribution margin year 1, then break ties by LTV/CAC,
penalize by competition, and reward founder_fit and moat.

The composite score is intentionally simple and inspectable:

  score = 0.45 * z(p50_contrib_y1)
        + 0.20 * z(ltv_cac)
        + 0.15 * z(founder_fit)
        + 0.15 * z(moat)
        - 0.05 * z(competition)
"""

from __future__ import annotations

import json
import random
import statistics
from pathlib import Path

from ideas import IDEAS, Idea

N = 20_000
SEED = 42


def _tri(mean: float, spread: float) -> float:
    """Triangular draw centered on mean with +/- spread*mean."""
    lo = max(0.0, mean * (1 - spread))
    hi = mean * (1 + spread)
    return random.triangular(lo, hi, mean)


def simulate(idea: Idea, n: int = N) -> dict:
    contribs: list[float] = []
    revenues: list[float] = []
    customers: list[float] = []
    for _ in range(n):
        reachable = _tri(idea.reachable_pct, 0.40)
        conv = _tri(idea.conv_rate, 0.40)
        price = _tri(idea.price, 0.10)
        margin = _tri(idea.gross_margin, 0.10)
        cac = _tri(idea.cac, 0.30)
        opex = _tri(idea.opex_monthly, 0.20)
        build = _tri(idea.build_cost, 0.25)

        cust = idea.tam_buyers * reachable * conv
        rev = cust * price
        gross = rev * margin
        cac_total = cust * cac
        fixed = build + opex * 12
        contrib = gross - cac_total - fixed

        customers.append(cust)
        revenues.append(rev)
        contribs.append(contrib)

    contribs.sort()
    revenues.sort()
    customers.sort()

    def pct(a: list[float], p: float) -> float:
        i = max(0, min(len(a) - 1, int(p * len(a))))
        return a[i]

    ltv = idea.price * idea.gross_margin * (1 / max(0.05, 1 - idea.retention_year1))
    ltv_cac = ltv / idea.cac
    payback_mo = idea.cac / max(1.0, (idea.price * idea.gross_margin / 12))
    p_profit = sum(1 for c in contribs if c > 0) / n

    return {
        "name": idea.name,
        "p10_contrib_y1": pct(contribs, 0.10),
        "p50_contrib_y1": pct(contribs, 0.50),
        "p90_contrib_y1": pct(contribs, 0.90),
        "p50_revenue_y1": pct(revenues, 0.50),
        "p50_customers_y1": pct(customers, 0.50),
        "ltv": ltv,
        "ltv_cac": ltv_cac,
        "payback_months": payback_mo,
        "prob_profit_y1": p_profit,
        "founder_fit": idea.founder_fit,
        "moat": idea.moat,
        "competition": idea.competition,
        "notes": idea.notes,
    }


def zscores(values: list[float]) -> list[float]:
    mu = statistics.fmean(values)
    sd = statistics.pstdev(values) or 1.0
    return [(v - mu) / sd for v in values]


def composite_scores(rows: list[dict]) -> list[float]:
    z_contrib = zscores([r["p50_contrib_y1"] for r in rows])
    z_ltvcac = zscores([r["ltv_cac"] for r in rows])
    z_fit = zscores([r["founder_fit"] for r in rows])
    z_moat = zscores([r["moat"] for r in rows])
    z_comp = zscores([r["competition"] for r in rows])
    out = []
    for i in range(len(rows)):
        s = (
            0.45 * z_contrib[i]
            + 0.20 * z_ltvcac[i]
            + 0.15 * z_fit[i]
            + 0.15 * z_moat[i]
            - 0.05 * z_comp[i]
        )
        out.append(s)
    return out


def fmt_money(x: float) -> str:
    sign = "-" if x < 0 else " "
    x = abs(x)
    if x >= 1e6:
        return f"{sign}${x/1e6:>6.2f}M"
    if x >= 1e3:
        return f"{sign}${x/1e3:>6.1f}K"
    return f"{sign}${x:>7.0f}"


def main() -> None:
    random.seed(SEED)
    rows = [simulate(idea) for idea in IDEAS]
    scores = composite_scores(rows)
    for r, s in zip(rows, scores):
        r["score"] = s
    rows.sort(key=lambda r: r["score"], reverse=True)

    print()
    print(f"Monte Carlo experiment: {len(IDEAS)} ideas, N={N:,} draws each, seed={SEED}")
    print("=" * 110)
    header = (
        f"{'Rank':<4} {'Idea':<46} "
        f"{'P50 Contrib Y1':>15} {'P10..P90':>22} "
        f"{'LTV/CAC':>8} {'Payback':>9} {'P(profit)':>10} {'Score':>7}"
    )
    print(header)
    print("-" * 110)
    for i, r in enumerate(rows, 1):
        rng = f"{fmt_money(r['p10_contrib_y1'])}..{fmt_money(r['p90_contrib_y1'])}"
        print(
            f"{i:<4} {r['name'][:46]:<46} "
            f"{fmt_money(r['p50_contrib_y1']):>15} {rng:>22} "
            f"{r['ltv_cac']:>7.2f}x {r['payback_months']:>7.1f}mo "
            f"{r['prob_profit_y1']*100:>8.1f}% {r['score']:>7.2f}"
        )
    print("=" * 110)
    winner = rows[0]
    print()
    print(f"Winner: {winner['name']}")
    print(f"  Notes: {winner['notes']}")
    print(f"  P50 year-1 contribution margin: {fmt_money(winner['p50_contrib_y1'])}")
    print(f"  Probability of year-1 profit:   {winner['prob_profit_y1']*100:.1f}%")
    print(f"  LTV / CAC:                      {winner['ltv_cac']:.2f}x")
    print(f"  CAC payback:                    {winner['payback_months']:.1f} months")

    out_path = Path(__file__).parent / "results.json"
    out_path.write_text(json.dumps(rows, indent=2))
    print(f"\nFull results written to {out_path}")


if __name__ == "__main__":
    main()
