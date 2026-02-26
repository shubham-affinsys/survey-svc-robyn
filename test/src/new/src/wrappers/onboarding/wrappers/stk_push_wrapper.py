import logging

from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.stk_push_api import stk_push_api
logger = logging.getLogger(__name__)


def stk_push_api_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:

    res = stk_push_api(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id
    )
    if res["status"] == SUCCESS:
        return {"status": SUCCESS,"details": res,"message": res.get("message", "STK Push Success"),
                            }
  
    else:
        return res
