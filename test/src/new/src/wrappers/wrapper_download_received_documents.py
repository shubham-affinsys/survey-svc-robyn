#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    

    profile = self.slots.get("slot_profile", {})
    logger.info(f"---------Profile---------: {profile}")
    lc_number = self.slots.get("slot_lc_number", "")
    logger.info(f"-------LC Number-------------: {lc_number}")
    

    # doc_data = profile.get("lc_details", {}).get(lc_number, {})
    lc_details = profile.get("lc_details", {}).get(lc_number, {})
    logger.info(f"--------Documents LC Details Payload---------: {lc_details}")

    self.slots["slot_lc_export_user_choice"] = "auto_generate_draft_documents"

    self.slots["slot_commercial_invoice"] = lc_details.get("documents_present", {}).get("Commercial Invoice", {})
    self.slots["slot_packing_list"] = lc_details.get("documents_present", {}).get("Packing List", {})
    self.slots["slot_bill_of_lading"] = lc_details.get("documents_present", {}).get("Bill of Lading", {})
    self.slots["slot_certificate_of_origin"] = lc_details.get("documents_present", {}).get("Certificate of Origin", {})
    self.slots["slot_insurance_certificate"] = lc_details.get("documents_present", {}).get("Insurance Certificate", {})