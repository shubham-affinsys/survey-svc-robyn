import logging
    
from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.create_customer_request_api import create_customer_request

logger = logging.getLogger(__name__)


def create_customer_request_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:
    res = create_customer_request(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id
    )
    logger.info(f"Response of Create Customer Request is: {res}")

    if res["status"] == SUCCESS:
        return {
            "status": SUCCESS,
            "result": res,
            "customerId": res.get("details").get("customerId", ""),
            "currencyId": res.get("details").get("currencyId", ""),
            "cdigit": res.get("details").get("cdigit", "")
            }
    elif res["message"] == "Existing user":
        return {
            "status": "Existing user",
            "result": res,
            "message":"Cannot create a account currently, Please try again later"
        }
    logger.error(f"create customer request failed with status: {res['status']}")
    return {
        "status": FAILED,
        "message": f"Cannot create a account currently, Please try again later"
    }

