import copy
import json
from onboarding.helpers.v1.application_utils import get_latest_version_application
from lib.exception_handling import StandardException
from rest_framework import status

import logging

logger = logging.getLogger(__name__)

def get_profile_payload(internal_reference: str, identity: dict) -> dict:
    try:
        tenant = identity['tenant']
        payload = {}
        data = {}
        application_data = get_latest_version_application(internal_reference=internal_reference, tenant=tenant)
        logger.info(f"Application Data: {application_data}")

        if application_data:
            form_data = application_data['data']
            additional_data = application_data['additional_data']
            common_data = application_data['common_data']

            if isinstance(form_data, str):
                form_data = json.loads(form_data)
            if isinstance(additional_data, str):
                additional_data = json.loads(additional_data)

            if form_data:
                # add customer details
                customer_details = {}
                customer_details["Salutation"] = form_data.get("salutation", {}).get("value", {}).get("value", "")
                customer_details["First Name"] = form_data.get("first_name", {}).get("value", "")
                customer_details["Middle Name"] = form_data.get("middle_name", {}).get("value", "")
                customer_details["Last Name"] = form_data.get("last_name", {}).get("value", "")
                customer_details["Date of Birth"] = form_data.get("dob", {}).get("value", "")
                customer_details["Citizenship"] = form_data.get("nationality", {}).get("value", {}).get("value", "")
                customer_details["Place Of Birth"] = form_data.get("place_of_birth", {}).get("value", "")
                customer_details["Residency"] = form_data.get("residential_status", {}).get("value", {}).get("value", "")
                customer_details["Marital Status"] = form_data.get("family_status", {}).get("value", {}).get("value", "")
                customer_details["Gender"] = form_data.get("gender", {}).get("value", {}).get("value", "")
                customer_details["Primary ID Number"] = form_data.get("nid_number", {}).get("value", "") or form_data.get("passport_id_number", {}).get("value", "")
                data["Customer"] = customer_details
                # add risk details
                risk_details={}
                risk_details["Risk Rating"] = form_data.get("risk_score", {}).get("value", "")
                data["Risk Details"] = risk_details
                # Add Branch details
                branch = form_data.get("branch_selection", {}).get("value", {}).get("value", "")
                data["Branch"] = branch
                # Add address details
                address_details = {}
                address_details["Primary Address"] = {
                    "addressLine1": form_data.get("postal_address_line1",{}).get("value", ""),
                    "zip": form_data.get("postal_address_postal_code",{}).get("value", ""),
                    "city": form_data.get("postal_address_town",{}).get("value", ""),
                }
                address_details["Secondary Address"] = {
                    "addressLine1": form_data.get("physical_address_line1",{}).get("value", ""),
                    "zip": form_data.get("physical_address_postal_code",{}).get("value", ""),
                    "city": form_data.get("physical_address_town",{}).get("value", ""),
                }
                address_details["NRE Address"] = {
                    "addressLine1": form_data.get("nre_address_line_1",{}).get("value", ""),
                    "zip": form_data.get("nre_address_line_2",{}).get("value", ""),
                    "city": form_data.get("nre_address_line_3",{}).get("value", ""),
                }
                data["Address Details"] = address_details
                # Add contact details
                contact_details = {}
                contact_details["Primary Contact"] = {
                    "email": form_data.get("email_id",{}).get("value", ""),
                    "phoneNum": form_data.get("phone_number",{}).get("value", ""),
                }
                contact_details["Marketing Message Opt-In/Out"] = form_data.get("sms_promotional_update", {}).get("value", {}).get("value", "")
                contact_details["Service Message Opt-In/Out"] = form_data.get("sms_alerts", {}).get("value", {}).get("value", "")
                data["Contact Details"] = contact_details
                # Add employment details
                employment_details = {}
                employment_details["Employment Status"] = form_data.get("occupation", {}).get("value", {}).get("value", "")
                employment_details["Employer Company Name"] = form_data.get("employer_name", {}).get("value", "")
                employment_details["Employer Address"] = form_data.get("employer_address", {}).get("value", "")
                employment_details["Occupation"] = form_data.get("profession", {}).get("value", {}).get("value", "")
                data["Employment"] = employment_details
                # Add customer relationships
                customer_relationships = []
                customer_relationships.append({
                    "CustomerName":  form_data.get("kin_name", {}).get("value", ""),
                    "Relationship": form_data.get("kin_relationship", {}).get("value", "").get("value", ""),
                })
                data["CustomerRelationships"] = customer_relationships
                #add manager details
                manager_details = {}
                manager_details["Name"] = form_data.get("manager_name", {}).get("value", "")
                manager_details["Email"] = form_data.get("manager_email", {}).get("value", "")
                data["RMDetails"] = manager_details
                #add product details here
                product_details = {}
                product_details["Product"] = common_data.get("productDetails", {})
                data["product_details"] = product_details



                #contruct payload
                payload["data"] = data
                payload["profile_id"] = additional_data.get("profile_id", "")
                payload["Success"] = True
            else:
                logger.info(f"Form Data Found Empty")
                payload["data"] = {}
                payload["profile_id"] = ""
                payload["Success"] = False
        else:
            logger.info(f"Application Data Found Empty")
        return payload
    except Exception as e:
        logger.exception(f"Unhandled Exception Occurred: {e}")
        raise StandardException(code='ER-0016', status_code=status.HTTP_400_BAD_REQUEST)