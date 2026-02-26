from .router import BaseScreenRouter, Router


@Router.add_route("FORMS_ID_LEAD_NTB")
class LeadFormRouter(BaseScreenRouter):
    LEAD = "LEAD"

    def init_handler(self, request, *args, **kwargs):
        return {
            "screen": "LEAD",
            "data": {"product_type": self.slots["slot_product_type"]},
        }

    def lead_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        for k, v in data.items():
            self.slots[f"slot_{k}"] = v

        return self.end_form_response(data, request)
