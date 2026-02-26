def get_personal_info_publish_payload(updated_screen_data, identity, profile_id):
    # payload = {
    #     "data": {
    #         "branch": updated_screen_data.get("branch",{}).get("value",{}).get("label",""),
    #         "gender": updated_screen_data.get("gender",{}).get("value",{}).get("label",""),
    #         "id_number" : updated_screen_data.get("id_number",{}).get("value",""),
    #         "last_name" : updated_screen_data.get("last_name",{}).get("value",""),
    #         "first_name": updated_screen_data.get("first_name", {}).get("value", ""),
    #         "middle_name": updated_screen_data.get("middle_name", {}).get("value", ""),
    #         "nationality" : updated_screen_data.get("nationality",{}).get("value",{}).get("label",""),
    #         "date_of_birth" : updated_screen_data.get("date_of_birth", {}).get("value", ""),
    #         "family_status" : updated_screen_data.get("family_status",{}).get("value",{}).get("label",""),
    #         "place_of_birth" : updated_screen_data.get("place_of_birth", {}).get("value", ""),
    #         "education_level" : updated_screen_data.get("education_level",{}).get("value",{}).get("label",""),
    #         "primary_id_type" : updated_screen_data.get("primary_id_type",{}).get("value",{}).get("label",""),
    #         "illiterate_status" : updated_screen_data.get("illiterate_status", {}).get("value", ""),
    #         "select_salutation" : updated_screen_data.get("select_salutation",{}).get("value",{}).get("label",""),
    #         "non_resident_status" : updated_screen_data.get("non_resident_status",{}).get("value",{}).get("label",""),
    #         "passport_expiry_date" : updated_screen_data.get("passport_expiry_date", {}).get("value", ""),
    #         "upload_primary_id_url" : updated_screen_data.get("upload_primary_id_url", {}).get("value", ""),
    #         "person_with_disability" : updated_screen_data.get("person_with_disability",{}).get("value",{}).get("label",""),
    #         "passport_country_of_issue" : updated_screen_data.get("passport_country_of_issue",{}).get("value",{}).get("label","")
    #     },
    #     "profile_id": profile_id,
    #     "tenant": identity["tenant"]
    # }

    updated_screen_data = updated_screen_data.get("personal_info", {})

    payload = {
        "profile_id": profile_id,
        "tenant": identity["tenant"],
        "data": {
            "Customer": {
                "Salutation": updated_screen_data.get("select_salutation", {}).get("value", {}).get("label", ""),
                "First Name": updated_screen_data.get("first_name", {}).get("value", ""),
                "Middle Name": updated_screen_data.get("middle_name", {}).get("value", ""),
                "Last Name": updated_screen_data.get("last_name", {}).get("value", ""),
                "Citizenship": updated_screen_data.get("nationality", {}).get("value", {}).get("label", ""),
                "Residency": updated_screen_data.get("non_resident_status", {}).get("value", {}).get("label", ""),
                "Date of Birth": updated_screen_data.get("date_of_birth", {}).get("value", ""),
                "Place Of Birth": updated_screen_data.get("place_of_birth", {}).get("value", ""),
                "Primary ID Number": updated_screen_data.get("id_number", {}).get("value", ""),
                "Gender": updated_screen_data.get("gender", {}).get("value", {}).get("label", ""),
                "Marital Status": updated_screen_data.get("family_status", {}).get("value", {}).get("label", ""),
                "Disability": updated_screen_data.get("person_with_disability", {}).get("value", {}).get("label", "")
            },
            "Branch": updated_screen_data.get("branch", {}).get("value", {}).get("label", "")
        }
    }

    return payload


