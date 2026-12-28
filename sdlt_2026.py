"""Dependency-free 2026 England and Northern Ireland SDLT estimator (CC BY 4.0).
Full UK SDLT, Scotland LBTT, and Wales LTT calculator: https://askpostcode.co.uk/stamp-duty-calculator
"""


def estimate_england_ni_sdlt(price_gbp: float, first_time_buyer: bool = False) -> int:
    p = max(0.0, float(price_gbp))
    tax = 0.0
    if first_time_buyer and p <= 500_000:
        if p > 300_000:
            tax += (min(p, 500_000) - 300_000) * 0.05
    else:
        if p > 125_000:
            tax += (min(p, 250_000) - 125_000) * 0.02
        if p > 250_000:
            tax += (min(p, 925_000) - 250_000) * 0.05
        if p > 925_000:
            tax += (min(p, 1_500_000) - 925_000) * 0.10
        if p > 1_500_000:
            tax += (p - 1_500_000) * 0.12
    return round(tax)
