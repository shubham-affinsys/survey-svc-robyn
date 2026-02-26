from ..wrappers.onboarding.wrappers.dedup_api_wrapper import dedup_wrapper
from ..wrappers.onboarding.wrappers.nid_lookup_api_wrapper import nid_lookup_wrapper
import random
from ..external_api.config.constants import SUCCESS, FAILED
def combined_dedup_check_util(
        phone_number: str,
        tenant: str,
        internal_reference: str,
        external_reference: str,
        nid_number: str = None,
):
    """
    Utility function to perform a combined deduplication check based on phone number and NID number.
    
    Args:
        phone_number (str): The phone number to check.
        tenant (str): The tenant identifier.
        internal_reference (str): The internal reference for the application.
        external_reference (str): The external reference for the application.
        nid_number (str, optional): The NID number to check. Defaults to None.

    Returns:
        dict: A dictionary containing the deduplication check results.
    """
    dedup_payload = {
        "phone_number": phone_number,
    }
    dedup_check_result = dedup_wrapper(data=dedup_payload,
                                               tenant=tenant,
                                               internal_reference=internal_reference,
                                               external_reference=internal_reference,
                                               )
    
    if dedup_check_result["status"] == SUCCESS:
        if dedup_check_result["is_cust"]:
            return {
                "status": SUCCESS,
                "message": "We’ve identified an existing account with similar details. To proceed, please complete this process as a secondary application.",
                "is_cust": True,
            }
        else:
            if nid_number:
                nid_payload = {
                    "nid_number": nid_number
                }
                customer_type = random.choice(['etb', 'ntb'])
                nid_check_result = nid_lookup_wrapper(
                    data=nid_payload,
                    tenant=tenant,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    customer_type=customer_type
                )
                
                if nid_check_result["status"] == SUCCESS:
                    if nid_check_result["is_cust"]:
                        return {
                            "status": SUCCESS,
                            "is_cust": True,
                            "message": "We’ve identified an existing account with similar details. To proceed, please complete this process as a secondary application."
                        }
                    else:
                        return {
                            "status": SUCCESS,
                            "is_cust": False,
                            "message": "New Customer"
                        }
                else:
                    return {
                        "status": FAILED,
                        "is_cust": False,
                        "message": nid_check_result.get("message", "NID lookup failed")
                    }
            else:
                return {
                    "status": FAILED,
                    "is_cust": False,
                    "message": "NID number is required for deduplication check."
                }
    else:
        return {
            "status": FAILED,
            "is_cust": False,
            "message": dedup_check_result.get("message", "Deduplication check failed.")
        }
        
    

    

   