import logging

from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.bypass_response.bypass_dedup_check_api import DEDUP_NO_RECORD_FOUND
from ....external_api.dedup_check_api import dedup_check

logger = logging.getLogger(__name__)


def dedup_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None,customer_type=None) -> dict:
    """
    This is a Wrapper function to Perform Deduplication Check.

    INPUT : first_name , last_name , id_type, id_number , dob (For Malawi All of these parameters are mandatory)

    OUTPUT :
    For Existing Customer Records
    {
        "dedup_details": {
            "records": [
                {
                    "custId": "R0076514",
                    "custFirstName": "MOHAMMAD",
                    "custMiddleName": "",
                    "custLastName": "ATEEQ",
                    "email": "SUPPORT@FMB.COM",
                    "phone": "",
                    "solId": "001"
                }
            ]
        },
        "status": "success",
        "is_cust": true
    }

    For No Record found
    {
        "dedup_details": "No Record Found",
        "status": "success",
        "message": "No Record Found",
        "is_cust": false
    }

    For CBS API Misbehaviour
    {
        "status": "failed",
        "message_details": "Required Parameters are Missing in DEDUP API Response",
        "message": "DEDUP API FAILURE"
    }

    For Failure Case
    {
        "status": "failed",
        "message": "VPN Down"
    }
    """
    res = dedup_check(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=None,
        customer_type=customer_type
    )
    if res["status"] == "MORE_THAN_ONE_CUSTOMER_FOUND_WITH_SAME_MOBILE_PHONE_NO":
        output = {}
        output["dedup_details"] = res["details"]["accounts"]
        output["status"] = "success"
        output["is_cust"] = True
        return {"status": SUCCESS, "result": output, "is_cust": True,
                "message": "We’ve identified an existing account with similar details. To proceed, please complete this process as a secondary application."}

    elif res["status"] == SUCCESS:
        output = {}
        if "accounts" in res["details"]:
            if res["details"]["accounts"] == DEDUP_NO_RECORD_FOUND:
                output["dedup_details"] = "No Record Found"
                output["status"] = "success"
                output["message"] = "No Record Found"
                output["is_cust"] = False
                return {"status": SUCCESS, "result": output, "is_cust": False, "message": "Customer Does not Exists"}
            else:
                output["dedup_details"] = res["details"]["accounts"]
                output["status"] = "success"
                output["is_cust"] = True
                return {"status": SUCCESS, "result": output, "is_cust": True,
                        "message": "We’ve identified an existing account with similar details. To proceed, please complete this process as a secondary application."}
        # elif "message" in res["details"]:
        #     if res["details"]["message"] == "CUSTOMER_CODE_NOT_FOUND":
        #         output["dedup_details"] = "No Record Found"
        #         output["status"] = "success"
        #         output["message"] = "No Record Found"
        #         output["is_cust"] = False
        #         return {"status": SUCCESS, "result": output, "is_cust": False, "message": "Customer Does not Exists"}
        else:
            return {
                "status": FAILED,
                "message_details": "Required Parameters are Missing in DEDUP API Response",
                "message": "DEDUP API FAILURE",
            }
    else:
        if "message" in res["details"]:
            output = {}
            if res["details"]["message"] == "CUSTOMER_CODE_NOT_FOUND":
                output["dedup_details"] = "No Record Found"
                output["status"] = "success"
                output["message"] = "No Record Found"
                output["is_cust"] = False
                return {"status": SUCCESS, "result": output, "is_cust": False, "message": "Customer Does not Exists"}

            elif res["details"]["message"] == "DEPOSIT_ACCOUNTS_NOT_FOUND":
                output["dedup_details"] = "No Record Found"
                output["status"] = "success"
                output["message"] = "No Record Found"
                output["is_cust"] = False
                return {"status": SUCCESS, "result": output, "is_cust": False, "message": "Customer Does not Exists"}
        else:
            return res
