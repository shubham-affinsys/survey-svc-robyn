import logging
from ...wrappers.onboarding.wrappers.create_agreement_wrapper import (
    create_agreement_wrapper,
)
from ...wrappers.onboarding.wrappers.retrieve_agreement_wrapper import (
    retrieve_agreement_wrapper,
)
from ...wrappers.onboarding.wrappers.finalize_agreement_wrapper import (
    finalize_agreement_wrapper,
)
from ...external_api.config.constants import SUCCESS, FAILED

logger = logging.getLogger(__name__)

def create_agreement_for_subapp(internal_reference, external_reference, currencyId, customerCDigit, customerId, additional_data, tenant):
    create_agreement_payload = {
        "currency": currencyId,
        "customerCDigit": customerCDigit,
        "customerId": customerId,
    }

    logger.info(
        f"Constructed Payload is ---------- {create_agreement_payload}"
    )
    try:
        create_agreement_result = create_agreement_wrapper(
                        data=create_agreement_payload,
                        tenant=tenant,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                    )
        logger.info(
                        f"Create Agreement Result is ---------{create_agreement_result}"
                    )
        if create_agreement_result["status"] == SUCCESS:
            logger.info(f"create agreement api Success")
            create_agreement_response = {
                "status": SUCCESS,
                "agreementSN": create_agreement_result.get("agreementSN", ""),
                "customerId": create_agreement_result.get("customerId", ""),
                "profitsAccountNumber": create_agreement_result.get(
                    "profitsAccountNumber", ""
                ),
                "profitsAccountCd": create_agreement_result.get(
                    "profitsAccountCd", ""
                ),
                "profitsAccountAgrSn": create_agreement_result.get(
                    "profitsAccountAgrSn", ""
                ),
                "profitsAccountPrftSystem": create_agreement_result.get(
                    "profitsAccountPrftSystem", ""
                ),
                "profitsAccountProductId": create_agreement_result.get(
                    "profitsAccountProductId", ""
                ),
            }
            logger.info(
                f"Create agreement Result constructed for additional data ---------{create_agreement_response}"
            )
            additional_data["create_agreement_result"] = (
                            create_agreement_response
                        )

            logger.info(f"Constructing payload for Retrieve Agreement Request")
            retrieve_agreement_payload = {
                "customerCDigit": customerCDigit,
                "customerId": customerId,
                "profitsAccountNumber": create_agreement_result.get(
                    "profitsAccountNumber", ""
                ),
                "profitsAccountCd": create_agreement_result.get(
                    "profitsAccountCd", ""
                ),
            }
            logger.info(
                f"Constructed Payload is ---------- {retrieve_agreement_payload}"
            )
            retrieve_agreement_result = retrieve_agreement_wrapper(
                data=retrieve_agreement_payload,
                tenant=tenant,
                internal_reference=internal_reference,
                external_reference=external_reference,
            )
            logger.info(
                f"Retrieve Agreement Result is ---------{retrieve_agreement_result}"
            )
            if retrieve_agreement_result["status"] == SUCCESS:
                logger.info(f"retrieve agreement api Success")
                retrieve_agreement_response = {
                    "status": SUCCESS,
                    "agreementSN": retrieve_agreement_result.get(
                        "agreementSN", ""
                    ),
                    "outAgreementTmstamp": retrieve_agreement_result.get(
                        "outAgreementTmstamp", ""
                    ),
                }
                logger.info(
                    f"Retrieve agreement Result constructed for additional data ---------{retrieve_agreement_response}"
                )
                additional_data["retrieve_agreement_result"] = (
                    retrieve_agreement_response
                )

                logger.info(
                    f"Constructing payload for Finalize Agreement Request"
                )
                finalize_agreement_payload = {
                    "customerCDigit": customerCDigit,
                    "customerId": customerId,
                    "profitsAccountNumber": create_agreement_result.get(
                        "profitsAccountNumber", ""
                    ),
                    "profitsAccountCd": create_agreement_result.get(
                        "profitsAccountCd", ""
                    ),
                    "outAgreementTmstamp": retrieve_agreement_result.get(
                        "outAgreementTmstamp", ""
                    ),
                    "currency": currencyId,
                }
                logger.info(
                    f"Constructed Payload is ---------- {finalize_agreement_payload}"
                )
                finalize_agreement_result = finalize_agreement_wrapper(
                    data=finalize_agreement_payload,
                    tenant=tenant,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                )
                logger.info(
                    f"Finalize Agreement Result is ---------{finalize_agreement_result}"
                )

                if finalize_agreement_result["status"] == SUCCESS:
                    logger.info(f"finalize agreement api Success")
                    finalize_agreement_response = {
                        "status": SUCCESS,
                        "agreementSN": finalize_agreement_result.get(
                            "agreementSN", ""
                        ),
                        "profitsAccountNumber": finalize_agreement_result.get(
                            "profitsAccountNumber", ""
                        ),
                        "profitsAccountCd": finalize_agreement_result.get(
                            "profitsAccountCD", ""
                        ),
                    }
                    logger.info(
                        f"Finalize agreement Result constructed for additional data ---------{finalize_agreement_response}"
                    )
                    additional_data["finalize_agreement_result"] = (
                        finalize_agreement_response
                    )
                    return {
                        "status": SUCCESS,
                        "stage": "COMPLETE",
                        "additional_data": additional_data
                    }
                else:
                    return {
                        "status": FAILED,
                        "stage": "FINALIZE",
                        "additional_data" : additional_data
                    }
            else:
                return {
                    "status": FAILED,
                    "stage": "RETRIEVAL",
                    "additional_data": additional_data
                }
        else:
            return {
                "status": FAILED,
                "stage": "CREATION",
                "additional_data": additional_data
            }
    except Exception as e:
        logger.error(e)
        return {
            "status": FAILED,
            "stage": "ERROR",
            "additional_data": additional_data
        }




