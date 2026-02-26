from .router import BaseScreenRouter, Router
from datetime import datetime
from ...utils.bb_utility_methods import get_current_uae_date

@Router.add_route("FORMS_ID_3X1_ETB_AECB_CONSENT")
class AecbConsentRouter(BaseScreenRouter):

    def etb_aecb_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        doj = datetime.strptime(data.get("date"), "%Y-%m-%d").strftime('%Y%m%d') # YYYYMMDD
        self.slots["slot_doj"] = doj
        return self.end_form_response(data, request)

    def init_handler(self, request, *args, **kwargs):
        _, b = get_current_uae_date()

        return {
            "screen": "ETB_AECB",
            "data": {
                "dojmindate": "1980-01-01", # 01/01/1980 #"-1451692800000", # 01/01/1924
                "dojmaxdate": str(b)[:10]
            }
        }