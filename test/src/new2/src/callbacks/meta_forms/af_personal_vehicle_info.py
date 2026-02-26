from .router import BaseScreenRouter
from . import Router
from datetime import datetime
from ...utils.bb_utility_methods import ( get_form_dropdown_value,
                                         set_3x1_vehicles_in_slots,
                                         is_int,
                                         validate_alphabets_space,
                                         validate_form_address_field,
                                         countires_dict, 
                                         get_3x1_scheme_type)
from .data_configs import occupations_dict, THIRD_PARTY_RELATIONSHIPS, EMIRATES, VEHICLE_REGISTRATION_EMIRATES

import logging

logger = logging.getLogger(__name__)


def iban_validations(iban_number):
    if len(iban_number) != 23 or iban_number[:2] != "AE" or (not iban_number[2:].isnumeric()):
        iban_number_error_message = "Please input a valid IBAN number starting with AE followed by 21 digits"
        return False, iban_number_error_message
    else:
        return True, ""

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

@Router.add_route("FORMS_ID_3x1_VEHICLE_INFO")
class PersonalVehcileRouter(BaseScreenRouter):
    SELECTION = "SELECTION"
    PERSONAL_DETAILS = "PERSONAL_DETAILS"
    UAE_ADDRESS = "UAE_ADDRESS"
    OTHER_INFO_SELECT = "OTHER_INFO_SELECT"
    INIT = "INIT"
    VEHICLE_INFO = "VEHICLE_INFO"
    
    def selection_handler(self, request, *args, **kwargs):
        cust_type = self.slots["slot_customer_type_core"]
        data = request.decrypted_body.get("data")
        logger.debug(f"In selection handler... ")
        if data.get("setdata"):
            cob = get_countries_lovs()
            
            i = 1
            occupation = []
            for job in occupations_dict:
                occupation.append({
                    "id": str(i),
                    "title": job
                })
                i += 1

            data["cob"] = cob
            self.slots["slot_cob_list"] = cob
            self.slots["slot_occupation_list"] = occupation
            data["occupation"] = occupation
            data["pep_details_required"] = False
            data["tp_relationship_visible"] = False
            data["is_country_name_required"] = False
            iban_visible = True

            if self.slots["slot_customer_type_core"] == "etb" and self.slots.get("slot_customer_etb_type") == "stl":
                iban_visible = False

            data["iban_visible"] = iban_visible
            return {
                "screen": "PERSONAL_DETAILS",
                "data": data
            }
            # else:
            #     if self.slots["slot_customer_etb_type"] == "nstl":
            #         return {
            #             "screen": "PERSONAL_DETAILS_ETB_NSTL",
            #             "data": {}
            #         }
            #     else:
            #         vehicle_make, VEHICLES_MASTER = set_3x1_vehicles_in_slots()
            #         data["vehicle_make"] = vehicle_make
            #         self.slots["slot_vehicle_make_master"] = vehicle_make
            #         self.slots["slot_VEHICLES_MASTER"] = VEHICLES_MASTER
            #         data["vehicle_model_visible"] = False
            #         data["vehicle_type_visible"] = False
            #         data["vehicle_year_visible"] = False
            #         return {
            #             "data": data,
            #             "screen": "VEHICLE_INFO"
            #         }
                    
        response_body = {
            "screen": "SELECTION",
            "data": data
        }
        
        return response_body

    def personal_details_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        to_validate = data.get("to_validate", "")

        if to_validate == "politically_exposed":
            pep_status = data.get("pep_status")
            logger.debug(f"pep_status --> {pep_status}")
            pep_details_required = False

            if pep_status == "2":
                pep_details_required = True

            data["pep_details_required"] = pep_details_required
            return {
                "screen": "PERSONAL_DETAILS",
                "data": data
            }

        elif to_validate == "selected_country":
            selected_country = data.get("selected_country")
            logger.debug(f"selected_country --> {selected_country}")
            if selected_country == "194":
                logger.debug("user selected other country... enabling input field")
                data["is_country_name_required"] = True
            else:
                data["is_country_name_required"] = False
                
            return {
                "screen": "PERSONAL_DETAILS",
                "data": data
            }

        elif to_validate == "tp_registration":
            tp_registration = data.get("tp_registration")
            tp_relationship_visible = False

            if tp_registration == "2":
                tp_relationship_visible = True
                tp_relationship = []
                i = 1
                for relation in THIRD_PARTY_RELATIONSHIPS:
                    tp_relationship.append({
                        "id": str(i),
                        "title": relation
                    })
                    i += 1
                data["tp_relationship_master"] = tp_relationship
                self.slots["slots_tp_relationship_master"] = tp_relationship
            data["tp_relationship_visible"] = tp_relationship_visible

            return {
                "screen": "PERSONAL_DETAILS",
                "data": data
            }
            
        elif to_validate == "final_submission":
            data["politically_exposed_error_message"] = ""
            data["birth_country_error_message"] = ""
            data["occupation_error_message"] = ""
            data["date_error_message"] = ""
            data["traffice_file_number_error_message"] = ""
            data["registration_name_error_message"] = ""
            data["iban_number_error_message"] = ""
            data["pep_details_error_message"] = ""

            registration_name = ""
            tp_relationship = ""
            iban_number = self.slots["slot_iban"]

            if "iban_number" in data:
                iban_number = data["iban_number"].strip().upper()

            traffice_file_number = data["traffice_file_number"].strip()
            tp_registration = data.get("tp_registration")
            if tp_registration == "2":
                registration_name = data.get("registration_name").strip()
                tp_relationship = data.get("tp_relationship")

            logger.debug(f"iban_number - {iban_number}, \ntraffice_file_number - {traffice_file_number}, \ntp_relationship - {tp_relationship}, \nregistration_name - {registration_name}")
            if len(iban_number) != 23 or iban_number[:2] != "AE" or (not iban_number[2:].isnumeric()):
                data["iban_number_error_message"] = "Please input a valid IBAN number starting with AE followed by 21 digits"
                response_body = {
                    "screen": "PERSONAL_DETAILS",
                    "data": data
                }
                return response_body
            
            if len(traffice_file_number) != 8 or not is_int(traffice_file_number):
                data["traffice_file_number_error_message"] = "Please input a 8 digit traffic file number"
                response_body = {
                    "screen": "PERSONAL_DETAILS",
                    "data": data
                }
                return response_body
            
            if registration_name:
                if len(registration_name) < 5 or len(registration_name) > 50 or not validate_alphabets_space(registration_name):
                    data["registration_name_error_message"] = "Please input a valid registration name without any special characters. Minimum of 5 characters and Maximum of 50 characters only."
                    response_body = {
                        "screen": "PERSONAL_DETAILS",
                        "data": data
                    }
                    
                    return response_body
                
            
            pep_status = data.get("pep_status")
            pep_details = ""
            if pep_status == "2":
                pep_details = data.get("pep_details")
                data["pep_details_error_message"] = ""
                
            if pep_details:
                if len(pep_details) < 5 or len(pep_details) > 50 or not validate_alphabets_space(pep_details):
                    data["pep_details_error_message"] = "Please input a valid details without any special characters. Minimum of 3 characters and Maximum of 50 characters only."
                    response_body = {
                        "screen": "PERSONAL_DETAILS",
                        "data": data
                    }
                    
                    return response_body

            selected_country = data.get("selected_country")
            user_country_input = ""
            if selected_country == "194":
                user_country_input = data.get("user_country_input")
            user_occupation = data.get("user_occupation")
            cob = self.slots["slot_cob_list"]

            slot_pep_flag = 'N' if pep_status == "1" else 'Y'
            temp_selected_country_title = get_form_dropdown_value(cob, selected_country)["title"]
            final_country_code = countires_dict[temp_selected_country_title]["country_id"]
            
            slot_occupation_list = self.slots["slot_occupation_list"]
            slot_user_occupation = occupations_dict[get_form_dropdown_value(slot_occupation_list, user_occupation)['title']]
            slot_tp_registration = "S" if tp_registration == "1" else "TP"
            slot_tp_registration_name = self.slots["slot_review_fullName"] if tp_registration == "1" else registration_name

            self_tp_relationship = ""
            if tp_registration == "2":
                self_tp_relationship = THIRD_PARTY_RELATIONSHIPS[get_form_dropdown_value(self.slots['slots_tp_relationship_master'], data.get("tp_relationship"))['title']]

            logger.debug(f"slot_pep_flag -> {slot_pep_flag}\nslot_pep_details -> {pep_details}\nslot_place_of_birth -> {final_country_code}")
            logger.debug(f"slot_place_of_birth_desc -> {user_country_input}\nslot_user_occupation -> {slot_user_occupation}\nslot_iban -> {iban_number}")
            logger.debug(f"slot_tp_registration -> {slot_tp_registration}\nslot_tp_registration_name -> {slot_tp_registration_name}\nslot_traffice_file_number -> {traffice_file_number}")
            logger.debug(f"self_tp_relationship --> {self_tp_relationship}")

            self.slots["slot_tp_registration_name"] = slot_tp_registration_name
            self.slots["slot_tp_registration"] = slot_tp_registration
            self.slots["slot_user_occupation"] = slot_user_occupation
            self.slots["slot_iban"] = iban_number
            self.slots["slot_place_of_birth"] = final_country_code
            self.slots["slot_place_of_birth_desc"] = user_country_input
            self.slots["slot_pep_flag"] = slot_pep_flag
            self.slots["slot_pep_details"] = pep_details
            self.slots['self_tp_relationship'] = self_tp_relationship
            self.slots['slot_traffice_file_number'] = traffice_file_number

            data["countries_list"] = get_countries_lovs()[1:]
            self.slots["slot_address_countries_list"] = get_countries_lovs()[1:]
            data["is_country_name_required"] = False

            if self.slots["slot_customer_type_core"] == "etb":
                return {
                    "screen": "OTHER_INFO_SELECT",
                    "data": data
                }

            if self.slots["slot_user_nationality"] == "AE":
                return {
                    "screen": "LOCALITES_ADDRESS",
                    "data": data
                }

            return {
                "screen": "UAE_ADDRESS",
                "data": data
            }

        else:
            cob = []
            i = 1
            for country in countires_dict:
                cob.append({
                    "id": str(i),
                    "title": country
                })
                i += 1
            
            i = 1
            occupation = []
            for job in occupations_dict:
                occupation.append({
                    "id": str(i),
                    "title": job
                })
                i += 1

            data["cob"] = cob
            data["occupation"] = occupation
            self.slots["slot_cob_list"] = cob
            self.slots["slot_occupation_list"] = occupation
            data["pep_details_required"] = False
            data["tp_relationship_visible"] = False
            data["is_country_name_required"] = False
            return {
                "screen": "PERSONAL_DETAILS",
                "data": data
            }


    def localites_address_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        to_validate = data.get("to_validate")

        form_processed = True

        if to_validate == "final_submission":
            logger.debug("in final submission...")
            uae_building_name = data.get("uae_building_name")
            uae_street = data.get("uae_street")
            uae_city = EMIRATES[data.get("uae_city")]["id"]
            address_error_message = ""
           
            logger.debug(f"uae_building_name -> {uae_building_name}\nuae_street - {uae_street}\nuae_city - {uae_city}")
            
            # fields_to_validate = [uae_building_name, uae_street]
            
            # results = all(list(map(validate_form_address_field, fields_to_validate)))

            if not validate_form_address_field(uae_building_name):
                address_error_message = "Please enter a valid input without any special characters excep , . - / : Min of 3 and Max of 50 characters"
                form_processed = False
            
            if not validate_form_address_field(uae_street):
                address_error_message = "Please enter a valid input without any special characters excep , . - / : Min of 3 and Max of 50 characters"
                form_processed = False
            

            if not form_processed:
                data["address_error_message"] = address_error_message
                return {
                    "data": data,
                    "screen": "LOCALITES_ADDRESS"
                }

            logger.debug("details collected successfully.. ")
            self.slots["slot_uae_building_name"] = uae_building_name
            self.slots["slot_uae_street"] = uae_street
            self.slots["slot_uae_city"] = uae_city
            self.slots["slot_uae_country"] = "1"
            data["address_error_message"] = address_error_message
            return {
                "data": data,
                "screen": "OTHER_INFO_SELECT"
            }

        return {
            "screen": "LOCALITES_ADDRESS",
            "data": data
        }


    def personal_details_etb_nstl_handler(self, request, *args, **kwargs):
        logger.debug("within personal_details_etb_nstl_handler handler...")
        data = request.decrypted_body.get("data")
                
        iban_number = data["iban_number"].strip().upper()
        logger.debug(f"iban_number --> {iban_number}")
        success, error_message = iban_validations(iban_number)
        if success:
            response_body = {
                "screen": "OTHER_INFO_SELECT",
                "data": data
            }
            return response_body
        else:
            data["iban_number_error_message"] = error_message
            response_body = {
                "screen": "PERSONAL_DETAILS_ETB_NSTL",
                "data": data
            }
            return response_body
   
    def other_info_select_handler(self, request, *args, **kwargs):
        logger.debug("within other info select handler..")
        data = request.decrypted_body.get("data")
        logger.debug(f"to_validate --> {data.get('to_validate')}")
        vehicle_make, VEHICLES_MASTER = set_3x1_vehicles_in_slots()
        data["vehicle_make"] = vehicle_make
        self.slots["slot_vehicle_make_master"] = vehicle_make
        self.slots["slot_VEHICLES_MASTER"] = VEHICLES_MASTER

        # setting year ( current year + 1 , current year - 10)
        current_year = datetime.now().year
        start_year, end_year = current_year - 10, current_year + 1
        vehicle_year = []
        i = 0
        for year in range(start_year, end_year + 1):
            i += 1
            vehicle_year.append({
                "id": str(i),
                "title": str(year)
            })
        data["vehicle_year"] = vehicle_year
        self.slots["slot_vehicle_year_master"] = vehicle_year

        if data.get("to_validate") == "set_vehicle_type":
            data["vehicle_model_visible"] = False
            return {
                "data": data,
                "screen": "VEHICLE_INFO"
            }

        return {
            "data": data,
            "screen": "OTHER_INFO_SELECT"
        }

    def vehicle_info_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        logger.debug(f"data in vehcile handler ===> {data}")

        if data.get("to_validate") == "vehicle_make":
            if data.get("vehicle_make"):
                logger.debug("validatin --> vehicle_make")
                selected_make = data.get("vehicle_make")
                original_dropdown = self.slots["slot_vehicle_make_master"]
                logger.debug(f"user chosen vehicle_make --> {selected_make}")
                logger.debug(f"Actual Dropdown values --> {original_dropdown}")
                selected_vehicle_make = get_form_dropdown_value(original_dropdown, selected_make)["title"]
                logger.debug(f"selected_vehicle_make ---> {selected_vehicle_make}")
                logger.debug(f"slot_VEHICLES_MASTER --> {self.slots['slot_VEHICLES_MASTER']}")
                self.slots["slot_selected_vehicle_make"] = selected_vehicle_make
                filtered_list = self.slots["slot_VEHICLES_MASTER"][selected_vehicle_make]
                logger.debug(f"filtered_list ===> {filtered_list}")
                i = 0
                vehicle_model = []
                for model in filtered_list:
                    i += 1
                    vehicle_model.append({
                        "id": str(i),
                        "title": model
                    })

                data["vehicle_model"] = vehicle_model
                self.slots["slot_vehicle_model_master"] = vehicle_model
                data["vehicle_model_visible"] = True
                data["vehicle_make"] = original_dropdown
                logger.debug("after setting vechicle type in data...")
                return {
                    "data": data,
                    "screen": "VEHICLE_INFO"
                }
                
            else:
                logger.debug("vehicle_make is empty... ")
                logger.debug("setting vehicle makes from slots...")
                data["vehicle_make"] = self.slots["slot_vehicle_make_master"]
                data["vehicle_model_visible"] = False
                logger.debug(f"Data setting --> {data}")
                return {
                    "data": data,
                    "screen": "VEHICLE_INFO"
                }

        elif data.get("to_validate") == "final_submission":
            try:
                vehicle_value_error_message = ""
                finance_value_error_message = ""
                form_processed = True
                
                vehicle_model = data.get("vehicle_model")
                type_of_vehicle = data.get("type_of_vehicle")
                slot_type_of_vehicle = ""
                if type_of_vehicle == "1":
                    slot_type_of_vehicle = "NEW"
                else:
                    slot_type_of_vehicle = "USED"
                    
                slot_customer_scheme = get_3x1_scheme_type(self.slots["slot_customer_type_core"], type_of_vehicle, self.slots["slot_ll_customer_type"], self.slots["slot_CustomerSegment"])

                selected_vehicle_model = get_form_dropdown_value(self.slots["slot_vehicle_model_master"], vehicle_model)["title"]
                vehicle_year = data.get("vehicle_year")
                selected_vehicle_year = get_form_dropdown_value(self.slots["slot_vehicle_year_master"], vehicle_year)["title"]
                reg_emirate = VEHICLE_REGISTRATION_EMIRATES[data.get("reg_emirate")]["id"]
                entered_vehicle_value = data.get("vehicle_value")
                entered_finance_value = data.get("finance_value")

                logger.debug(f"slot_type_of_vehicle - {slot_type_of_vehicle}")
                logger.debug(f"selected_vehicle_model - {selected_vehicle_model}\nselected_vehicle_year - {selected_vehicle_year}\nentered_vehicle_value - {entered_vehicle_value}\nentered_finance_value - {entered_finance_value}")
                logger.debug(f"reg_emirate - {reg_emirate}, selected_vehicle_make - {self.slots['slot_selected_vehicle_make']}")

                data["vehicle_make"] = self.slots["slot_vehicle_make_master"]
                data["vehicle_model"] = self.slots["slot_vehicle_model_master"]
                data["vehicle_year"] = self.slots["slot_vehicle_year_master"]

                if is_int(entered_vehicle_value):
                    data["vehicle_value"] = int(entered_vehicle_value)
                else:
                    data["vehicle_value"] = float(entered_vehicle_value)

                if is_int(entered_finance_value):
                    data["finance_value"] = int(entered_finance_value)
                else:
                    data["finance_value"] = float(entered_finance_value)

                # data["vehicle_value"] = float(entered_vehicle_value)
                # data["finance_value"] = float(entered_finance_value)

                if not is_int(entered_vehicle_value) or int(entered_vehicle_value) < 10000 or int(entered_vehicle_value) > 2000000:
                    vehicle_value_error_message = "Non decimal, minimum 10000 and maximum of 2000000"
                    form_processed = False

                if not is_int(entered_finance_value) or int(entered_finance_value) < 10000 or ( int(entered_finance_value) > int(entered_vehicle_value) ) or int(entered_finance_value) <= 0 or int(entered_finance_value) > float(self.slots["slot_af_offer_amount"].replace(",","")):
                    finance_value_error_message = "Non-decimal, minimum 10000 and maximum of approved offer"
                    form_processed = False

                data["finance_value_error_message"] = finance_value_error_message
                data["vehicle_value_error_message"] = vehicle_value_error_message

                if form_processed == False:
                    return {
                        "data": data,
                        "screen": "VEHICLE_INFO"
                    }

                logger.debug(f"selected_vehicle_make --> {self.slots['slot_selected_vehicle_make']}")
                logger.debug(f"selected_vehicle_model --> {selected_vehicle_model}")
                logger.debug(f"selected_vehicle_year --> {selected_vehicle_year}")
                self.slots["slot_selected_vehicle_model"] = selected_vehicle_model
                self.slots["slot_selected_vehicle_year"] = selected_vehicle_year
                self.slots["slot_entered_vehicle_value"] = entered_vehicle_value
                self.slots["slot_entered_finance_value"] = entered_finance_value
                self.slots["slot_reg_emirate"] = reg_emirate
                self.slots["slot_type_of_vehicle"] = slot_type_of_vehicle
                self.slots["slot_customer_scheme"] = slot_customer_scheme
                logger.debug("form end log...")
                data["finance_value_error_message"] = ""
                data["vehicle_value_error_message"] = ""
                return {
                    "data": data,
                    "screen": "DOC_UPLOAD_IMG"
                }

            except Exception as e:
                logger.warning(f"Exception ... {e}")
                vehicle_make, VEHICLES_MASTER = set_3x1_vehicles_in_slots()
                data["vehicle_make"] = vehicle_make
                self.slots["slot_vehicle_make_master"] = vehicle_make
                self.slots["slot_VEHICLES_MASTER"] = VEHICLES_MASTER
                return {
                    "data": data,
                    "screen": "OTHER_INFO_SELECT"
                }

    def uae_address_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        to_validate = data.get("to_validate")

        if to_validate == "selected_country":
            selected_country = data.get("selected_country")
            logger.debug(f"selected_country --> {selected_country}")
            if selected_country == "194":
                logger.debug("user selected other country... enabling input field")
                data["is_country_name_required"] = True
            else:
                data["is_country_name_required"] = False
                
            return {
                "screen": "UAE_ADDRESS",
                "data": data
            }
        
        elif to_validate == "final_submission":
            logger.debug("in final submission...")
            uae_building_name = data.get("uae_building_name")
            uae_street = data.get("uae_street")
            uae_city = EMIRATES[data.get("uae_city")]["id"]

            home_building_name = data.get("home_building_name")
            home_street = data.get("home_street")
            home_city = data.get("home_city")
            home_state_province = data.get("home_state_province")
            home_country = data.get("home_country")
            slot_address_countries_list = self.slots["slot_address_countries_list"]
            temp_selected_country_title = get_form_dropdown_value(slot_address_countries_list, home_country)["title"]
            final_country_id = countires_dict[temp_selected_country_title]["country_id"]
            final_emirate_id = countires_dict[temp_selected_country_title]["emirate_id"]
            final_area_id = countires_dict[temp_selected_country_title]["area_id"]
            user_country = ""

            form_processed = True
            logger.debug(f"\n\n\n\nData before error -- {data}")
            for k, v in data.items():
                if "_error_" in k:
                    data["k"] = ""

            logger.debug(f"\n\n\n\nData after error -- {data}")

            uae_building_name_error_message = ""
            uae_street_error_message = ""
            uae_city_error_message = ""
            home_building_name_error_message = ""
            home_street_error_message = ""
            home_state_province_error_message = ""
            home_city_error_message = ""
            user_country_error_message = ""

            logger.debug(f"uae_building_name -> {uae_building_name}\nuae_street - {uae_street}\nuae_city - {uae_city}")
            logger.debug(f"home_building_name - {home_building_name}\nhome_area - {final_area_id}\nhome_emirate_id - {final_emirate_id}\nhome_country - {final_country_id}")
            if home_country == "194":
                user_country = data.get("user_country")

            if not validate_form_address_field(uae_building_name):
                uae_building_name_error_message = "Please enter a valid input without any special characters excep , . - / : Min of 3 and Max of 50 characters"
                form_processed = False
               
            if not validate_form_address_field(uae_street):
                uae_street_error_message = "Please enter a valid input without any special characters excep , . - / : Min of 3 and Max of 50 characters"
                form_processed = False
                
            if not validate_form_address_field(home_building_name):
                home_building_name_error_message = "Please enter a valid input without any special characters excep , . - / : Min of 3 and Max of 50 characters"
                form_processed = False
                
            if not validate_form_address_field(home_street):
                home_street_error_message = "Please enter a valid input without any special characters excep , . - / : Min of 3 and Max of 50 characters"
                form_processed = False
                
            if not validate_form_address_field(home_state_province):
                home_state_province_error_message = "Please enter a valid input without any special characters excep , . - / : Min of 3 and Max of 50 characters"
                form_processed = False
            
            if not validate_form_address_field(home_city):
                home_city_error_message = "Please enter a valid input without any special characters excep , . - / : Min of 3 and Max of 50 characters"
                form_processed = False

            if user_country:
                if not validate_alphabets_space(user_country) or len(user_country) > 50:
                    user_country_error_message = "Please enter a valid input without any special characters. Min of 3 and Max of 50 characters"
                    form_processed = False

            data["uae_building_name_error_message"] = uae_building_name_error_message
            data["uae_street_error_message"] = uae_street_error_message
            data["uae_city_error_message"] = uae_city_error_message
            data["home_building_name_error_message"] = home_building_name_error_message
            data["home_street_error_message"] = home_street_error_message
            data["home_city_error_message"] = home_city_error_message
            data["home_state_province_error_message"] = home_state_province_error_message
            data["user_country_error_message"] = user_country_error_message

            self.slots["slot_uae_building_name"] = uae_building_name
            self.slots["slot_uae_street"] = uae_street
            self.slots["slot_uae_city"] = uae_city
            self.slots["slot_uae_country"] = "1"

            self.slots["slot_home_building_name"] = home_building_name
            self.slots["slot_home_street"] = home_street
            self.slots["slot_home_city"] = home_city
            self.slots["slot_home_address_emirate"] = final_emirate_id
            self.slots["slot_home_country"] = final_country_id

            if form_processed == False:
                    return {
                        "data": data,
                        "screen": "UAE_ADDRESS"
                    }

            logger.debug("details collected successfully.. ")
            return {
                "data": data,
                "screen": "OTHER_INFO_SELECT"
            }

        return {
            "screen": "UAE_ADDRESS",
            "data": data
        }
    
    def before_you_go_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        return self.end_form_response(data, request)

    def init_handler(self, request, *args, **kwargs):
        return {
            "screen": "SELECTION",
            "data": {
            }
        }