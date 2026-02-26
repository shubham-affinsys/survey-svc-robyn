import json
import logging
import requests
import urllib3
from .bypass_response.bypass_get_accounts_from_cif_api import SUCCESS_BYPASS_GET_ACCOUNTS_FROM_CIF_API
from .payload.get_accounts_from_cif_api_payload import get_accounts_from_cif_payload
from .config.constants import (CONNECTION_ERROR,
                               TIMEOUT_ERROR,
                               UNHANDLED_EXCEPTION,
                               ERROR,
                               API_STATUS_OTHER_THAN_200,
                               RESPONSE,
                               REQUEST,
                               STANDARD_EXCEPTION,
                               SUCCESS,
                               API_HEADERS,
                               FAILED,
                               DATA_KEY_MISSING,
                               MALFORMED_API_RESPONSE,
                               INVALID_API_STATUS,
                               NO_CIF_FOUND
                               )
from .config.api_logger import coblogger
from .config.journey_config import (VERIFY_SSL,
                                    ENABLE_API_LOGGING,
                                    BYPASS_GET_ACCOUNTS_FROM_CIF_API,
                                    GET_ACCOUNTS_FROM_CIF_ENDPOINT,
                                    GET_ACCOUNTS_FROM_CIF_TIMEOUT)
from .utils.time_utils import timeit
from ..accessory_extension.config.config import ALLOWED_PRODUCTS_FOR_CARDS, ALLOWED_PRODUCTS_FOR_CHEQUES

logger = logging.getLogger(__name__)
urllib3.disable_warnings()

GET_ACCOUNTS_FROM_CIF_API_NAME = 'Account List API'



