import logging

from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.finalize_agreement_api import finalize_agreement
logger = logging.getLogger(__name__)


def finalize_agreement_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:
    res = finalize_agreement(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id
    )
    logger.info(f"Response of finalize agreement is: {res}")

    if res["status"] == SUCCESS:
        return {
            "status": SUCCESS,
            "result": res,
            "agreementSN": res.get("details").get("agreementSN", ""),
            "profitsAccountNumber": res.get("details").get("profitsAccountNumber", ""),
            "profitsAccountCD": res.get("details").get("profitsAccountCD", ""),
            "message": "finalize agreement successfull"
            }
    logger.error(f"retrieve agreement api failed with status: {res['status']}")
    return {
        "status": FAILED,
        "message": f"retrieve agreement api failed with status: {res['status']}"
    }

