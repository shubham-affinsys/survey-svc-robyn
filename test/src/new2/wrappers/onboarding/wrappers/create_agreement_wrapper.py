import logging


from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.create_agreement_api import create_agreement
logger = logging.getLogger(__name__)


def create_agreement_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:
    res = create_agreement(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id
    )
    logger.info(f"Response of create agreement is: {res}")

    if res["status"] == SUCCESS:
        return {
            "status": SUCCESS,
            "result": res,
            "agreementSN": res.get("details").get("agreementSN", ""),
            "customerId": res.get("details").get("customerId", ""),
            "profitsAccountNumber": res.get("details").get("profitsAccountNumber", ""),
            "profitsAccountCd": res.get("details").get("profitsAccountCd", ""),
            "profitsAccountAgrSn": res.get("details").get("profitsAccountAgrSn", ""),
            "profitsAccountPrftSystem": res.get("details").get("profitsAccountPrftSystem", ""),
            "profitsAccountProductId": res.get("details").get("profitsAccountProductId", "")
            }
    logger.error(f"create agreement api failed with status: {res['status']}")
    return {
        "status": FAILED,
        "message": f"create agreement api failed with status: {res['status']}"
    }

