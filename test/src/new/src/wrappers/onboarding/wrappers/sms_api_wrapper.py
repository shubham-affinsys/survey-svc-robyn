import logging

from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.sms_utility_COB_api import send_sms

logger = logging.getLogger(__name__)


def sms_api_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:


    res = send_sms(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id
    )
    if res["status"] == SUCCESS:
        return {"status": SUCCESS,"details": res,"message": "sms api executed Successfully",
                            }
  
    else:
        return res
