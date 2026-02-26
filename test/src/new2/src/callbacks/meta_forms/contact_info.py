import asyncio

from .router import BaseScreenRouter, Router
from datetime import datetime
import logging
logger = logging.getLogger(__name__)
from ...utils.bb_utility_methods import get_current_uae_date

@Router.add_route("FORMS_ID_CONTACT_INFO")
class ContactInfoRouter(BaseScreenRouter):
    CONTACT_INFO = "CONTACT_INFO"
    OTP = "OTP"
    EMIRATES = "EMIRATES"
    INIT = "INIT"
    KFS = "KFS"

    def contact_info_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        mobileNumber = data["mobileNumber"]
        email = data["email"]
        emirates = data["emirates"]
        logger.debug(f"emirates --> {emirates}")
        logger.debug(f"email ---> {email}")
        response_body = {
            "screen": "CONTACT_INFO_CONFIRM",
            "data": {
                "mobileNumber": mobileNumber,
                "email": email,
                "emirates": emirates,
                "otp_error_message": "",
                "resend_visibility": False,
            },
        }

        self.slots["slot_email"] = email
        if len(str(emirates)) != 15 or emirates[:3] != "784":
            response_body = {"data": {}}
            response_body["data"]["emirates_error_message"] = "Please enter a valid 15 digit Emirates ID starting with 784"
            response_body["screen"] = self.CONTACT_INFO
            response_body["data"]["email"] = email
            response_body["data"]["mobileNumber"] = mobileNumber

        else:
            self.slots["slot_NationId"] = emirates
            response_body["data"]["emirates_error_message"] = ""
            self.slots["slot_ntb_mobile"] = mobileNumber
            self.slots["slot_forms_result"] = None
            # self.perform_action_async("_call_otp")
            # if self.slots["slot_forms_result"]:
            #     return self.end_form_response({}, request)


        return response_body
    
    def contact_info_confirm_handler(self, request, *args, **kwargs):
        # if self.slots["slot_otp_is_generated"] != "yes":
        #     return self.end_form_response({"otp_generation_failed":True}, request)

        logger.debug("In contact confirmation handler.. ")

        logger.debug(f"Email --> {self.slots['slot_email']}")
        logger.debug(f"slot_ntb_mobile --> {self.slots['slot_ntb_mobile']}")
        logger.debug(f"slot_NationId --> {self.slots['slot_NationId']}")
        data = request.decrypted_body.get("data")
        data["email"] = self.slots["slot_email"]
        data["mobileNumber"] = self.slots["slot_ntb_mobile"]
        data["emirates"] = self.slots["slot_NationId"]
        self.perform_action("_call_dedup")
        logger.debug(f"dedup status --> {self.slots['slot_dedup_status']}")

        slot_dedup_status = self.slots["slot_dedup_status"]
        if slot_dedup_status == "new_user":
            data["otp_error_message"] = ""
            data["resend_visibility"] = False
            self.perform_action_async("_call_otp")
            return {
                "screen": "OTP",
                "data": data
            }
        elif slot_dedup_status == "dedup_customer":
            return self.end_form_response({"dedup_customer":True}, request)

        elif slot_dedup_status == "service_failed":
            return self.end_form_response({"service_failed":True}, request)

        return self.end_form_response({"service_failed":True}, request)

    def otp_handler(self, request, *args, **kwargs):
        logger.debug("within otp handler...")
        data = request.decrypted_body.get("data")
        logger.debug(f"Data : {data}")
        logger.debug(f"otp generation slot ---> {self.slots['slot_otp_is_generated']}")
        if self.slots["slot_otp_is_generated"] != "yes":
            return self.end_form_response({"otp_generation_failed":True}, request)

        if data.get("resend"):
            logger.debug("re-send otp triggered... ")
            self.perform_action("_call_otp")
            logger.debug(f"slot_otp_is_generated --> {self.slots['slot_otp_is_generated']}")

            if self.slots["slot_otp_is_generated"] == "yes":
                return {
                    "screen": self.OTP,
                    "data": {
                        "mobileNumber": data["mobileNumber"],
                        "email": data["email"],
                        "otp_error_message": "",
                        "resend_visibility": True,
                    },
                }
            else:
                logger.warning("otp generation failed.. ")
                return self.end_form_response({"service_failed":True}, request)

        elif data.get("otp"):
            slot_is_otp_validated = self.slots["slot_is_otp_validated"]
            self.slots["slot_user_entered_otp"] = data["otp"]
            self.slots["slot_forms_result"] = None
            
            if slot_is_otp_validated in ["no", "invalid"] :
                self.perform_action("_verify_otp")
                slot_is_otp_validated = self.slots["slot_is_otp_validated"]
                logger.debug(f"slot_is_otp_validated ---> {slot_is_otp_validated}")
                if slot_is_otp_validated == "failed":
                    logger.debug("otp validation service failed.. ")
                    return self.end_form_response({"service_failed":True}, request)
                
                elif slot_is_otp_validated == "invalid":
                    return {
                        "screen": self.OTP,
                        "data": {
                            "mobileNumber": self.slots["slot_ntb_mobile"],
                            "email": self.slots['slot_email'],
                            "otp": data["otp"],
                            "otp_error_message": "Invalid OTP",
                            "resend_visibility": False,
                        },
                    }

                elif slot_is_otp_validated == "inactive":
                    return {
                        "screen": self.OTP,
                        "data": {
                            "mobileNumber": self.slots["slot_ntb_mobile"],
                            "email": self.slots['slot_email'],
                            "otp": data["otp"],
                            "otp_error_message": "Your OTP is Expired. Please click the  *Resend OTP* link below.",
                            "resend_visibility": True
                        },
                    }
                    
                elif slot_is_otp_validated == "yes":
                    _, b = get_current_uae_date()

                    return {
                        "screen": "KFS",
                        "data": {
                            "mobileNumber": self.slots['slot_email'],
                            "otp_error_message": "",
                            "resend_visibility": False,
                            "dojmindate": "1980-01-01",
                            "dojmaxdate": str(b)[:10]
                        },
                    }
                    
                elif slot_is_otp_validated == "blocked":
                    logger.warning("user blocked due to max retries of otp")
                    return self.end_form_response({"user_blocked":True}, request)
            
                elif slot_is_otp_validated == "failed":
                    logger.warning("otp validation service failed.. ")
                    return self.end_form_response({"service_failed":True}, request)
                
            else:
                return {
                    "screen": self.OTP,
                    "data": {
                        "mobileNumber": data["mobileNumber"],
                        "email": data["email"],
                        "otp": data["otp"],
                        "otp_error_message": "Invalid OTP",
                        "resend_visibility": False,
                    },
                }

    def emirates_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        if emirates := data.get("emirates"):
            response_body = {
                "screen": self.KFS,
                "data": {
                    "email": data["email"],
                    "otp": data["otp"],
                    "mobileNumber": data["mobileNumber"],
                    "kfsstatement": False,
                    "aecb_consent": False,
                    "tnc": False,
                    "emirates_error_message": ""
                },
            }
            if len(str(emirates)) != 15:
                response_body
                response_body["data"]["emirates_error_message"] = "Invalid emirates ID"
                response_body["screen"] = "EMIRATES"

            return response_body
        
    def kfs_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        doj = datetime.strptime(data.get("date"), "%Y-%m-%d").strftime('%Y%m%d') # YYYYMMDD
        self.slots["slot_doj"] = doj
        return self.end_form_response(data, request)
        

    def init_handler(self, request, *args, **kwargs):
        # self.perform_action_async("_call_otp")
        cust_type = self.slots["slot_customer_type_core"]
        logger.debug(f"slot_customer_type_core ===> {cust_type}")
        self.slots["slot_otp_is_generated"] = "no"
        self.slots["slot_is_otp_validated"] = "no"

        if cust_type != "etb":
            return {
                "screen": "CONTACT_INFO",
                "data": {
                    "mobileNumber": self.channel_id,
                    "email": self.slots.get("slot_email", ""),
                    "emirates_error_message": "",
                },
            }
        else:
            return {"screen": "KFS_ETB", "data": {}}


