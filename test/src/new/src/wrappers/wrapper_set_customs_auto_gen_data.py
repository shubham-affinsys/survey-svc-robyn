#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):

        doc = self.slots.get("slot_document","").lower()
        profile = self.slots.get("slot_profile")

        slot_doc_name = ""
        slot_doc_type = ""
        slot_doc_data = profile.get("lc_details").get(self.slots.get("slot_lc_number")).get("customs_data")
    

        if "bill" in doc or "draft" in doc:

            slot_doc_name = "Bill of Entry Draft"
            slot_doc_type = "bill-of-entry-draft"

        elif "duty" in doc or "estimation" :

            slot_doc_name = "Duty Estimation"
            slot_doc_type = "duty-estimation"

        elif "compliance" in doc:

            slot_doc_name = "Compliance Checklist"
            slot_doc_type = "compliance-checklist"

        self.slots["slot_doc_data"] = slot_doc_data
        self.slots["slot_doc_name"] = slot_doc_name
        self.slots["slot_doc_type"] = slot_doc_type