#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):

    profile = self.slots.get("slot_profile", {})
    lc_number = self.slots.get("slot_lc_number", "")

    # ✅ Extract ONLY Bill of Lading data
    doc_data = (
        profile
        .get("lc_details", {})
        .get(lc_number, {})
        .get("documents_present", {})
        .get("Bill of Lading", {})
    )

    logger.info(f"BILL OF LADING DATA: {doc_data}")

    doc_name = "Bill of Lading UCP600"
    doc_type = "bill_of_lading"

    self.slots["slot_doc_data"] = doc_data
    self.slots["slot_doc_name"] = doc_name
    self.slots["slot_doc_type"] = doc_type