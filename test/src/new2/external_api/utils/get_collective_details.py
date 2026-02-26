import time
import functools
import logging
import phonenumbers

logger = logging.getLogger(__name__)


def get_address_details(data: dict):
    address = [
        {
            "addressLine1": data["address_information"]["home_address_line"]["value"],
            "addressLine2": data["address_information"]["home_address_line_2"]["value"],
            "addressLine3": data["address_information"]["home_address_line_3"]["value"],
            "city": data["address_information"]["home_city"]["value"]["value"],
            "state": data["address_information"]["home_province"]["value"]["value"],
            "country": data["address_information"]["home_country"]["value"]["value"],
            "zip": data["address_information"]["home_postal_code"]["value"],
            "addressType": "Home",
            "isPreferred": "Y"
        },
        {
            "addressLine1": data["address_information"]["cor_address_line"]["value"],
            "addressLine2": data["address_information"]["cor_address_line_2"]["value"],
            "addressLine3": data["address_information"]["cor_address_line_3"]["value"],
            "city": data["address_information"]["cor_city"]["value"]["value"],
            "state": data["address_information"]["cor_province"]["value"]["value"],
            "country": data["address_information"]["cor_country"]["value"]["value"],
            "zip": data["address_information"]["cor_postal_code"]["value"],
            "addressType": "Mailing",
            "isPreferred": "N"
        }
    ]
    return address


def get_contact_details(data: dict):

    primary_number = data.get("contact_information", {}).get("primary_number", {}).get("value", "")
    secondary_number = data.get("contact_information", {}).get("secondary_number", {}).get("value", "")
    email = data["contact_information"].get("email").get("value")
    contact = []

    if primary_number:
        primary_number_obj = phonenumbers.parse(primary_number)
        primary_number_local_code = primary_number_obj.national_number
        primary_number_country_code = primary_number_obj.country_code
        contact.append({
            "phoneOrEmail": "PHONE",
            "phoneEmailType": "MOB",
            "email": "",
            "phoneNum": primary_number,
            "phoneNumCityCode": primary_number_local_code,
            "phoneNumCountryCode": primary_number_country_code,
            "isPreferred": "Y"
        })
    if secondary_number:
        secondary_number_obj = phonenumbers.parse(secondary_number)
        secondary_number_local_code = secondary_number_obj.national_number
        secondary_number_country_code = secondary_number_obj.country_code
        contact.append({
            "phoneOrEmail": "PHONE",
            "phoneEmailType": "MOB",
            "email": "",
            "phoneNum": secondary_number,
            "phoneNumCityCode": secondary_number_local_code,
            "phoneNumCountryCode": secondary_number_country_code,
            "isPreferred": "N"
        })

    if email:
        contact.append(
        {
            "phoneOrEmail": "EMAIL",
            "phoneEmailType": "COMMEML",
            "email": data["contact_information"]["email"]["value"],
            "phoneNum": "",
            "phoneNumCityCode": "",
            "phoneNumCountryCode": "",
            "isPreferred": "N"
        })

    return contact


def get_document_details(data: dict):
    documents = [
        {
            "documentType": "RET_OTHERMAN",
            "documentCode": data["personal_information"]["id_type"]["value"]["value"],
            "documentId": data["personal_information"]["id_number"]["value"],
            "identificationType": "",
            "dateOfIssue": data["personal_information"]["date_of_issue_pid"]["value"],
            "dateOfExpiry": data["personal_information"]["date_of_expiry_pid"]["value"],
            "placeOfIssue": data["personal_information"]["personal_place_of_issue"]["value"],
            "countryOfIssue": data["personal_information"]["country_of_issue"]["value"],
            "isPreferred": "Y"
        },
        {
            "documentType": "RET_SOF",
            "documentCode": data["address_proof"]["document_type"]["value"]["value"],
            "documentId": data["address_proof"]["document_id"]["value"],
            "dateOfIssue": data["address_proof"]["issue_date"]["value"],
            "dateOfExpiry": data["address_proof"]["expiry_date"]["value"],
            "placeOfIssue": data["address_proof"]["address_place_of_issue"]["value"]["value"],
            "countryOfIssue": data["address_proof"]["address_country_of_issue"]["value"]["value"],
            "isPreferred": "Y"
        },
        {
            "documentType": "RET_ADD",
            "documentCode": data["income_proof"]["income_document_code"]["value"]["value"],
            "documentId": data["income_proof"]["income_document_id"]["value"],
            "dateOfIssue": data["income_proof"]["income_issue_date"]["value"],
            "dateOfExpiry": data["income_proof"]["income_expiry_date"]["value"],
            "placeOfIssue": data["income_proof"]["income_place_of_issue"]["value"]["value"],
            "countryOfIssue": data["income_proof"]["income_country_of_issue"]["value"],
            "isPreferred": "Y"
        }
    ]
    return documents
