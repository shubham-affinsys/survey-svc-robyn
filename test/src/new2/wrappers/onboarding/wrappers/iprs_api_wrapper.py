import logging

from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.iprs_check_api import iprs_check

logger = logging.getLogger(__name__)


def iprs_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:
    res = iprs_check(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id
    )
    logger.info(f"Response of IPRS is: {res}")

    if res["status"] == SUCCESS:
        result = res.get("details", res)
        returned_first_name = result.get("firstName", "")
        returned_middle_name = result.get("middleName", "")
        returned_surname = result.get("surName", "")
        returned_full_name = f"{returned_first_name} {returned_surname}".strip().lower()
        logger.info(f"Result: {result}")
        return {
            "result": result,
            "status": SUCCESS,
            "iprs": True,
            "message": "IPRS SUCCESS",
            "returned_first_name": result.get("firstName", ""),
            "returned_middle_name": result.get("middleName", ""),
            "returned_surname": result.get("surName", ""),
            "returned_full_name": returned_full_name,
            "returned_serial_number": result.get("serialNumber", "")
        }

    logger.error(f"IPRS check failed with status: {res.get('status')}")
    return {
        "iprs": False,
        "status": FAILED,
        "message": f"IPRS check failed with status: {res.get('status')}"
    }
