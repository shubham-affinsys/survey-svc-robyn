import json
import logging

logger = logging.getLogger(__name__)

PATH_PARAM_QUEUE_CODE_MAPPING = {
    "amend": "QAMEND",
    "exception": "QEXCEPTION",
    "remediation": "QREMEDIATE",
    "governance": "QGOVERNANCE",
    "rbo_checker": "QCHECKER",
    "rbo_reviewer": "QREVIEWER",
    "verify": "QCOMPLIANCE",
    "review": "QBUSINESSHEAD",
    "v_remediation": "QVREMEDIATION",
    "loan_contract_all": "LCALL",
    "loan_contract_drafted": "LCDRAFTED",
    "loan_contract_approval": "LCAPPROVAL",
    "loan_contract_disbursal": "LCDISBURSAL",
    "loan_contract_pending_signature": "LCSIGN",
    "loan_contract_success": "LCSUCCESS",
    "loan_contract_request": "LCREQUEST",
}



def getQueueCode(path_param: str) -> str:
    logger.info(f"PATH PARAM RECEIVED: {path_param}")

    if path_param.startswith("etb"):
        path_param = path_param[4:]

    return PATH_PARAM_QUEUE_CODE_MAPPING.get(path_param, "")


def getPathParam(queue_code: str) -> str:
    logger.info(f"QUEUE CODE RECEIVED: {queue_code}")

    for key, value in PATH_PARAM_QUEUE_CODE_MAPPING.items():
        if value == queue_code:
            return key

    return ""
def getQueueCodeFromParam(path_param: str) -> str:
    logger.info(f"PATH PARAM RECEIVED: {path_param}")
    # path_param = path_param.split("_")[1]
    return PATH_PARAM_QUEUE_CODE_MAPPING.get(path_param, "")

