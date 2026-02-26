import logging
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
tenant = "bbmaster"

def callback(request, **kwargs):
    try:
        logger.info(request.data)

        data = request.data
        output = dict(
            auditedStatementsUpload="File", auditedStatementsUploadScore="6",
            revenueGrowth="12.5%", revenueGrowthScore="8",
            grossMargin="48.2%", grossMarginScore="9",
            ebitdaMargin="22.7%", ebitdaMarginScore="8",
            netProfitMargin="14.3%", netProfitMarginScore="7",
            roeRoa="16.8%", roeRoaScore="8",
            currentRatio="1.8", currentRatioScore="7",
            quickRatio="1.3", quickRatioScore="6",
            workingCapitalCycle="65 days", workingCapitalCycleScore="6",
            debtToEquity="0.6", debtToEquityScore="8",
            interestCoverage="5.4", interestCoverageScore="8",
            dscr="1.9", dscrScore="7",
            operatingCashFlow="$150 Cr", operatingCashFlowScore="8",
            freeCashFlow="$120 Cr", freeCashFlowScore="7",
            financialProjections="16%", financialProjectionsScore="8"
        )

        return Response(output, status = status.HTTP_200_OK)

    except Exception as e:
        return Response({"status": "Failed",
                         "message": "Failed to calculate risk"},
                        status = status.HTTP_400_BAD_REQUEST)

