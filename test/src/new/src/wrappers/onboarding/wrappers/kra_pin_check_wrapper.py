import logging

from ....external_api.kra_pin_check_api import kra_pin_check
from ....external_api.config.constants import SUCCESS, FAILED

logger = logging.getLogger(__name__)


def kra_pin_check_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str,
                          session_id=None) -> dict:
    res = kra_pin_check(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id
    )
    logger.info(f"Response of kra pin check is: {res}")

    if res["status"] == SUCCESS:
        logger.info("kra pin successful")
        return {
            "status": SUCCESS,
            "result": res,
            "statusCode": res.get("details", "").get("statusCode", ""),
            "taxpayerName": res.get("details", "").get("taxpayerName", ""),
            "taxpayerPin": res.get("details", "").get("pin", "")
        }
    logger.error(f"kra pin check api failed with status: {res['status']}")
    return {
        "status": FAILED,
        "message": f"kra pin check api failed with status: {res['status']}"
    }
