from core.utils import validators
import logging

MAX_RETRIES_LIMIT = 3

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

class CategorySelection(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        user_input = str(self.value).lower()
        continue_complaint_category = ""
        
        display_category_list = self.slots.get("slot_display_complaint_category_list", [])
        category_details = self.slots.get("slot_complaint_category_details", [])

        if user_input in ["cancel", "no", "none", "exit", "abort", "discontinue", "null"]:
            self.slots["slot_display_complaint_label_list"] = None
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "User Aborted", "User Cancelled"
            )
            await self.validation_failure(flow_end_utter="utter_cancelled", flow_end=True)

        else:
            matched_category = None

            for index, quickreply in enumerate(display_category_list):
                if user_input == quickreply.get("payload", "").lower():
                    matched_category = category_details[index]
                    break

            if matched_category:
                if matched_category.get("subcategory"):
                    continue_complaint_category = "yes"
                    self.slots["slot_selected_complaint_category_list"] = matched_category.get("subcategory")
                else:
                    continue_complaint_category = "no"
                    self.slots["slot_parent_complaint_category_id"] = matched_category.get("parent_category") or matched_category.get("id")
                    self.slots["slot_complaint_subcategory_id"] = None if not matched_category.get("parent_category") else matched_category.get("id")
                    self.slots["slot_selected_complaint_category"] = None
                    self.slots["slot_selected_complaint_category_list"] = None
            else:
                await self.validation_failure(
                    max_retries=MAX_RETRIES_LIMIT,
                    validation_failure_utter="utter_re_ask_complaint_category",
                    max_retries_reached_utter="utter_max_retries_reached_complaint_category"
                )

        self.slots["slot_continue_complaint_category"] = continue_complaint_category