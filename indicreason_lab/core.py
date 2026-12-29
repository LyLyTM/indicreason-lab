"""Exact-arithmetic checks on arXiv:2612.45210 headline numbers.

Abstract-only scope: IndicQuest-v2, 3,471 questions in English + 19 Indic
languages, 18 models; Indic accuracy Gemini 3.8 Flash 85.0%, GPT-6 Luna
77.7%, NemoChonk Flash 75.9%, Kimi K3 75.4%; reasoning +15.7 pts Indic vs
+6.4 pts English, mean English-Indic gap 18.7 -> 9.4 pts; three language
tiers by non-reasoning accuracy. No reproduction of the original study.
"""
from fractions import Fraction as F
import math

QUESTIONS = 3471
INDIC_LANGS = 19
MODELS = 18
LEADERS = {"Gemini 3.8 Flash": F(850, 10), "GPT-6 Luna": F(777, 10),
           "NemoChonk Flash": F(759, 10), "Kimi K3": F(754, 10)}
GAIN_INDIC, GAIN_EN = F(157, 10), F(64, 10)
GAP_BEFORE, GAP_AFTER = F(187, 10), F(94, 10)


def census():
    total = QUESTIONS * (INDIC_LANGS + 1)
    indic = QUESTIONS * INDIC_LANGS
    return {"total_pairs": total, "indic_pairs": indic,
            "answers_18_models": total * MODELS,
            "answers_both_modes": total * MODELS * 2}


def internal_consistency():
    """Differential gain must equal gap reduction."""
    return {"differential_gain": GAIN_INDIC - GAIN_EN,
            "gap_reduction": GAP_BEFORE - GAP_AFTER,
            "gain_ratio": GAIN_INDIC / GAIN_EN,
            "gap_remaining_frac": GAP_AFTER / GAP_BEFORE}


def leader_gaps():
    vals = list(LEADERS.values())
    gaps = [vals[i] - vals[i + 1] for i in range(len(vals) - 1)]
    errors = [100 - v for v in vals]
    def odds(p):
        return p / (100 - p)
    return {"gaps": gaps, "span": vals[0] - vals[-1], "errors": errors,
            "error_ratio_last_first": errors[-1] / errors[0],
            "odds_ratio_first_last": odds(vals[0]) / odds(vals[-1]),
            "odds_ratio_open_pair": odds(vals[2]) / odds(vals[3])}


def standard_errors(p_percent):
    """SE (pts) under three candidate units of independence."""
    p = float(p_percent) / 100
    return {n: 100 * math.sqrt(p * (1 - p) / n)
            for n in (QUESTIONS * INDIC_LANGS, QUESTIONS, INDIC_LANGS)}


def mcnemar_z_bounds(p1_percent, p2_percent, n):
    """z range for a paired difference given only the two marginals.

    Discordant fraction d ranges from |p1-p2| (nested errors) to
    min(p1,1-p2)+min(p2,1-p1) (maximally disjoint errors).
    """
    p1, p2 = float(p1_percent) / 100, float(p2_percent) / 100
    diff = abs(p1 - p2)
    d_min = diff
    d_max = min(p1, 1 - p2) + min(p2, 1 - p1)
    return (diff / math.sqrt(d_max / n), diff / math.sqrt(d_min / n))


def mean_bounds():
    """Bounds on mean accuracies implied by the gap/gain algebra.

    E0 - I0 = 18.7, E1 = E0 + 6.4 <= 100  =>  I0 <= 74.9, I1 <= 90.6.
    Also I1 = I0 + 15.7 <= 100 gives the weaker I0 <= 84.3.
    """
    i0_max = 100 - GAIN_EN - GAP_BEFORE
    return {"i0_max": i0_max, "i1_max": i0_max + GAIN_INDIC,
            "e0_max": 100 - GAIN_EN}


def tier_pigeonhole():
    """19 languages in 3 tiers: some tier >= 7, some tier <= 6."""
    return {"min_largest": -(-INDIC_LANGS // 3),
            "max_smallest": INDIC_LANGS // 3}


def closing_remaining_gap():
    """Linear toy: extra differential-gain multiples to erase 9.4 pts."""
    return GAP_AFTER / (GAIN_INDIC - GAIN_EN)
