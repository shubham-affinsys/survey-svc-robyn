import logging
from ....external_api.config.constants import SUCCESS, FAILED
from ....external_api.clarify_api_name import clarify_api_name
from ....external_api.clarify_api_name_nat import clarify_api_name_nat
from ....external_api.bypass_response.bypass_clarify_api_name import CLARIFY_NAME_NO_RECORD_FOUND
from ....external_api.bypass_response.bypass_clarify_api_name_nat import CLARIFY_NAME_NAT_NO_RECORD_FOUND
from ....external_api.utils.clarify_util import fetch_pep_adverseMedia_screeningStatus

logger = logging.getLogger(__name__)


def clarify_api_wrapper(data: dict, tenant: str, internal_reference: str, external_reference: str,
                        session_id=None) -> dict:
    clarify_response = {
        "pep": True,
        "adverseMedia": True,
        "screeningStatus": True
    }

    res = clarify_api_name(
        data=data,
        internal_reference=internal_reference,
        external_reference=external_reference,
        tenant=tenant,
        session_id=session_id

    )
    logger.info(f"Response of Clarify API NAME is: {res}")
    if res["status"] == SUCCESS:
        details = res.get("details")
        if details == CLARIFY_NAME_NO_RECORD_FOUND:
            clarify_response["pep"] = False
            clarify_response["adverseMedia"] = False
            clarify_response["screeningStatus"] = False
            return {"status": SUCCESS, "details": clarify_response, "message": "fetched clarify data Successfully", }
        else:
            res_name_nat = clarify_api_name_nat(
                data=data,
                internal_reference=internal_reference,
                external_reference=external_reference,
                tenant=tenant,
                session_id=session_id
            )
            logger.info(f"Response of Clarify API NAME NAT is: {res_name_nat}")
            if res_name_nat["status"] == SUCCESS:
                details_nat = res_name_nat.get("details")
                if details_nat.get("matchedRecords") == CLARIFY_NAME_NAT_NO_RECORD_FOUND:
                    clarify_response["pep"] = False
                    clarify_response["adverseMedia"] = False
                    clarify_response["screeningStatus"] = False
                    return {"status": SUCCESS, "details": clarify_response,
                            "message": "fetched clarify data Successfully"}
                else:
                    modified_clarify_response = fetch_pep_adverseMedia_screeningStatus(details_nat)
                    return {"status": SUCCESS, "details": modified_clarify_response,
                            "message": "fetched clarify data Successfully"}
            else:
                return {"status": FAILED, "details": clarify_response,
                        "message": res_name_nat.get("message", "Clarify API failed")}

    else:
        return {"status": FAILED, "details": clarify_response, "message": res.get("message", "Clarify API failed")}
