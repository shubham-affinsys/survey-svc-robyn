from .router import BaseScreenRouter, Router
from datetime import datetime
from ...utils.bb_utility_methods import get_current_uae_date

import logging

logger = logging.getLogger(__name__)

@Router.add_route("FORMS_ID_EMI_DEFERMENT")
class EmiDefermentForm(BaseScreenRouter):

    def eligible_finances_list_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        logger.debug(f"User selected finances --> {data['selected_finances']} ")
        self.slots["slot_selected_finances"] = data["selected_finances"]
        return self.end_form_response(data, request)

    def init_handler(self, request, *args, **kwargs):
        logger.debug("EMI Deferment form init..")
        return {
            "screen": "ELIGIBLE_FINANCES_LIST",
            "data": {
                "finances": self.slots["slot_eligible_finances"]
            }
        }