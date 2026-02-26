#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):

    self.slots["BENEFICIARIES"] = self.slots.get("BENEFICIARIES", {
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
                                        }
                                })