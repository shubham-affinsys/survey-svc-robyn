import logging

from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.retrieve_agreement_api import retrieve_agreement
logger = logging.getLogger(__name__)


def retrieve_agreement_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:
    res = retrieve_agreement(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id
    )
    logger.info(f"Response of retrieve agreement is: {res}")

    if res["status"] == SUCCESS:
        return {
            "status": SUCCESS,
            "result": res,
            "agreementSN": res.get("details").get("agreementSN", ""),
            "outAgreementTmstamp": res.get("details").get("outAgreementTmstamp", "")
            }
    logger.error(f"retrieve agreement api failed with status: {res['status']}")
    return {
        "status": FAILED,
        "message": f"retrieve agreement api failed with status: {res['status']}"
    }

