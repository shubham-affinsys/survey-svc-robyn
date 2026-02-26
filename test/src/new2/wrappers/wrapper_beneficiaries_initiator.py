#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):

    beneficiary = self.slots.get("BENEFICIARIES")

    if beneficiary is None:
        self.slots["BENEFICIARIES"] = {
                                    "1234567890": {
                                        "beneficiaryName": "Rahul Sharma",
                                        "beneficiaryNickName": "Rahul Office",
                                        "beneficiaryPhoneNumber": "9876543210",
                                        "beneficiaryIFSCCode": "HDFC0001234"
                                        },

                                    "2345678901": {
                                        "beneficiaryName": "Ananya Verma",
                                        "beneficiaryNickName": "Anu Home",
                                        "beneficiaryPhoneNumber": "9123456780",
                                        "beneficiaryIFSCCode": "ICIC0005678"
                                        },

                                    "3456789012": {
                                        "beneficiaryName": "John Doe",
                                        "beneficiaryNickName": "John Travel",
                                        "beneficiaryPhoneNumber": "7700909090",
                                        "beneficiaryIFSCCode": "SBIN0004321"
                                        },
                                    "status" : "not_empty"
                                }

    self.slots["slot_beneficiary_name_payload"] = None
    self.slots["slot_beneficiary_nick_name_payload"] = None
    self.slots["slot_beneficiary_phone_number_payload"] = None
    self.slots["slot_beneficiary_ifsc_code_payload"] = None
    self.slots["slot_beneficiary_extra_data"] = None