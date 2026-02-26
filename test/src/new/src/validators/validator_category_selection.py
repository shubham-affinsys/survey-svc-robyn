from core.utils import validators

import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


class CategorySelection(validators.BaseValidator):
    async def __call__(self, *args, **kwargs):
        logger.debug("Select Category Validator triggered...")
        user_input = str(self.value)
        MAX_RETRIES_LIMIT = self.slots.get("MAX_RETRIES_LIMIT", 3)    
        # current_intent = await self.get_intent(self.value)
        current_intent = user_input.lower()
        logger.debug(f"user intent================> {current_intent}")
        logger.info(f"User input : {user_input}")
        slot_categories_list = self.slots.get("slot_categories_list")
        
        slot_display_category_list = self.slots.get("slot_display_category_list")
        slot_category_details = self.slots.get("slot_category_details")
        slot_account_number = ""
        if current_intent.lower() in ["cancel", "no"]:
            logger.debug("user cancelled...")
            self.slots["slot_display_label_list"] = None
            self.slots["slot_final_log_to_producer"] = self.log_stage(
                "Final Response", "User Aborted", "User Cancelled"
            )
            await self.validation_failure(
                flow_end_utter="utter_cancelled", flow_end=True
            )
        else:
            slot_selected_category_name = []
            for index, quickreply in enumerate(slot_display_category_list):
                if user_input == quickreply["payload"]:
                    slot_selected_category = slot_category_details[index]
                    logger.info(f"slot_selected_category ---> {slot_selected_category}")
                    if slot_selected_category.get("subcategory"):
                        logger.info("Going into subcategory")
                        self.slots["slot_continue"] = "yes"
                        self.slots["slot_selected_category_list"] = slot_selected_category.get("subcategory")
                    else:
                        logger.info("Subcategory selected.")
                        self.slots["slot_continue"] = "no"
                        self.slots["slot_parent_category_id"] = slot_selected_category.get("parent_category")
                        self.slots["slot_subcategory_id"] = slot_selected_category.get("id")
                        if not self.slots["slot_parent_category_id"]:
                            self.slots["slot_parent_category_id"] = slot_selected_category.get("id")
                            self.slots["slot_subcategory_id"] = None
                        self.slots["slot_selected_category"] = None
                        self.slots["slot_selected_category_list"] = None

            if not self.slots["slot_continue"]:
                await self.validation_failure(
                    max_retries=MAX_RETRIES_LIMIT,
                    validation_failure_utter="utter_re_ask_complaint_category",
                    max_retries_reached_utter="utter_max_retries",
                )