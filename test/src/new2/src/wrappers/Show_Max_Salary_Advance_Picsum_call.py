#wrapper
from core.utils import wrappers
import logging
import json
logger = logging.getLogger(__name__)
class ShowMaxSalaryAdvancePicsumcall(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    
    # This is part of migration and needs to be migrated
    request = self.slots["slot_max_salary_image"]
    loaded_request = json.loads(request)
    self.slots["slot_max_salary_image"] = {
        "template" : loaded_request.get("txn_template"),
        "data":{
            "data" : loaded_request.get("data")
        }
    }
    response = self.call_api(api_name = "Show Max Salary Advance Picsum call")
    self.slots["slot_max_salary_image"] = request

    if response.status_code == 200:
        self.slots["picsum_res"] = {"path":response.json().get("result")}

