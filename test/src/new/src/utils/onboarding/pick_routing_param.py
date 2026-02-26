import logging
from lib.exception_handling import StandardException
from rest_framework import status

logger = logging.getLogger(__name__)


def pick_routing_param(data: dict, additional_data: dict):
    try:

        risk_rating_mapping = {
            'High Risk': 'HIGH',
            'Low Risk': 'LOW',
            'Medium Risk': 'MEDIUM',
            'Extreme Risk': 'EXTREME HIGH'
        }
        logger.info(f"additional_data: {additional_data}")

        clarify_check_result = additional_data.get('clarify_check_result', {})
        kra_details = additional_data.get('kra_details', {})
        pep = "Y" if clarify_check_result.get('pep', False) else "N"
        adverse_media = "Y" if clarify_check_result.get('adverseMedia', False) else "N"
        screening_status = "Y" if clarify_check_result.get('screening_status', False) else "N"

        adverse_media_sanctioned = "Y" if ((adverse_media == "Y") or (screening_status == "Y")) else "N"

        initial_risk_rating = additional_data.get('risk_return_object', {}).get('value', {}).get('final_risk_rating',
                                                                                                 "")
        logger.info(f"initial_risk_rating: {initial_risk_rating}")
        risk_rating = risk_rating_mapping.get(initial_risk_rating, "")

        iprs_result = True if additional_data.get('iprs_check', {}) else False
        kra_result = True if kra_details.get('kra_check', '') else False
        logger.info(f"iprs_result: {iprs_result}")
        logger.info(f"kra_result: {kra_result}")
        iprs_kra = "Y" if not (iprs_result and kra_result) else "N"
        logger.info(f"final iprs flag is -----------------{iprs_kra}")
        logger.warning(f"clarify check result is --- {clarify_check_result}")
        logger.warning(f"kra_details is --- {kra_details}")

        output = {
            "PEP": pep,
            "IPRS/KRA": iprs_kra,
            "RISK": risk_rating,
            "ADVERSE/SANCTIONED": adverse_media_sanctioned,
        }
        logger.info(f"output : {output}")
        return output
    except Exception as e:
        logger.exception(f"KeyError Occured (pick_routing_param): {e}")
        return False