@timeit
def get_accounts_from_cif(data: dict, tenant: str, internal_reference, external_reference, session_id=None) -> dict:
    if BYPASS_GET_ACCOUNTS_FROM_CIF_API:
        logger.warning(f"{GET_ACCOUNTS_FROM_CIF_API_NAME} bypassed")
        return SUCCESS_BYPASS_GET_ACCOUNTS_FROM_CIF_API
    else:
        url = GET_ACCOUNTS_FROM_CIF_ENDPOINT
        body, request_id = get_accounts_from_cif_payload(data=data)
        try:
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                    stage=REQUEST,
                    status=None,
                    data=body,
                    endpoint=url,
                    exception=None,
                )

            logger.info(f"Calling API : {GET_ACCOUNTS_FROM_CIF_API_NAME}")
            logger.info(f"ACCOUNT_LIST_API = {external_reference}")
            logger.info(f"ACCOUNT_LIST_API = {internal_reference} - {request_id}")
            logger.info(f"{GET_ACCOUNTS_FROM_CIF_API_NAME} - URL : {url}")
            logger.info(f"{GET_ACCOUNTS_FROM_CIF_API_NAME} - Request : {body}")

            response = requests.post(url,
                                     data=json.dumps(body),
                                     headers=API_HEADERS,
                                     verify=VERIFY_SSL,
                                     timeout=GET_ACCOUNTS_FROM_CIF_TIMEOUT)

            logger.info(f"{GET_ACCOUNTS_FROM_CIF_API_NAME} Status Code : {response.status_code}")
            logger.info(f"{GET_ACCOUNTS_FROM_CIF_API_NAME} Response :  {response.text}")

            if response.status_code == 200:
                res = json.loads(response.text)
                if "data" in res:

                    if res["status"]["isSuccess"]:
                        if "accounts" in res["data"]:
                            if len(res["data"]["accounts"]) == 0:
                                if ENABLE_API_LOGGING:
                                    coblogger.log_apis(
                                        tenant=tenant,
                                        request_id=request_id,
                                        session_id=session_id,
                                        internal_reference=internal_reference,
                                        external_reference=external_reference,
                                        api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                                        stage=RESPONSE,
                                        status=response.status_code,
                                        data=response.text,
                                        endpoint=url,
                                        exception=NO_CIF_FOUND,
                                    )
                                return {
                                    "status": FAILED,
                                    "message": NO_CIF_FOUND,
                                }
                            else:
                                cust_accounts = {}
                                for account in res["data"]["accounts"]:
                                    product_code = account['productCode']
                                    issue_card, issue_cheque = (lambda pc: (pc in ALLOWED_PRODUCTS_FOR_CARDS, pc in ALLOWED_PRODUCTS_FOR_CHEQUES))(product_code)
                                    cust_accounts[account["accountId"]] = {
                                        "customer_id": data["user_cif"],
                                        "acc_num": account["accountId"],
                                        "prod_type": account["productType"],
                                        "acc_name": account["accountName"],
                                        "branch_id": account["branchId"],
                                        "branch_desc": account['branchDesc'],
                                        "account_currency_code": account['acctCurrencyCode'],
                                        "product_code": product_code,
                                        "issue_card": issue_card,
                                        "issue_cheque": issue_cheque
                                    }
                                    """
                                    format of cust_accounts:
                                    {'022680': {'customer_id': '1234', 'acc_num': '0002703022680', 'prod_type': 'ODA', 'acc_name': 'NORTHWARD HO (PTY) LTD', 'branch_id': '008', 'branch_desc': 'MAUN BRANCH', 'account_currency_code': 'USD'},
                                     '022681': {'customer_id': '1234', 'acc_num': '0002703022681', 'prod_type': 'ODA', 'acc_name': 'NORTHWARD HO (PTY) LTD- 1', 'branch_id': '008-1', 'branch_desc': 'MAUN BRANCH-1', 'account_currency_code': 'USD -1'}}
                                    """

                                if ENABLE_API_LOGGING:
                                    coblogger.log_apis(
                                        tenant=tenant,
                                        request_id=request_id,
                                        session_id=session_id,
                                        internal_reference=internal_reference,
                                        external_reference=external_reference,
                                        api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                                        stage=RESPONSE,
                                        status=response.status_code,
                                        data=response.text,
                                        endpoint=url,
                                        exception=None,
                                    )

                                    return {
                                        "status": SUCCESS,
                                        "cust_accounts": cust_accounts,
                                        "message": "Accounts Found",
                                    }
                                else:
                                    if ENABLE_API_LOGGING:
                                        coblogger.log_apis(
                                            tenant=tenant,
                                            request_id=request_id,
                                            session_id=session_id,
                                            internal_reference=internal_reference,
                                            external_reference=external_reference,
                                            api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                                            stage=RESPONSE,
                                            status=response.status_code,
                                            data=response.text,
                                            endpoint=url,
                                            exception=None,
                                        )
                                    return {
                                        "status": FAILED,
                                        "message": NO_CIF_FOUND,
                                    }
                        else:
                            if ENABLE_API_LOGGING:
                                coblogger.log_apis(
                                    tenant=tenant,
                                    request_id=request_id,
                                    session_id=session_id,
                                    internal_reference=internal_reference,
                                    external_reference=external_reference,
                                    api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                                    stage=RESPONSE,
                                    status=response.status_code,
                                    data=response.text,
                                    endpoint=url,
                                    exception=NO_CIF_FOUND,
                                )
                            return {
                                "status": FAILED,
                                "message": NO_CIF_FOUND,
                            }

                    elif res["status"]["errorCode"] == "ERR373":
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=NO_CIF_FOUND,
                            )
                        return {
                            "status": FAILED,
                            "message": NO_CIF_FOUND,
                        }

                    elif not res["status"]["isSuccess"]:
                        if ENABLE_API_LOGGING:
                            coblogger.log_apis(
                                tenant=tenant,
                                request_id=request_id,
                                session_id=session_id,
                                internal_reference=internal_reference,
                                external_reference=external_reference,
                                api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                                stage=RESPONSE,
                                status=response.status_code,
                                data=response.text,
                                endpoint=url,
                                exception=INVALID_API_STATUS,
                            )
                            return {"status": FAILED, "message": INVALID_API_STATUS}

                        else:
                            if ENABLE_API_LOGGING:
                                coblogger.log_apis(
                                    tenant=tenant,
                                    request_id=request_id,
                                    session_id=session_id,
                                    internal_reference=internal_reference,
                                    external_reference=external_reference,
                                    api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                                    stage=RESPONSE,
                                    status=response.status_code,
                                    data=response.text,
                                    endpoint=url,
                                    exception=MALFORMED_API_RESPONSE,
                                )
                            return {"status": FAILED, "message": MALFORMED_API_RESPONSE}

                else:
                    if ENABLE_API_LOGGING:
                        coblogger.log_apis(
                            tenant=tenant,
                            request_id=request_id,
                            session_id=session_id,
                            internal_reference=internal_reference,
                            external_reference=external_reference,
                            api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                            stage=RESPONSE,
                            status=response.status_code,
                            data=response.text,
                            endpoint=url,
                            exception=DATA_KEY_MISSING,
                        )
                        return {
                            "status": FAILED,
                            "message": DATA_KEY_MISSING,
                        }

            else:
                if ENABLE_API_LOGGING:
                    coblogger.log_apis(
                        tenant=tenant,
                        request_id=request_id,
                        session_id=session_id,
                        internal_reference=internal_reference,
                        external_reference=external_reference,
                        api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                        stage=RESPONSE,
                        status=response.status_code,
                        data=response.text,
                        endpoint=url,
                        exception=API_STATUS_OTHER_THAN_200,
                    )
                return {"status": ERROR, "message": API_STATUS_OTHER_THAN_200}

        except requests.exceptions.ConnectionError as e:
            logger.exception(f"{GET_ACCOUNTS_FROM_CIF_API_NAME} : VPN Connectivity Lost.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=CONNECTION_ERROR,
                )
            return {"status": FAILED, "message": CONNECTION_ERROR}

        except requests.exceptions.Timeout as e:
            logger.exception(f"{GET_ACCOUNTS_FROM_CIF_API_NAME} : Request Timeout.... : {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=TIMEOUT_ERROR,
                )
            return {"status": FAILED, "message": TIMEOUT_ERROR}

        except Exception as e:
            logger.exception(f"{GET_ACCOUNTS_FROM_CIF_API_NAME} : Exception is {e}")
            if ENABLE_API_LOGGING:
                coblogger.log_apis(
                    tenant=tenant,
                    request_id=request_id,
                    session_id=session_id,
                    internal_reference=internal_reference,
                    external_reference=external_reference,
                    api=GET_ACCOUNTS_FROM_CIF_API_NAME,
                    stage=RESPONSE,
                    status=None,
                    data=None,
                    endpoint=url,
                    exception=None,
                )
            return {"status": ERROR, "message": UNHANDLED_EXCEPTION}
