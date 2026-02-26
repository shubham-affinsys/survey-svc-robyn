from rest_framework import status
from rest_framework.response import Response
from .constant_variables import CustomerInput, Reason, Output, CustomerType
from .evaluate_risk import CalculateRiskScore
from .serializer import InputValidatorAutofillSerializer, InputValidatorNoOverrideSerializer
from rest_framework.decorators import api_view
import json
import logging

logger = logging.getLogger(__name__)


@api_view(['POST'])
def risk_assessment_without_override(request):
    if request.method == 'POST':
        serializer = InputValidatorNoOverrideSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            salaried = [CustomerType.SALARIED, CustomerType.SALARIED_ON_CONTRACT,
                        CustomerType.SALARIED_KEY_POST_IN_A_HIGH_RISK_INDUSTRY]
            if serializer.data['occupation_type'] not in salaried:
                serializer.data['designation_status'] = ''
                serializer.data['position_status'] = ''
                serializer.data['official_status'] = ''
            if serializer.data['dual_nationality'] == "N":
                serializer.data['nationality_2'] = ''
            cat1_score, cat1_reason = CalculateRiskScore.employment_status(serializer.data)
            cat2_score, cat2_reason = CalculateRiskScore.customer_status(serializer.data)
            cat3_score, cat3_reason = CalculateRiskScore.highest_of_nationality_or_residence(serializer.data)
            if serializer.data[CustomerInput.INTERNATIONAL_PAYMENT_STATUS] == Reason.YES:
                cat4_score, cat4_reason = CalculateRiskScore.expected_transaction_countries(serializer.data)
            else:
                cat4_score, cat4_reason = 1, Output.NO
            cat5_score, cat5_reason = CalculateRiskScore.product_risk_usage(serializer.data)
            cat6_score, cat6_reason = CalculateRiskScore.delivery_channel(serializer.data)
            cat7_score, cat7_reason = CalculateRiskScore.override_factors(serializer.data)
            overall_score = CalculateRiskScore.overall_risk_score(serializer.data)
            pep_pip_status = CalculateRiskScore.pep_pip_indicator(serializer.data)
            overall_aml_rating = CalculateRiskScore.overall_aml_rating(serializer.data)
            resp = {
                "table_data": [
                    {
                        "risk_assessment_parameter": "Customer Type",
                        "score": str(cat2_score),
                        "comment": cat2_reason
                    },
                    {
                        "risk_assessment_parameter": "Employment Status",
                        "score": str(cat1_score),
                        "comment": cat1_reason
                    },
                    {
                        "risk_assessment_parameter": "The Highest of Either Nationality or Residence",
                        "score": str(cat3_score),
                        "comment": cat3_reason
                    },
                    {
                        "risk_assessment_parameter": "Expected Transaction Countries",
                        "score": str(cat4_score),
                        "comment": cat4_reason
                    },
                    {
                        "risk_assessment_parameter": "Product Risk/Usage",
                        "score": str(cat5_score),
                        "comment": cat5_reason
                    },
                    {
                        "risk_assessment_parameter": "Delivery Channel",
                        "score": str(cat6_score),
                        "comment": cat6_reason
                    },
                    {
                        "risk_assessment_parameter": "Override Factors",
                        "score": str(cat7_score),
                        "comment": cat7_reason
                    }
                ],
                'overall_risk_score': str(overall_score),
                'pep_pip_status': pep_pip_status,
                'overall_aml_rating': overall_aml_rating[0],
                'final_pep_1': overall_aml_rating[1],
                'final_pep_2': overall_aml_rating[2],
                'final_risk_rating': overall_aml_rating[3]
            }
            logger.info(f"Risk Assessment Request : {json.dumps(request.data, indent=4)}")
            logger.info(f"Risk Assessment Response : {json.dumps(resp, indent=4)}")

            return Response(resp, status=status.HTTP_200_OK)
        # else:
        #     return Response({"ERROR": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
