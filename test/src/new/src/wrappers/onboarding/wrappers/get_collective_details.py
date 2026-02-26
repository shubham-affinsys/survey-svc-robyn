import logging

from ..client_utils.retail.date_utils import convert_date_to_yyyy_mm_dd_t_00
import phonenumbers
logger = logging.getLogger(__name__)


def get_address_details(data: dict):
    address = []
    if data["address_information"]["home_address_line"]["value"]:
        home_address = {
            "addressLine1": data["address_information"]["home_address_line"]["value"],
            "addressLine2": data["address_information"]["home_address_line_2"]["value"],
            "addressLine3": data["address_information"]["home_address_line_3"]["value"],
            "city": data["address_information"]["home_city"]["value"]["value"],
            "state": data["address_information"]["home_province"]["value"]["value"],
            "country": data["address_information"]["home_country"]["value"]["value"],
            "zip": data["address_information"]["home_postal_code"]["value"],
            "addressType": "Home",
            "isPreferred": "Y"
        }
        address.append(home_address)
    if data["address_information"]["cor_address_line"]["value"]:
        mailing_address = {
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
        address.append(mailing_address)
    if data["address_information"]["nre_address_line_1"]["value"]:
        nre_address = {
            "addressLine1": data["address_information"]["nre_address_line_1"]["value"],
            "addressLine2": data["address_information"]["nre_address_line_2"]["value"],
            "addressLine3": data["address_information"]["nre_address_line_3"]["value"],
            "city": data["address_information"]["nre_city"]["value"]["value"],
            "state": data["address_information"]["nre_province"]["value"]["value"],
            "country": data["address_information"]["nre_country"]["value"]["value"],
            "zip": data["address_information"]["nre_postal_code"]["value"],
            "addressType": "NRERelative",
            "isPreferred": "N"
        }
        address.append(nre_address)
    return address


def get_contact_details(data: dict):

    primary_number = data["contact_information"].get("primary_number").get("value")
    secondary_number = data["contact_information"].get("secondary_number").get("value")
    email = data["contact_information"].get("email").get("value")
    contact = []

    if primary_number:
        primary_number_obj = phonenumbers.parse(data["contact_information"]["primary_number"]["value"])
        primary_number_local_code = str(primary_number_obj.national_number)
        primary_number_country_code = str(primary_number_obj.country_code)
        primary_phone_number_area_code = primary_number_local_code[:3]
        primary_phone_number_value = primary_number_local_code[3:]
        logger.info(f"primary_phone_number_value--> {primary_phone_number_value}, primary_phone_number_area_code --> {primary_phone_number_area_code}, primary_number_country_code--> {primary_number_country_code}")
        contact.append({
            "phoneOrEmail": "PHONE",
            "phoneEmailType": "MOB",
            "email": "",
            "phoneNum": primary_phone_number_value,
            "phoneNumCityCode": primary_phone_number_area_code,
            "phoneNumCountryCode": primary_number_country_code,
            "isPreferred": "Y"
        })
    if secondary_number:
        secondary_number_obj = phonenumbers.parse(data["contact_information"]["secondary_number"]["value"])
        secondary_number_local_code = str(secondary_number_obj.national_number)
        secondary_number_country_code = str(secondary_number_obj.country_code)
        secondary_phone_number_area_code = secondary_number_local_code[:3]
        secondary_phone_number_value = secondary_number_local_code[3:]
        logger.info(
            f"secondary_phone_number_value--> {secondary_phone_number_value}, secondary_phone_number_area_code --> {secondary_phone_number_area_code}, primary_number_country_code--> {primary_number_country_code}")
        contact.append({
            "phoneOrEmail": "PHONE",
            "phoneEmailType": "PPH1",
            "email": "",
            "phoneNum": secondary_phone_number_value,
            "phoneNumCityCode": secondary_phone_number_area_code,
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
            "isPreferred": "Y"
        })

    return contact

def get_document_details(data: dict):
    documents = [
        {
            "documentType": "RET_ID" if data.get("personal_information", {}).get("id_type", {}).get("value", {}).get("value", "") != "RBCERT" else "RET_ID_MINOR",
            "docDesc": data.get("personal_information", {}).get("id_type", {}).get("value", {}).get("label", ""),
            "docTypeDesc": "IDENTIFICATION PROOF - INDIVIDUAL",
            "documentCode": data["personal_information"]["id_type"]["value"]["value"],
            "documentId": data["personal_information"]["id_number"]["value"],
            "isDocumentVerified": data.get("personal_information", {}).get("is_doc_verified", {}).get("value", "").get("value", ""),
            "IDIssuedOrganisation": data.get("personal_information", {}).get("id_issued_organisation", {}).get("value", "").get("value", ""),
            "identificationType": "",
            "dateOfIssue": convert_date_to_yyyy_mm_dd_t_00(data["personal_information"]["date_of_issue_pid"]["value"]),
            "dateOfExpiry": convert_date_to_yyyy_mm_dd_t_00(data.get("personal_information", {}).get("date_of_expiry_pid", {}).get("value", "")),
            "placeOfIssue": data["personal_information"]["personal_place_of_issue"]["value"]["value"],
            "countryOfIssue": data["personal_information"]["country_of_issue"]["value"]["value"],
            "isPreferred": "Y"
        }
        # {
        #     "documentType": "RET_SOF",
        #     "documentCode": data["income_proof"]["income_document_code"]["value"]["value"],
        #     "documentId": data["income_proof"]["income_document_id"]["value"],
        #     "dateOfIssue": convert_date_to_yyyy_mm_dd_t_00(data["income_proof"]["income_issue_date"]["value"]),
        #     "placeOfIssue": data["income_proof"]["income_place_of_issue"]["value"]["value"],
        #     "countryOfIssue": data["income_proof"]["income_country_of_issue"]["value"]["value"],
        #     "isPreferred": "N"
        # },
        # {
        #     "documentType": "RET_ADD",
        #     "documentCode": data["address_proof"]["document_code"]["value"]["value"],
        #     "documentId": data["address_proof"]["document_id"]["value"],
        #     "dateOfIssue": convert_date_to_yyyy_mm_dd_t_00(data["address_proof"]["issue_date"]["value"]),
        #     "placeOfIssue": data["address_proof"]["address_place_of_issue"]["value"]["value"],
        #     "countryOfIssue": data["address_proof"]["address_country_of_issue"]["value"]["value"],
        #     "isPreferred": "N"
        # }
    ]
    return documents


def get_is_nre(non_resident_indicator):
    if non_resident_indicator=="NRE":
        return "Y"
    else:
        return "N"


LOOKUP_TYPE_FOR_NID_PASSPORT = ["NRC", "PASSPORT"]


def fetch_secure_id(lookup_type, id_number="", tpin_value=""):
    logger.info(f"User as selected lookup_type-->{lookup_type}")
    if lookup_type in LOOKUP_TYPE_FOR_NID_PASSPORT:
        lookup_value = id_number.strip()
    else:
        lookup_value = tpin_value.strip()
    logger.info(f"The value that should be passed with lookup_value-->{lookup_value}")
    return str(lookup_value)

