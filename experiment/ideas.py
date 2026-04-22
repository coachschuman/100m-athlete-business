"""
Eight candidate online businesses for a sprint/athletics coaching brand.

Each idea is modeled with:
  - tam_buyers:        addressable buyers per year in the US (rough order)
  - reachable_pct:     fraction of TAM realistically reachable in year 1
  - conv_rate:         visitor -> paying customer conversion (mean, sd)
  - price:             average revenue per customer per year ($)
  - gross_margin:      after COGS / fulfillment / payment fees
  - cac:               blended customer acquisition cost ($)
  - retention_year1:   fraction of customers who renew / repurchase in year 2
  - build_cost:        one-time cost to launch v1 ($)
  - opex_monthly:      ongoing monthly fixed cost ($)
  - founder_fit:       0..1, leverage of Coach Schuman's authority/IP
  - moat:              0..1, defensibility (brand, data, community, IP)
  - competition:       0..1, how saturated the niche is (higher = worse)

Numbers are deliberate priors, not facts. The Monte Carlo in run.py
treats them as means with sensible spread so we rank ideas by
risk-adjusted Year-1 contribution margin, not by point estimates.
"""

from dataclasses import dataclass


@dataclass
class Idea:
    name: str
    tam_buyers: int
    reachable_pct: float
    conv_rate: float
    price: float
    gross_margin: float
    cac: float
    retention_year1: float
    build_cost: float
    opex_monthly: float
    founder_fit: float
    moat: float
    competition: float
    notes: str


IDEAS: list[Idea] = [
    Idea(
        name="Sprint Speed Course (digital, 12-week)",
        tam_buyers=1_500_000,   # HS + club track athletes + football skill players
        reachable_pct=0.02,
        conv_rate=0.025,
        price=197,
        gross_margin=0.92,
        cac=35,
        retention_year1=0.15,   # one-shot course, low repurchase
        build_cost=8_000,
        opex_monthly=400,
        founder_fit=0.95,
        moat=0.55,
        competition=0.55,
        notes="Evergreen flagship. Strong founder fit, low fulfillment cost.",
    ),
    Idea(
        name="Coach Certification (online cohort + cert)",
        tam_buyers=180_000,     # HS/club track + S&C coaches in US
        reachable_pct=0.04,
        conv_rate=0.035,
        price=1_200,
        gross_margin=0.85,
        cac=180,
        retention_year1=0.25,   # CEUs + advanced cert ladder
        build_cost=20_000,
        opex_monthly=1_500,
        founder_fit=0.90,
        moat=0.80,             # cert credential is sticky
        competition=0.30,
        notes="High ticket, high authority moat, slower sales cycle.",
    ),
    Idea(
        name="Combine Prep Program (40-yd / pro day)",
        tam_buyers=120_000,    # HS->college recruits + college->pro hopefuls
        reachable_pct=0.05,
        conv_rate=0.04,
        price=297,
        gross_margin=0.90,
        cac=55,
        retention_year1=0.05,   # one-time event
        build_cost=10_000,
        opex_monthly=500,
        founder_fit=0.85,
        moat=0.45,
        competition=0.60,
        notes="Highly seasonal (Jan-Apr). Strong urgency drives conv.",
    ),
    Idea(
        name="Monthly Speed App (subscription)",
        tam_buyers=2_000_000,
        reachable_pct=0.01,
        conv_rate=0.018,
        price=180,             # $15/mo * 12, blended with churn handled via retention
        gross_margin=0.78,     # app store fees, infra
        cac=45,
        retention_year1=0.45,   # MRR compounds
        build_cost=60_000,     # native app build
        opex_monthly=4_000,
        founder_fit=0.70,
        moat=0.65,
        competition=0.70,
        notes="Best LTV ceiling but heavy build + ongoing engineering.",
    ),
    Idea(
        name="In-Person Speed Camps (booking site)",
        tam_buyers=300_000,
        reachable_pct=0.03,
        conv_rate=0.06,
        price=349,
        gross_margin=0.55,     # venue, staff, insurance, gear
        cac=40,
        retention_year1=0.30,
        build_cost=5_000,
        opex_monthly=800,
        founder_fit=0.80,
        moat=0.50,
        competition=0.40,
        notes="Cash-positive fast, but margin compressed by ops.",
    ),
    Idea(
        name="Branded Spikes & Resistance Gear (DTC)",
        tam_buyers=1_200_000,
        reachable_pct=0.015,
        conv_rate=0.022,
        price=85,
        gross_margin=0.45,     # COGS + shipping
        cac=25,
        retention_year1=0.35,
        build_cost=35_000,    # inventory, packaging, photography
        opex_monthly=2_500,
        founder_fit=0.55,
        moat=0.35,
        competition=0.85,
        notes="Inventory risk, low margin, crowded. Best as add-on, not flagship.",
    ),
    Idea(
        name="Parent + Coach Membership Community",
        tam_buyers=800_000,
        reachable_pct=0.02,
        conv_rate=0.03,
        price=288,             # $24/mo * 12 blended
        gross_margin=0.88,
        cac=40,
        retention_year1=0.55,
        build_cost=12_000,
        opex_monthly=1_200,
        founder_fit=0.85,
        moat=0.75,             # community network effects
        competition=0.35,
        notes="Compounding LTV, defensible. Needs constant content cadence.",
    ),
    Idea(
        name="AI Sprint Video Analysis (SaaS)",
        tam_buyers=600_000,
        reachable_pct=0.012,
        conv_rate=0.02,
        price=120,             # $10/mo blended with churn
        gross_margin=0.70,     # GPU / inference
        cac=60,
        retention_year1=0.40,
        build_cost=90_000,     # ML pipeline + mobile capture
        opex_monthly=5_000,
        founder_fit=0.50,
        moat=0.70,             # data flywheel
        competition=0.45,
        notes="Highest tech risk. Differentiation if Schuman-labeled training data.",
    ),
]
