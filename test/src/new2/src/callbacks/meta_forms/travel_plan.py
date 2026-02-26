from .router import BaseScreenRouter, Router
from ...utils.bb_utility_methods import countires_dict
from datetime import datetime

COUNTRIES = countires_dict.copy()
FORMAT = """
Traveling Country: {traveling_country}
Departure Date: {departure_date} 
Return Date: {return_date} 
Contact Number: {contact_number}
"""


# @Router.add_route("FORMS_ID_TRAVEL_PLAN")
class LeadFormRouter(BaseScreenRouter):
    COLLECT_DETAILS_ONE = "COLLECT_DETAILS_ONE"
    COLLECT_DETAILS_TWO = "COLLECT_DETAILS_TWO"
    DISPLAY_DETAILS = "DISPLAY_DETAILS"

    def init_handler(self, request, *args, **kwargs):
        self.slots["slot_travel_details_list"] = []
        return {
            "screen": self.COLLECT_DETAILS_ONE,
            "data": {
                "countries": [{"id": v["code"], "title": k} for k,v in COUNTRIES.items()],
            },
        }

    def collect_details_one_handler(self, request, *args, **kwargs):
        from zoneinfo import ZoneInfo

        tz = ZoneInfo("Asia/Dubai")
        details_list = self.slots["slot_travel_details_list"] or []
        departure_date = datetime.fromtimestamp(
            int(request.decrypted_body.get("data").get("departure_date")) / 1000, tz=tz
        ).strftime("%d/%m/%Y")
        return_date = datetime.fromtimestamp(
            int(request.decrypted_body.get("data").get("return_date")) / 1000, tz=tz
        ).strftime("%d/%m/%Y")

        details_list.append(
            {
                **request.decrypted_body.get("data"),
                "departure_date": departure_date,
                "return_date": return_date,
            }
        )
        self.slots["slot_travel_details_list"] = details_list

        return {
            "screen": self.DISPLAY_DETAILS,
            "data": {
                "details": "\n".join([FORMAT.format(**i) for i in details_list]),
            },
        }

    def collect_details_two_handler(self, request, *args, **kwargs):
        from zoneinfo import ZoneInfo

        tz = ZoneInfo.timezone("Asia/Dubai")
        details_list = self.slots["slot_travel_details_list"] or []
        departure_date = datetime.fromtimestamp(
            int(request.decrypted_body.get("data").get("departure_date")) / 1000, tz=tz
        ).strftime("%d/%m/%Y")
        return_date = datetime.fromtimestamp(
            int(request.decrypted_body.get("data").get("return_date")) / 1000, tz=tz
        ).strftime("%d/%m/%Y")

        details_list.append(
            {
                **request.decrypted_body.get("data"),
                "departure_date": departure_date,
                "return_date": return_date,
            }
        )
        self.slots["slot_travel_details_list"] = details_list

        return {
            "screen": self.DISPLAY_DETAILS,
            "data": {
                "details": "\n".join([FORMAT.format(**i) for i in details_list]),
            },
        }

    def display_details_handler(self, request, *args, **kwargs):
        return {
            "screen": self.COLLECT_DETAILS_TWO,
            "data": {
                "countries": [{"id": i, "title": i} for i in COUNTRIES],
            },
        }
