import logging

from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.update_account_status_api import update_account_status

logger = logging.getLogger(__name__)


def update_account_status_block(data: dict, tenant: str, internal_reference: str, external_reference: str, session_id=None) -> dict:

    data['entryStatus']=5
    res = update_account_status(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id
    )
    if res["status"] == SUCCESS:
        return {"status": SUCCESS,"details": res,"message": "Account status updated Successfully",
                            }
  
    else:
        return res
