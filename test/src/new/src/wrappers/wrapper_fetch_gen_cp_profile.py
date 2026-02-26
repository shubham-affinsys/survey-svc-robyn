# wrapper
from core.utils import wrappers
import importlib
import logging
import requests
import json
from ..utils import story

logger = logging.getLogger(__name__)

from typing import List, Dict, Any
from collections import defaultdict

TENANT = "mashreqdemo"

class WrapperFetchCohortProfile(wrappers.BaseWrapper):
    # def prepare_llm_payload(self, profile_response, reco_response):
    #     self.slots["slot_user_profile_raw"] = profile_response["simple_attributes"]
    #     # self.slots["slot_user_profile"] = company_story(profile_response["simple_attributes"], reco_response)
    #     self.slots["slot_profile_feteched"] = "yes"

    async def __call__(self, *args, **kwargs):
        # if self.slots["slot_profile_feteched"] == "yes" and self.slots["slot_user_profile"] is not None :
        #     return
        # Profile Info
        profile_payload = {
            "auth": {
                "user_id": self.slots["slot_rmn"],
                "provider": "corporate-onboarding",
            },
        }
        cookies = {
            "tenant": f"{TENANT}",
        }
        headers = {
            "Content-Type": "application/json",
        }
        profile_response = requests.post(
            "http://bud-core-profile-svc-svc:8511/profile/profile_manager/retrieve/",
            cookies=cookies,
            headers=headers,
            json=profile_payload,
            timeout=120,
        )
        logger.debug(f"Profile Response---->{profile_response.text}")

        if profile_response.status_code == 200:
            profile_id = profile_response.json()["profile_id"]
        else:
            self.slots["slot_user_profile"] = {
                "user_data": {
                    "user_info": "",
                    "Products": "",
                },
                "cohort_desc": "",
                "tags": "",
                "products": "",
            }
            self.slots["slot_profile_feteched"] = "yes"