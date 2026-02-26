#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    
    profile = self.slots.get("slot_profile", {})
    lc_number = self.slots.get("slot_lc_number", "")
    lc_details = profile.get("lc_details", {}).get(lc_number, {})
    lc_data = lc_details.get("lc_data", {})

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

    lc_export_payment_types = []
    for key, value in profile.get("lc_details", {}).items():
        lc_type = value.get("lc_data", {}).get("type", "")
        if lc_type:
            lc_export_payment_types.append({
                "title": f"For {lc_type} LC",
                "type": "payload",
                "payload": f"for_{lc_type.lower()}_lc"
            })

    logger.info(f"LC DETAILS: {lc_details}")
    logger.info(f"LC DATA: {lc_data}")
    self.slots["slot_lc_export_current_shipment_date"] = lc_data.get("shipment", {}).get("latest_shipment_date", "")
    self.slots["slot_lc_export_expiry_date"] = lc_data.get("expiry_date", "")
    self.slots["slot_lc_export_port_of_loading"] = lc_data.get("shipment", {}).get("port_of_loading", "")
    self.slots["slot_lc_export_mode_of_transport"] = lc_details.get("documents_present", {}).get("Insurance Certificate", {}).get("voyage", {}).get("mode_of_transport", "")
    self.slots["slot_lc_export_required_documents"] = required_documents
    self.slots["slot_lc_export_payment_types"] = lc_export_payment_types
    self.slots["slot_lc_export_period_days_after_shipment"] = lc_data.get("presentation", {}).get("period_days_after_shipment", "")
    logger.info(f"slot_lc_export_current_shipment_date: {self.slots.get('slot_lc_export_current_shipment_date')}")
    logger.info(f"slot_lc_export_port_of_loading: {self.slots.get('slot_lc_export_port_of_loading')}")