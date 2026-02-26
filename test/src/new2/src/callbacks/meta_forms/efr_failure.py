from .router import BaseScreenRouter
from . import Router
from datetime import datetime
from ...utils.bb_utility_methods import ( get_form_dropdown_value,
                                         validate_alphabets_space,
                                         validate_form_address_field, 
                                         get_current_uae_date,
                                         add_years,
                                         countires_dict)
import logging

logger = logging.getLogger(__name__)



def get_countries_lovs():
    cob = []
    i = 1
    for country in countires_dict:
        cob.append({
            "id": str(i),
            "title": country
        })
        i += 1
    return cob

@Router.add_route("FORMS_ID_3X1_EFR_FAILURE")
class EfrFailureRouter(BaseScreenRouter):

    def details_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        to_validate = data.get("to_validate")

        if to_validate == "selected_country":
            nationality = data.get("selected_country")
            logger.debug(f"selected_country --> {nationality}")
            if nationality == "194":
                logger.debug("user selected other country... enabling input field")
                data["is_country_name_required"] = True
            else:
                data["is_country_name_required"] = False

            return {
                "screen": "DETAILS",
                "data": data
            }
            
        elif to_validate == "final_submission":
            passport_number_error_message = ""
            passport_name_error_message = ""
            employer_name_error_message = ""
            user_country_error_message = ""
            form_processed = True
            
            eid_expiry = data.get("eid_expiry")
            nationality = data.get("nationality")
            final_country_code = ""
            user_country = ""
            if nationality == "194":
                user_country = data.get("user_country")

            temp_selected_country_title = get_form_dropdown_value(get_countries_lovs(), nationality)["title"]
            final_country_code = countires_dict[temp_selected_country_title]["country_id"]

            passport_number = data.get("passport_number")
            passport_name = data.get("passport_name")
            passport_expiry = data.get("passport_expiry")
            employer_name = data.get("employer_name")

            # actual_eid_expiry = datetime.fromtimestamp(int(eid_expiry)/1000).strftime('%Y%m%d') # YYYYMMDD
            # actual_passport_expiry = datetime.fromtimestamp(int(passport_expiry)/1000).strftime('%Y%m%d') # YYYYMMDD

            actual_eid_expiry = datetime.strptime(eid_expiry, "%Y-%m-%d").strftime('%Y%m%d') # YYYYMMDD
            actual_passport_expiry = datetime.strptime(passport_expiry, "%Y-%m-%d").strftime('%Y%m%d') # YYYYMMDD

            if user_country:
                if not validate_alphabets_space(user_country) or len(user_country) > 50:
                    user_country_error_message = "Please enter a valid input without any special characters. Min of 3 and Max of 50 characters"
                    form_processed = False

            if len(passport_number) < 5 or len(passport_number) > 10 or not passport_number.isalnum():
                passport_number_error_message = "Please enter a valid passport number. Min of 5 and Max of 10 alpha numeric input."
                form_processed = False

            if not validate_alphabets_space(passport_name) or len(passport_name) > 50:
                passport_name_error_message = "Please enter a valid input without any special characters. Min of 3 and Max of 50 characters"
                form_processed = False

            if not validate_form_address_field(employer_name):
                employer_name_error_message = "Please enter a valid input without any special characters excep , . - / : Min of 3 and Max of 50 alpha numeric input."
                form_processed = False

            data["slot_efr_eid_expiry"] = actual_eid_expiry
            data["slot_efr_nationality"] = final_country_code
            data["slot_efr_country"] = user_country if user_country else temp_selected_country_title
            data["slot_efr_passport_number"] = passport_number.upper()
            data["slot_efr_passport_name"] = passport_name
            data["slot_ntb_fullName"] = passport_name
            data["slot_efr_passport_expiry"] = actual_passport_expiry
            data["slot_efr_employer_name"] = employer_name

            data["passport_number_error_message"] = passport_number_error_message
            data["passport_name_error_message"] = passport_name_error_message
            data["employer_name_error_message"] = employer_name_error_message
            data["user_country_error_message"] = user_country_error_message


            if form_processed:
                self.slots["slot_efr_eid_expiry"] = actual_eid_expiry
                self.slots["slot_efr_nationality"] = final_country_code
                self.slots["slot_efr_country"] = user_country if user_country else temp_selected_country_title
                self.slots["slot_efr_passport_number"] = passport_number.upper()
                self.slots["slot_efr_passport_name"] = passport_name
                self.slots["slot_efr_passport_expiry"] = actual_passport_expiry
                self.slots["slot_efr_employer_name"] = employer_name

            if form_processed == False:
                return {
                    "data": data,
                    "screen": "DETAILS"
                }

            logger.debug("form end log...")
            return self.end_form_response({"close_":True}, request)

    def init_handler(self, request, *args, **kwargs):
        cob = get_countries_lovs()
        _, temp_date = get_current_uae_date()
        eid_maxdate = str(datetime.fromtimestamp(datetime.timestamp(add_years(temp_date, 10))))[:10] # timestamp of current date + 10 years

        return {
            "screen": "DETAILS",
            "data": {
                "cob": cob,
                "is_country_name_required": False,
                "eid_mindate": str(temp_date)[:10],
                "eid_maxdate": eid_maxdate
            }
        }