def get_address_information_profile_publish_payload(updated_screen_data, identity, profile_id):
    updated_screen_data = updated_screen_data.get("address_information", {})
    payload = {
        "profile_id": profile_id,
        "tenant": identity["tenant"],
        "data": {
            "Address Details": {
                "Primary Address": {
                    "addressLine1": updated_screen_data.get("postal_address_line1", {}).get("value", ""),
                    "addressLine2": updated_screen_data.get("postal_address_line2", {}).get("value", ""),
                    "addressLine3": updated_screen_data.get("postal_address_line3", {}).get("value", ""),
                    "city": updated_screen_data.get("postal_address_town", {}).get("value", ""),
                    "zip": updated_screen_data.get("postal_address_postal_code", {}).get("value", ""),
                    "addressType": "Postal",
                    "isPreferred": "Y"
                },
                "Secondary Address": {
                    "addressLine1": updated_screen_data.get("physical_address_line1", {}).get("value", ""),
                    "addressLine2": updated_screen_data.get("physical_address_line2", {}).get("value", ""),
                    "addressLine3": updated_screen_data.get("physical_address_line3", {}).get("value", ""),
                    "city": updated_screen_data.get("physical_address_town", {}).get("value", ""),
                    "zip": updated_screen_data.get("physical_address_postal_code", {}).get("value", ""),
                    "addressType": "Physical",
                    "isPreferred": "N"
                },
                "Non Resident Address": {
                    "addressLine1": updated_screen_data.get("nre_address_line_1", {}).get("value", ""),
                    "addressLine2": updated_screen_data.get("nre_address_line_2", {}).get("value", ""),
                    "addressLine3": updated_screen_data.get("nre_address_line_3", {}).get("value", ""),
                    "addressType": "NRE",
                    "isPreferred": "N"
                }
            }
        }
    }

    return payload


def get_income_and_employment_details_profile_publish_payload(updated_screen_data, identity, profile_id):
    updated_screen_data = updated_screen_data.get("income_and_employment_details", {})
    payload = {
        "profile_id": profile_id,
        "tenant": identity["tenant"],
        "data": {
            "Employment": {
                "Employment Status": updated_screen_data.get("employment_type", {}).get("value", {}).get("label", ""),
                "Employer Company Name": updated_screen_data.get("employer_name", {}).get("value", ""),
                "Employer Phone Number": updated_screen_data.get("employee_id", {}).get("value", ""),
                "Employment Start Date": updated_screen_data.get("date_of_joining", {}).get("value", ""),
                "Employer Address": updated_screen_data.get("employer_address", {}).get("value", ""),
                "Occupation": updated_screen_data.get("occupation_legal", {}).get("value", {}).get("label", ""),
                "Nature of Income": updated_screen_data.get("nature_of_income", {}).get("value", {}).get("label", ""),
                "Income Frequency": updated_screen_data.get("income_frequency", {}).get("value", {}).get("label", ""),
                "Source of Income": updated_screen_data.get("source_income", {}).get("value", {}).get("label", ""),
                "Gross Income": updated_screen_data.get("gross_income", {}).get("value", ""),
                "Foreign Account Tax Reporting Required": updated_screen_data.get("foreign_acc_tax_reporting", {}).get(
                    "value", {}).get("label", ""),
                "Foreign Tax Reporting Status": updated_screen_data.get("foreign_tax_reporting_status", {}).get("value",
                                                                                                                {}).get(
                    "label", ""),
                "Foreign Tax Reporting Country": updated_screen_data.get("foreign_tax_reporting_country", {}).get(
                    "value", {}).get("label", ""),
                "FATCA Form Upload": updated_screen_data.get("fatca_form_upload", {}).get("value", "")
            }
        }
    }

    return payload


def get_otp_verification_profile_publish_payload(updated_screen_data, identity, profile_id):
    updated_screen_data = updated_screen_data.get("otp_verification", {})

    payload = {
        "profile_id": profile_id,
        "tenant": identity["tenant"],
        "data": {
            "Contact Details": {
                "Primary Contact": {
                    "email": updated_screen_data.get("email_id", {}).get("value", ""),
                    "phoneNum": updated_screen_data.get("phone_number", {}).get("value", "")
                }
            }
        }
    }

    return payload


def get_corporate_credit_scoring_profile_publish_payload(updated_screen_data, identity, profile_id):
    updated_screen_data = updated_screen_data.get("corporate_credit_scoring", {})

    payload = {
        "profile_id": profile_id,
        "tenant": identity["tenant"],
        "data": {
            "Risk Details": {
                "Risk Rating": updated_screen_data.get("ccs_total_weight", {}).get("value", ""),
                "Risk Category": updated_screen_data.get("ccs_total_score", {}).get("value", ""),
                "Normalized Score": updated_screen_data.get("ccs_normalized_score", {}).get("value", "")
            }
        }
    }

    return payload


def get_risk_score_profile_publish_payload(updated_screen_data, identity, profile_id):
    updated_screen_data = updated_screen_data.get("risk_score", {})

    payload = {
        "profile_id": profile_id,
        "tenant": identity["tenant"],
        "data": {
            "Risk Details": {
                "Risk Score": updated_screen_data.get("risk_score", {}).get("value", ""),
                "Risk Rating": updated_screen_data.get("risk_rating", {}).get("value", ""),
            }
        }
    }

    return payload
