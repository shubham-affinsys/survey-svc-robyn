from rest_framework import status
from rest_framework.response import Response
import random
from rest_framework import serializers
import requests
import logging
import json
import uuid
from metadata.client import get_journey_conf

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

tenant = "bbmaster"


# -----------------------------
# FINANCIAL PERFORMANCE
# -----------------------------
def calculate_revenue_growth(yoy_growth: float = 20) -> int:
    if yoy_growth < 0:
        return 1
    elif 0 <= yoy_growth < 5:
        return 2
    elif 5 <= yoy_growth < 10:
        return 3
    elif 10 <= yoy_growth < 20:
        return 4
    else:  # >= 20%
        return 5


def calculate_ebitda_margin(margin: float = 15) -> int:
    if margin < 5:
        return 1
    elif 5 <= margin < 10:
        return 2
    elif 10 <= margin < 15:
        return 3
    elif 15 <= margin < 25:
        return 4
    else:
        return 5


def calculate_debt_to_equity(ratio: float = 2.0) -> int:
    if ratio > 3:
        return 1
    elif 2 <= ratio <= 3:
        return 2
    elif 1.5 <= ratio < 2:
        return 3
    elif 1 <= ratio < 1.5:
        return 4
    else:  # < 1
        return 5


def calculate_interest_coverage(ratio: float = 2) -> int:
    if ratio < 1:
        return 1
    elif 1 <= ratio < 1.5:
        return 2
    elif 1.5 <= ratio < 2:
        return 3
    elif 2 <= ratio < 3:
        return 4
    else:
        return 5


def calculate_current_ratio(ratio: float = 2.0) -> int:
    if ratio < 1:
        return 1
    elif 1 <= ratio < 1.2:
        return 2
    elif 1.2 <= ratio < 1.5:
        return 3
    elif 1.5 <= ratio < 2:
        return 4
    else:
        return 5


# -----------------------------
# BUSINESS PROFILE
# -----------------------------
def calculate_industry_risk(risk: str = "Moderate Risk") -> int:
    mapping = {
        "High risk": 1,
        "Moderate risk": 3,
        "Stable industry": 4,
        "Low risk": 5,
    }
    return mapping.get(risk, 3)


def calculate_business_vintage(years: int = 2) -> int:
    if years < 2:
        return 1
    elif 2 <= years < 5:
        return 2
    elif 5 <= years < 10:
        return 3
    elif 10 <= years < 20:
        return 4
    else:
        return 5


def calculate_customer_concentration(percent: float = 50) -> int:
    if percent > 50:
        return 1
    elif 30 < percent <= 50:
        return 2
    elif 20 < percent <= 30:
        return 3
    elif 10 < percent <= 20:
        return 4
    else:  # <= 10%
        return 5


def calculate_supplier_concentration(percent: float = 20) -> int:
    if percent > 50:
        return 1
    elif 30 < percent <= 50:
        return 2
    elif 20 < percent <= 30:
        return 3
    elif 10 < percent <= 20:
        return 4
    else:
        return 5


# -----------------------------
# COLLATERAL & SECURITY
# -----------------------------
def calculate_collateral_coverage(ratio: float = 2.0) -> int:
    if ratio < 1:
        return 1
    elif 1 <= ratio < 1.25:
        return 2
    elif 1.25 <= ratio < 1.5:
        return 3
    elif 1.5 <= ratio < 2:
        return 4
    else:
        return 5


def calculate_collateral_quality(quality: str = 'Medium') -> int:
    mapping = {
        "Low": 1,
        "Medium": 3,
        "High": 5,
    }
    return mapping.get(quality, 3)


def calculate_guarantee_availability(has_guarantee: bool = False) -> int:
    return 5 if has_guarantee else 2


# -----------------------------
# MANAGEMENT QUALITY
# -----------------------------
def calculate_promoter_track_record(track: str = 'Weak') -> int:
    mapping = {
        "Weak": 1,
        "Average": 3,
        "Strong": 5,
    }
    return mapping.get(track, 3)


def calculate_governance_practices(level: str = 'Average') -> int:
    mapping = {
        "Poor": 1,
        "Average": 3,
        "Good": 4,
        "Excellent": 5,
    }
    return mapping.get(level, 3)


def calculate_management_experience(years: int = '3') -> int:
    if years < 3:
        return 1
    elif 3 <= years < 5:
        return 2
    elif 5 <= years < 10:
        return 3
    elif 10 <= years < 20:
        return 4
    else:
        return 5


# -----------------------------
# REPAYMENT HISTORY
# -----------------------------
def calculate_repayment_history(history: str = 'Default') -> int:
    mapping = {
        "Default": 1,
        "Irregular": 2,
        "Occasional Delay": 3,
        "Mostly Timely": 4,
        "Timely": 5,
    }
    return mapping.get(history, 3)


