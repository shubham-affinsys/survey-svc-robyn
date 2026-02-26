from .router import BaseScreenRouter, Router


@Router.add_route("FORMS_ID_LEAD_ETB")
class LeadFormRouter(BaseScreenRouter):
    LEAD = "LEAD"

    def init_handler(self, request, *args, **kwargs):
        first_name = self.slots.get("slot_first_name", "")
        last_name = self.slots.get("slot_last_name", "")
        email = self.slots.get("slot_email", "")
        return {
            "screen": "LEAD",
            "data": {
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "first_name_enabled": bool(first_name),
                "last_name_enabled": bool(last_name),
                "email_enabled": bool(email),
                "product_type": self.slots["slot_product_type"],
            },
        }

    def lead_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        for k, v in data.items():
            self.slots[f"slot_{k}"] = v

        return self.end_form_response(data, request)
