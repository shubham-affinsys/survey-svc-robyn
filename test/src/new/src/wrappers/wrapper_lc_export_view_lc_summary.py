#wrapper
from core.utils import wrappers
import logging
import requests
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):

    lc_number = self.slots.get("slot_lc_number", "")
    profile = self.slots.get("slot_profile", {})
    logger.info(f"LC NUMBER: {lc_number}")
    logger.debug(f"Profile Data: {profile}")

    if not lc_number:
        logger.info(f"Missing LC Number {lc_number}")
    if not profile:
        logger.info(f"Missing Profile {profile}")

    lc_details = profile.get("lc_details", {}).get(lc_number, {})
    if not lc_details:
        logger.info(f"Missing LC Details {lc_details}")
    
    lc_data = lc_details.get("lc_data", {})
    if not lc_data:
        logger.info(f"Missing LC Data {lc_data}")

    required_documents = ""

    for doc in lc_data.get("documents_required", []):
        required_documents += f"\n Document Type: {doc.get('type', 'N/A')}\n"

        if "copies" in doc:
            required_documents += f"Copies: {doc['copies']}\n"

        if "signed" in doc:
            required_documents += f"Signed: {'Yes' if doc['signed'] else 'No'}\n"

        if "issued_by" in doc:
            required_documents += f"Issued By: {doc['issued_by']}\n"

        if "details" in doc:
            details = doc["details"]

            if "clean_on_board" in details:
                required_documents += f"Clean On Board: {'Yes' if details['clean_on_board'] else 'No'}\n"

            if "made_out_to_order" in details:
                required_documents += f"Made Out To Order: {'Yes' if details['made_out_to_order'] else 'No'}\n"

            if "freight" in details:
                required_documents += f"Freight: {details['freight']}\n"

            if "notify_parties" in details:
                required_documents += f"Notify Parties: {', '.join(details['notify_parties'])}\n"

    required_documents += "-" * 40 + "\n"

    logger.debug(f"LC DATA: {lc_data}")

    self.slots["slot_lc_export_applicant_buyer"] = lc_data.get("applicant", {}).get("name")
    self.slots["slot_lc_export_amount"] = lc_data.get("amount")
    self.slots["slot_lc_export_currency"] = lc_data.get("currency")
    self.slots["slot_lc_export_latest_shipment_date"] = lc_data.get("shipment").get("latest_shipment_date")
    self.slots["slot_lc_export_expiry_date"] = lc_data.get("expiry_date")
    self.slots["slot_lc_export_documents_required"] = required_documents
    self.slots["slot_lc_export_payment_term"] = lc_data.get("type")