# from ..utils.forms import encryption_wrapper
# import json
# @encryption_wrapper
# def callback(request, **kwar):
#     # time.sleep(15)
#     try:
#         decrypted_body = request.decrypted_body
#         screen = decrypted_body["screen"]
#         data = decrypted_body["data"]
#         print("----------- ", data, " --------------- ")
#         version = decrypted_body["version"]
#         response_body = {}
#         if screen == "CONTACT_INFO":
#             mobileNumber = data["mobileNumber"]
#             email = data["email"]
#             print("mobile number --- ", data["mobileNumber"])
#             response_body = {
#                 "version": decrypted_body["version"],
#                 "screen": "OTP",
#                 "data": {
#                     "mobileNumber": mobileNumber,
#                     "email": email,
#                     "otp_error_message": "",
#                     "resend_visibility": False,
#                 },
#             }

#         if screen == "OTP":
#             if data.get("resend"):

#                 response_body = {
#                         "version": decrypted_body["version"],
#                         "screen": "OTP",
#                         "data": {
#                             "mobileNumber": data["mobileNumber"],
#                             "email": data["email"],
#                             "otp_error_message": "",
#                             "resend_visibility": True,
#                         },
#                     }

#             elif data.get("otp"):
#                 print("otp ---------  ", data["otp"])
#                 if data["otp"] == "123456":
#                     response_body = {
#                             "version": decrypted_body["version"],
#                             "screen": "EMIRATES",
#                             "data": {
#                                 "mobileNumber": data["mobileNumber"],
#                                 "email": data["email"],
#                                 "otp": data["otp"],
#                                 "otp_error_message": "",
#                                 "resend_visibility": False,
#                             },
#                         }
#                 else:
#                     response_body = {
#                             "version": decrypted_body["version"],
#                             "screen": "OTP",
#                             "data": {
#                                 "mobileNumber": data["mobileNumber"],
#                                 "email": data["email"],
#                                 "otp": data["otp"],
#                                 "otp_error_message": "Invalid OTP",
#                                 "resend_visibility": False,
#                             },
#                         }

#         if screen == "EMIRATES":
#             if emirates := data.get("emirates"):
#                 response_body = {
#                         "version": decrypted_body["version"],
#                         "screen": "KFS",
#                         "data": {
#                             "email": data["email"],
#                             "otp": data["otp"],
#                             "mobileNumber": data["mobileNumber"],
#                             "kfsstatement": False,
#                             "aecb_consent": False,
#                             "tnc": False,
#                         },
#                     }
#                 if len(str(emirates)) != 15:
#                     response_body["data"][
#                             "emirates_error_message"
#                         ] = "Invalid emirates ID"
#                     response_body["screen"] = "EMIRATES"

#         return response_body

#     except Exception as e:
#         print("Exception e ", e)
#         raise e
