#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.info("In (wrapper_insurance_policies) collecting all insurance policies....")

    response = self.slots["slot_insurance_policies_res"]
    logger.debug(f"API Response: {response}")
    logger.debug(f"API Status Code: {self.slots.get('api_status_code')}")

    policies = response.get("policies")
    policy_list = [ {
      "title": policy["insurance_type"]+f"({policy['policy_id']})",
      "type": "payload",
      "payload": policy["policy_id"]
    } for policy in policies]

    self.slots["slot_insurance_policy_list"] = policy_list