import logging
from .minio_to_base64 import convert_minio_to_base64
from retail_onboarding.models import RetailProductMapping

from ...utils import fetch_signature_link

logger = logging.getLogger(__name__)


def secondary_account_payload_wrapper(data: dict, additional_data: dict, application_data: dict, submit_by) -> dict:
        product_key = application_data["product_id"]
        obj = RetailProductMapping.objects.filter(product_key=product_key).values().first()
        gl_subhead_code = obj["gl_subhead_code"]
        logger.info(f"gl_subhead_code-->{gl_subhead_code}")
        payload = {
                "request_id": "ACC",
                "cif": application_data["cif"],
                "first_name": application_data["first_name"],
                "last_name": application_data["last_name"],
                "sol_id": application_data["application_branch_code"],
                "gl_sub_head_code": gl_subhead_code,
                "scheme_code": data.get("account_information", {}).get("scheme_code", {}).get("value", {}).get("value"),
                "scheme_type": data.get("account_information", {}).get("account_type", {}).get("value", {}).get(
                "value"),
                "acct_currency": data.get("account_information", {}).get("account_currency_code", {}).get("value",
                                                                                                  {}).get(
                "value"),
                "frequency_of_statement": data.get("account_information", {}).get("secondary_delivery_frequency",
                                                                          {}).get("value", {}).get("value"),
                "require_statement_delivery": data.get("account_information", {}).get("req_statement_delivery", {}).get(
                "value", {}).get("value"),
                "statement_delivery_channel": data.get("account_information", {}).get("secondary_delivery_channel",
                                                                              {}).get("value", {}).get("value"),
                "signature_base_64": convert_minio_to_base64(fetch_signature_link(data)),
                "maker_id": application_data["created_by"],
                "verifier_id": submit_by,
                "cob_application_number": application_data["external_reference"]
        }
        return payload
