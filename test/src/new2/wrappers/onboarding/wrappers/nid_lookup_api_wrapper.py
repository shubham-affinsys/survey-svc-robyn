import logging

from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.bypass_response.bypass_dedup_check_api import DEDUP_NO_RECORD_FOUND
from ....external_api.nid_lookup_api import nid_lookup_check

logger = logging.getLogger(__name__)


def nid_lookup_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None,customer_type=None) -> dict:

    res = nid_lookup_check(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=None,
        customer_type=customer_type
    )


    if res["status"] == SUCCESS:
        return{
            "status": SUCCESS,
            "result": res,
            "is_cust": True,
            "message": "We’ve identified an existing account with similar details. To proceed, please complete this process as a secondary application."
        }
    elif res["status"] == FAILED:
        if res.get("message","") == "Customer Details Not Found":
            return {
                "status": SUCCESS,
                "result": res,
                "is_cust": False,
                "message": "Customer Does not Exists"
            }
        else:
            return {
                "status": FAILED,
                "result": res,
                "is_cust": False,
                "message": "NID Lookup API FAILURE",
            }
    else:
        return {
                "status": FAILED,
                "result": res,
                "is_cust": False,
                "message": "NID Lookup API FAILURE",
            }