def calculate_credit_bureau_score(score: int = "600") -> int:
    if score < 500:
        return 1
    elif 500 <= score < 600:
        return 2
    elif 600 <= score < 700:
        return 3
    elif 700 <= score < 750:
        return 4
    else:  # >= 750
        return 5


# -----------------------------
# EXTERNAL ENVIRONMENT
# -----------------------------
def calculate_regulatory_environment(env: str = "Neutral") -> int:
    mapping = {
        "Adverse": 1,
        "Challenging": 2,
        "Neutral": 3,
        "Supportive": 4,
        "Highly Supportive": 5,
    }
    return mapping.get(env, 3)


def calculate_macro_economic_factors(factor: str = "Stable") -> int:
    mapping = {
        "Recession": 1,
        "Slowdown": 2,
        "Stable": 3,
        "Growth": 4,
        "High Growth": 5,
    }
    return mapping.get(factor, 3)


def calculate_credit_summary(report: dict) -> dict:
    """
    Takes a credit_scoring_report with only 'data' key.
    Returns the same report with a computed 'summary'.
    """
    data = report.get("data", [])

    # 1. Calculate total weighted score
    total_weighted_score = sum(item["weighted_score"] for item in data)

    # 2. Normalize to 100 scale (since max weighted score is 5)
    normalized_score_100 = round((total_weighted_score / 5) * 100, 2)

    # 3. Define grading scale
    grading_scale = [
        (80, "AAA (Excellent)"),
        (70, "AA (Very Good)"),
        (60, "A (Good)"),
        (50, "BBB (Fair)"),
        (40, "BB (Moderate Risk)"),
        (30, "B (High Risk)"),
        (20, "CCC (Very High Risk)"),
        (10, "CC (Severe Risk)"),
        (0, "C (Default Likely)"),
    ]

    # 4. Determine credit grade
    credit_grade = None
    for threshold, grade in grading_scale:
        if normalized_score_100 >= threshold:
            credit_grade = grade
            break

    # 5. Attach summary back
    return {
        "total_weighted_score": round(total_weighted_score, 2),
        "normalized_score_100": normalized_score_100,
        "credit_grade": credit_grade,
    }


def callback(request, **kwargs):
    logger.debug(f"Request data: {request.data}")
    logger.debug(f"KWARGS: {kwargs}")

    data = request.data

    credit_scoring_report = {
        "data": [
            {
                "category": "Financial Performance",
                "parameter": "Revenue Growth (YoY)",
                "chosen_value": "8%",
                "score": 3,
                "weightage_percent": 5,
                "weighted_score": 0.15
            },
            {
                "category": "Financial Performance",
                "parameter": "EBITDA Margin",
                "chosen_value": "15%",
                "score": 4,
                "weightage_percent": 7,
                "weighted_score": 0.28
            },
            {
                "category": "Financial Performance",
                "parameter": "Debt-to-Equity Ratio",
                "chosen_value": "1.8",
                "score": 4,
                "weightage_percent": 5,
                "weighted_score": 0.20
            },
            {
                "category": "Business Profile",
                "parameter": "Industry Risk",
                "chosen_value": "Stable industry",
                "score": 4,
                "weightage_percent": 6,
                "weighted_score": 0.24
            },
            {
                "category": "Business Profile",
                "parameter": "Business Vintage",
                "chosen_value": "12 years",
                "score": 5,
                "weightage_percent": 4,
                "weighted_score": 0.20
            },
            {
                "category": "Collateral & Security",
                "parameter": "Collateral Coverage Ratio",
                "chosen_value": "1.5x",
                "score": 3,
                "weightage_percent": 6,
                "weighted_score": 0.18
            },
            {
                "category": "Management Quality",
                "parameter": "Promoter Track Record",
                "chosen_value": "Strong",
                "score": 5,
                "weightage_percent": 6,
                "weighted_score": 0.30
            },
            {
                "category": "Repayment History",
                "parameter": "Past Loan Repayment Behavior",
                "chosen_value": "Timely",
                "score": 5,
                "weightage_percent": 10,
                "weighted_score": 0.50
            },
            {
                "category": "External Environment",
                "parameter": "Regulatory Environment",
                "chosen_value": "Neutral",
                "score": 3,
                "weightage_percent": 4,
                "weighted_score": 0.12
            }
        ],
        "total_weighted_score": 2.17,
        "max_score": 5,
        "converted_to_100_scale": 43.4,
        "credit_grade": "BB (Moderate Risk)"
    }
    output = calculate_credit_summary(report=credit_scoring_report)
    # credit_scoring_report['total_weighted_score'] = output.get("total_weighted_score")
    # credit_scoring_report['converted_to_100_scale'] = output.get("converted_to_100_scale")
    # credit_scoring_report['max_score'] = output.get("max_score")
    # credit_scoring_report['credit_grade'] = output.get("credit_grade")

    return Response(credit_scoring_report, status=status.HTTP_200_OK)
