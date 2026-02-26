import logging

from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.create_account_api import create_account_api

logger = logging.getLogger(__name__)


def create_account(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:

    res = create_account_api(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id
    )
    logger.info(f"Create account response : {res}")
    if res["status"] == SUCCESS:
        return {"status": SUCCESS,"details": res["details"],"message": "Account created successfully"}
  
    else:
        return res
