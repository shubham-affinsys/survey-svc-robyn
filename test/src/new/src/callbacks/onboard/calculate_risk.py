import logging
from rest_framework import status
from rest_framework.response import Response
from onboarding.helpers.v1.application_utils import get_latest_version_application
from ...utils.onboarding.get_parameter import get_risk_parameter_by_identity

logger = logging.getLogger(__name__)
TENANT = "bbmaster"

FIELDS = {
    'companyBackground': 'Company and Business Analysis',
    'businessModel': 'Company and Business Analysis',
    'ownershipGovernance': 'Company and Business Analysis',
    'managementQuality': 'Company and Business Analysis',
    'corporateGroupStructure': 'Company and Business Analysis',
    'accountConduct': 'Banking and Credit History',
    'existingFacilities': 'Banking and Credit History',
    'creditBureauReports': 'Banking and Credit History',
    'industryOutlook': 'Industry and Market Analysis',
    'marketPosition': 'Industry and Market Analysis',
    'supplyChainAnalysis': 'Industry and Market Analysis',
    'customerBaseAnalysis': 'Industry and Market Analysis',
    'macroeconomicImpact': 'Industry and Market Analysis',
    'wcRequirementAssessment': 'Working Capital - Loan-Specific Analysis',
    'inventoryVsSales': 'Working Capital - Loan-Specific Analysis',
    'receivableTurnover': 'Working Capital - Loan-Specific Analysis',
    'payableCycle': 'Working Capital - Loan-Specific Analysis',
    'gapAnalysis': 'Working Capital - Loan-Specific Analysis',
    'endUseVerification': 'Working Capital - Loan-Specific Analysis',
    'creditRisk': 'Risk Analysis',
    'operationalRisk': 'Risk Analysis',
    'marketRisk': 'Risk Analysis',
    'concentrationRisk': 'Risk Analysis',
    'legalRisk': 'Risk Analysis',
    'esgRisk': 'Risk Analysis',
    'natureOfSecurity': 'Collateral - Security Analysis',
    'valuationReportsUpload': 'Collateral - Security Analysis',
    'chargeCreation': 'Collateral - Security Analysis',
    'insuranceCoverage': 'Collateral - Security Analysis',
    'guarantees': 'Collateral - Security Analysis',
    'kycAml': 'Compliance and Regulatory Checks',
    'regulatoryExposure': 'Compliance and Regulatory Checks',
    'baselCapital': 'Compliance and Regulatory Checks',
    'countryIndustryLimits': 'Compliance and Regulatory Checks',
    'reputationRisk': 'Qualitative Factors',
    'corporateGovernancePractices': 'Qualitative Factors',
    'esgSustainability': 'Qualitative Factors',
    'strategicPlans': 'Qualitative Factors',
    'internalCredit': 'Overall Creditworthiness and Rating',
    'pdEstimation': 'Overall Creditworthiness and Rating',
    'lgdEstimation': 'Overall Creditworthiness and Rating',
    'raroc': 'Overall Creditworthiness and Rating',
    'finalRecommendation': 'Overall Creditworthiness and Rating',
    'recommendationConditions': 'Overall Creditworthiness and Rating',
    'auditedStatementsUpload': 'Financial Analysis',
    'revenueGrowth': 'Financial Analysis',
    'grossMargin': 'Financial Analysis',
    'ebitdaMargin': 'Financial Analysis',
    'netProfitMargin': 'Financial Analysis',
    'roeRoa': 'Financial Analysis',
    'currentRatio': 'Financial Analysis',
    'quickRatio': 'Financial Analysis',
    'workingCapitalCycle': 'Financial Analysis',
    'debtToEquity': 'Financial Analysis',
    'interestCoverage': 'Financial Analysis',
    'dscr': 'Financial Analysis',
    'operatingCashFlow': 'Financial Analysis',
    'freeCashFlow': 'Financial Analysis',
    'financialProjections': 'Financial Analysis'
}


def _get_value(data: dict, field: str, suffix: str) -> float:
    """Safely extract numeric value from nested dict like field+Score/Weight."""
    try:
        return float(data.get(f"{field}{suffix}", {}).get("value", 0))
    except (TypeError, ValueError):
        return 0.0


def callback(request, **kwargs):
    try:
        logger.debug("Request received")
        data = request.data
        internal_reference = data.get("internal_reference")

        latest_app = get_latest_version_application(internal_reference=internal_reference, tenant=TENANT)
        credit_score_data = latest_app.get("data", {}).get("credit_scoring_analyst", {})

        data = []
        total_weight = total_score = total_weighted_score = 0.0

        for field, category_name in FIELDS.items():
            param = get_risk_parameter_by_identity(field) or {}
            parameter_name = str(param.get("display_value", "Unknown"))
            weight = float(param.get("weightage", 0.0))
            score = _get_value(credit_score_data, field, "Score")

            data.append(
                dict(
                    category=category_name,
                    parameter=parameter_name,
                    score=str(round(score, 2)),
                    weightage=str(round(weight, 2)),
                )
            )

            total_weight += weight
            total_score += score
            total_weighted_score += score * weight

        weighted_average = round(total_weighted_score / total_weight, 2) if total_weight else 0.0

        normalized_score = (
            round((total_weighted_score / (total_weight * 100)) * 100, 2)
            if total_weight else 0.0
        )

        response = {
            "data": data,
            "total_weightage": str(weighted_average),
            "normalized_score": str(normalized_score),
            "total_weight": str(round(total_weight, 2)),
            "total_score": str(round(total_score, 2)),
        }

        logger.debug("Risk calculation completed")
        return Response(response, status=status.HTTP_200_OK)

    except Exception as e:
        logger.exception("Error in calculating risk")
        return Response(
            {"status": "Failed", "message": "Error in calculating Affordability score"},
            status=status.HTTP_400_BAD_REQUEST,
        )
