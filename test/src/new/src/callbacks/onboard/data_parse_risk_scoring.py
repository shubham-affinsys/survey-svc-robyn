import logging
import re
from http.client import responses

from rest_framework import status
from rest_framework.response import Response

logger = logging.getLogger(__name__)
tenant = "bbmaster"

FIELDS = {
    "auditedStatementsUploadScore": "Audited Statements Score (0-100)",
    "revenueGrowth": "Revenue Growth (%)",
    "revenueGrowthScore": "Revenue Growth Score (0-100)",
    "grossMargin": "Gross Margin (%)",
    "grossMarginScore": "Gross Margin Score (0-100)",
    "ebitdaMargin": "EBITDA Margin (%)",
    "ebitdaMarginScore": "EBITDA Margin Score (0-100)",
    "netProfitMargin": "Net Profit Margin (%)",
    "netProfitMarginScore": "Net Profit Margin Score (0-100)",
    "roeRoa": "Return on Equity / Assets (%)",
    "roeRoaScore": "Return on Equity / Assets Score (0-100)",
    "currentRatio": "Current Ratio",
    "currentRatioScore": "Current Ratio Score (0-100)",
    "quickRatio": "Quick Ratio",
    "quickRatioScore": "Quick Ratio Score (0-100)",
    "workingCapitalCycle": "Working Capital Cycle (Days)",
    "workingCapitalCycleScore": "Working Capital Cycle (Days) Score (0-100)",
    "debtToEquity": "Debt-to-Equity Ratio",
    "debtToEquityScore": "Debt-to-Equity Ratio Score (0-100)",
    "interestCoverage": "Interest Coverage Ratio",
    "interestCoverageScore": "Interest Coverage Ratio Score (0-100)",
    "dscr": "Debt Service Coverage Ratio (DSCR)",
    "dscrScore": "Debt Service Coverage Ratio (DSCR) Score (0-100)",
    "operatingCashFlow": "Operating Cash Flow Trends",
    "operatingCashFlowScore": "Operating Cash Flow Trends Score (0-100)",
    "freeCashFlow": "Free Cash Flow Sustainability",
    "freeCashFlowScore": "Free Cash Flow Sustainability Score (0-100)",
    "financialProjections": "Financial Projections / Forecasts (Stress-tested)",
    "financialProjectionsScore": "Financial Projections / Forecasts (Stress-tested) Score (0-100)"
}

# Regex to catch invisible Unicode spaces
UNICODE_SPACES = re.compile(r'[\u2000-\u200B\u202F\u205F\u3000]')

def clean_string(value: str) -> str:
    """Remove invisible Unicode spaces and strip normal whitespace."""
    if not isinstance(value, str):
        return value
    value = UNICODE_SPACES.sub(" ", value)  # replace special spaces with normal space
    return value.strip()


def callback(request, **kwargs):
    try:
        logger.info(request.data)

        raw_data = request.data
        data = raw_data["raw_data"]["value"]

        # Clean keys and values from invisible spaces
        parsed_data = {clean_string(item["id"]): clean_string(item["value"]) for item in data}

        result = {}
        for key, name in FIELDS.items():
            if name in parsed_data:
                value = ""
                if parsed_data[name] not in ["null", None]:
                    value = parsed_data[name]

                result[key] = value
            else:
                result[key] = None  # fallback if field missing

        logger.debug(f"Transformed Data---->\n{parsed_data}")
        logger.debug(f"Mapped Data---->\n{result}")
        return Response(result)

    except Exception as e:
        logger.error("Error while transforming response for the LLM Template response")
        logger.error(f"Error---->\n{e}")

        return Response(
            {
                "status": "Failed",
                "message": "Error while transforming API response for LLM Template response"
            },
            status=status.HTTP_400_BAD_REQUEST
        )