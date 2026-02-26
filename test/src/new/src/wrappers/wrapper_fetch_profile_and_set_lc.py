#wrapper
from core.utils import wrappers
import logging
import requests
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    
    mobile_number = self.slots.get("slot_mobile_number", "") 
    TENANT = "mashreqdev"
    cookies = {
        "tenant": f"{TENANT}",
    }
    headers = {
        "Content-Type": "application/json",
    }

    profile_payload = {
        "channel": {
            "channel_id": mobile_number,
            "channel_name": "webchat"
        },
    }   
    try:
        response = requests.post(
            url="http://bud-core-profile-svc-svc:8511/profile/profile_manager/retrieve/",
            json=profile_payload,
            cookies=cookies,
            headers=headers,
            timeout=120
        )
        if response.status_code == 200:
            logger.info(f"----- PROFILE API SUCCESS------{response.status_code}")
            response = response.json()
            simple_attr = response.get("simple_attributes", {})
            self.slots["slot_profile"] = simple_attr
            logger.info(f"-----RESPONSE (simple_attr)------{simple_attr}")

            lc_details = simple_attr.get("lc_details", {})
            lc_ids = []
            lc_quick_replies = []
            for key, value in lc_details.items():
                lc_id = value.get("lc_data", {}).get("lc_id", "")
                lc_type = value.get("lc_data", {}).get("type", "")
                
                if lc_id:
                    lc_ids.append(lc_id)
                    lc_quick_replies.append({
                        "title": f"{lc_id}",
                        "type": "payload",
                        "payload": lc_id
                    })

            self.slots["slot_lc_ids"] = lc_ids
            self.slots["slot_lc_quick_replies"] = lc_quick_replies
        else:
            logger.debug(f"----- PROFILE API FAILED------{response.status_code} AND RESPONSE {response}")

    except:
      logger.debug(f"----- PROFILE API FAILED------{response.status_code} AND RESPONSE {response}")