from .router import BaseScreenRouter
from . import Router
from ...utils.bb_utility_methods import is_int
import logging

logger = logging.getLogger(__name__)

@Router.add_route("FORMS_ID_3X1_AFFORDABILITY")
class AffordabilityRouter(BaseScreenRouter):
    CRITERIA = "CRITERIA"
    EXPENSES = "EXPENSES"
    TENURE = "TENURE"
    CONGRATULATION = "CONGRATULATION"
    INIT = "INIT"
    CONGRATULATION_TWO = "CONGRATULATION_TWO"
    BEFORE_YOU_GO = "BEFORE_YOU_GO"

    def criteria_handler(self, request, *args, **kwargs):
        logger.debug("within criteria handler...")
        data = request.decrypted_body.get("data")
        logger.debug(f"data ---> {data}")
        accommodation = data["accommodation"]
        children = data["children"]

        employees = 0
        if "employees" in data:
            employees = data["employees"]

        response_body = {
            "screen": "AVG_EXPENSES",
            "data": {
                "accommodation": accommodation,
                "children": children,
                "employees": employees,
            },
        }

        response_body["data"]["children_error"] = ""
        response_body["data"]["employees_error"] = ""

        if not is_int(children):
            response_body["data"]["children_error"] = "Please enter a valid integer value"
            
        if  not is_int(employees):
            response_body["data"]["employees_error"] = "Please enter a valid integer value"
        
        if int(children)>20 or int(employees)>4:
            if int(children)>20:
                response_body["data"]["children_error"] = "Number of school going children should be less than 20"

            if int(employees) > 4:
                response_body["data"]["employees_error"] = "Number of domestic workers employed should be less than 4"

            response_body["screen"] = "CRITERIA"
            
            return response_body
        else:
            slot_accommodation = ""
            if accommodation.lower() == "owned":
                slot_accommodation = "OWN"
            elif accommodation.lower() == "rented":
                slot_accommodation = "RENT"
            else:
                slot_accommodation = "COMP"

            self.slots["slot_accommodation"] = slot_accommodation
            self.slots["slot_no_child"] = children
            self.slots["slot_NoOfDependents"] = int(children) + 1
            self.slots["slot_NoDomesticWorkerEmployed"] = employees
            logger.debug("calling _affpicsum_avg_values")
            self.perform_action("_affpicsum_avg_values")
            logger.debug("after _affpicsum_avg_values -- ")
            slot_proceed_form_status = self.slots["slot_proceed_form_status"]
            if slot_proceed_form_status == "proceed":
                response_body["data"]["aff_image"] = self.slots["slot_affimage_avg_base64"]
                return response_body            
            else:
                return self.end_form_response({"service_failed":True}, request)

    def avg_expenses_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        response_body = {
            "screen": "AVG_EXPENSES"
        }
        logger.debug("calling affordability api with avg expenses..")
        self.perform_action("_affordability_avg_values")
        slot_proceed_form_status = self.slots["slot_proceed_form_status"]
        logger.debug(f"slot_proceed_form_status --> {slot_proceed_form_status}")
        
        slot_af_review_status = self.slots["slot_af_review_status"]
        
        if slot_proceed_form_status == "affordable":
            
            if slot_af_review_status == "autopass":
                response_body = {
                    "screen": "CONGRATULATION",
                    "data": {
                        "con_image" : self.slots["slot_af_offer_image_base64"]
                    }
                }
                
                return response_body
            else:
                cust_type = self.slots["slot_customer_type_core"]
                if cust_type == "ntb":
                    etb_docs_msg2 = ". Emirates ID\n. Passport\n. Salary Account IBAN Number\n. Dealer quotation for the car"
                else:
                    if self.slots["slot_customer_etb_type"] == "non_stl":
                        etb_docs_msg2 = ". Salary Account IBAN Number\n. Dealer quotation for the car"
                    else:
                        etb_docs_msg2 = ". Dealer quotation for the car"
                data["etb_docs_msg2"] = etb_docs_msg2
                response_body = {
                    "screen": "BEFORE_YOU_GO_CONFIRM",
                    "data": data
                }                
                return response_body
                

        elif slot_proceed_form_status == "non affordable":
            self.perform_action("_affpicsum_min_values")
            response_body = {
                "screen": "REDUCE_EXPENSES",
                "data": {
                    "aff_image": self.slots["slot_affimage_avg_base64"]
                }
            }
            return response_body
            
        elif slot_proceed_form_status == "service_invalid_response":
            return self.end_form_response({"service_invalid_response":True}, request)

        elif slot_proceed_form_status == "service_failed":
            return self.end_form_response({"service_failed":True}, request)

        return response_body


    def reduce_expenses_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        logger.debug("within reduce expenses handler...")
        logger.debug("calling _affpicsum_avg_values")
        self.perform_action("_affpicsum_min_values")
        logger.debug("after _affpicsum_min_values -- ")
        slot_proceed_form_status = self.slots["slot_proceed_form_status"]
        if slot_proceed_form_status == "proceed":
            response_body = {
                 "data": {"aff_image": self.slots["slot_affimage_min_base64"]},
                "screen": "MIN_EXPENSES"
            }
            return response_body            
        else:
            return self.end_form_response({"service_failed":True}, request)

    def min_expenses_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")

        response_body = {
            "screen": "MIN_EXPENSES"
        }

        logger.debug("calling affordability api with min expenses..")
        self.perform_action("_affordability_min_values")
        slot_proceed_form_status = self.slots["slot_proceed_form_status"]
        logger.debug(f"slot_proceed_form_status --> {slot_proceed_form_status}")
        
        slot_af_review_status = self.slots["slot_af_review_status"]
        
        if slot_proceed_form_status == "affordable":
            if slot_af_review_status == "autopass":
                response_body = {
                    "screen": "CONGRATULATION",
                    "data": {
                        "con_image" : self.slots["slot_af_offer_image_base64"]
                    }
                }
                return response_body
            else:
                cust_type = self.slots["slot_customer_type_core"]
                if cust_type == "ntb":
                    etb_docs_msg2 = ". Emirates ID\n. Passport\n. Salary Account IBAN Number\n. Dealer quotation for the car"
                else:
                    if self.slots["slot_customer_etb_type"] == "non_stl":
                        etb_docs_msg2 = ". Salary Account IBAN Number\n. Dealer quotation for the car"
                    else:
                        etb_docs_msg2 = ". Dealer quotation for the car"

                data["etb_docs_msg2"] = etb_docs_msg2
                response_body = {
                    "screen": "BEFORE_YOU_GO_CONFIRM",
                    "data": data
                }
                return response_body

        elif slot_proceed_form_status == "non affordable":
            response_body = {
                "screen": "NON_AFFORDABLE",
                "data": data
            }
            return response_body
            
        elif slot_proceed_form_status == "service_invalid_response":
            return self.end_form_response({"service_invalid_response":True}, request)

        elif slot_proceed_form_status == "service_failed":
            return self.end_form_response({"service_failed":True}, request)

        return response_body

    def congratulation_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")

        response_body = {
            "screen": "CONGRATULATION_TWO"
        }

        return response_body

    def congratulation_two_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")

        appointment_type = data["appointment_type"]

        response_body = {}
        response_body["data"] = {}
        if appointment_type == "1":
            response_body["screen"] = "BEFORE_YOU_GO"
            self.slots["slot_proceed_further"] = "no"
            return response_body
        else:
            etb_docs_msg2 = ""
            response_body["screen"] = "BEFORE_YOU_GO_CONFIRM"
            cust_type = self.slots["slot_customer_type_core"]
            if cust_type == "ntb":
                etb_docs_msg2 = ". Emirates ID\n. Passport\n. Salary Account IBAN Number\n. Dealer quotation for the car"
            else:
                if self.slots["slot_customer_etb_type"] == "non_stl":
                    etb_docs_msg2 = ". Salary Account IBAN Number\n. Dealer quotation for the car"
                else:
                    etb_docs_msg2 = ". Dealer quotation for the car"

            response_body["data"]["etb_docs_msg2"] = etb_docs_msg2

            return response_body
            # return self.end_form_response(data, request)
    
    def before_you_go_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        return self.end_form_response(data, request)

    def before_you_go_confirm_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        appointment_type = data["appointment_type"]
        logger.debug(f"user selection --> {appointment_type}")
        self.slots["slot_proceed_further"] = "yes" if appointment_type == "1" else "no"
        return self.end_form_response(data, request)

    def init_handler(self, request, *args, **kwargs):
        slot_salary = float(self.slots["slot_salary"])
        dom_workers_details_required = True if slot_salary > 10000 else False
        return {
            "screen": "CRITERIA",
            "data": {
                "mobileNumber": self.channel_id,
                "dom_workers_details_required": dom_workers_details_required
            },
        }