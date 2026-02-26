import logging
from datetime import datetime
from onboarding.helpers.v1.application_utils import get_latest_version_application
from onboarding.helpers.v1.product_utils import retrieve_product_helper
from django.conf import settings
from s3client.s3lib import S3Client

from .....external_api.config.constants import CONTENT_TYPE_MAPPING

import pytz

# from ....utils import fetch_signature_link
# from .....external_api.config.journey_config import TIME_STAMP
# from ...wrappers.minio_to_base64 import convert_minio_to_base64, convert_minio_to_bas64_with_content_type
# from ...client_utils.retail.date_utils import convert_date_to_dd_mm_yyyy
logger = logging.getLogger(__name__)

KENYA_TIMEZONE = pytz.timezone("Africa/Nairobi")


def formatted_income(income):
    logger.info(f"=============== INCOME =================== {income}")
    if income == "":
        return ""
    else:
        income = int(income)
        if income <= 2:
            return "Below Kshs. 100,000"
        elif 2 < income <= 4:
            return "Between Kshs. 100,000 - Kshs. 250,000"
        else:
            return "Above Kshs. 250,000"


def get_pre_signed_url_from_url(url):
    external_url = url.split('?')[0]
    internal_url = external_url.replace(f"{settings.S3_EXTERNAL_HOST_URL}", f"{settings.S3_INTERNAL_HOST_URL}")
    object_path = internal_url.split(f"{settings.BUCKET_NAME}/")[-1]
    file_name = object_path.split("/")[-1]
    file_extension = file_name.split(".")[-1]
    content_type = CONTENT_TYPE_MAPPING.get(file_extension.lower(), "")

    bucket_name = settings.BUCKET_NAME
    logger.info(f"obj-path : {object_path}, c-type : {content_type}, bucket: {bucket_name}, url: {url}")
    new_client = S3Client(access_key=settings.S3_ACCESS_KEY,
                          secret_key=settings.S3_SECRET_KEY,
                          internal_host_url=settings.S3_INTERNAL_HOST_URL,
                          external_host_url=settings.S3_INTERNAL_HOST_URL
                          )
    link = new_client.generate_pre_signed_link(
        bucket_name=bucket_name,
        object_path=object_path,
        expires_in=10000
    )

    return link


def download_application_picsum_payload(data: dict, product_name: str, internal_reference: str, TENANT: str,
                                        product_key: str, customer_type: str, additional_data: dict):
    account_category_mapping = {
        "SAVINGS": "Savings",
        "CURRENT": "Current",
    }
    if customer_type == "ntb":
        logger.info('Creating payload for picsum generation')
        logger.info(f"product_name-->{product_name}")
        logger.info(f"customer_type-->{customer_type}")
        product_details = retrieve_product_helper(product_key=product_key, tenant=TENANT)
        retail_account_category = product_details.get("product_metadata", {}).get("retail_account_category")
        logger.info(f"retail_account_category-->{retail_account_category}")
        signature = data.get('document_upload', {}).get('signature_upload_url', {}).get('value', "")
        signature_url = get_pre_signed_url_from_url(signature)
        selfie = data.get('document_upload', {}).get('selfie_upload_url', {}).get('value', "")
        logger.info(f"selfie-->{selfie}, signature-->{signature}")
        selfie_url = get_pre_signed_url_from_url(selfie)
        logger.info("printing the data")
        logger.info(data)
        # home_address = data.get("home_address_line", {}).get("value", "")
        # logger.info(f"home_address-->{home_address}")

        # signature=data.get("document_upload",{}).get("signature_upload",{}).get("value","")
        email = data.get("otp_test", {}).get("email_id", {}).get("value", "")
        # application_date = str(SingleCIFRT.objects.get(internal_reference=internal_reference,tenant=TENANT).submit_timestamp)
        # application_date = datetime.strptime(application_date, "%Y-%m-%d %H:%M:%S.%f%z")
        # logger.warning(f"the application date is ------------------{application_date}")
        # application_date_formatted = application_date.strftime("%d-%m-%Y") if application_date else ""
        # logger.warning(f"the formatted application date is ------------------{application_date_formatted}")
        submit_timestamp = str(
            get_latest_version_application(internal_reference=internal_reference, tenant=TENANT).get("submit_timestamp"))
        application_date = datetime.fromisoformat(submit_timestamp)
        application_date_kenya = application_date.astimezone(KENYA_TIMEZONE)
        application_date_formatted = application_date_kenya.strftime("%d-%m-%Y")
        logger.warning(
            f"the formatted application date is - {application_date_formatted} and application_date_kenya is - {application_date_kenya} and application date is - {application_date} and submit timestamp is - {submit_timestamp}")

        clarify_check_result = additional_data.get('clarify_check_result', {})
        pep_hit = "Yes" if clarify_check_result.get('pep', False) else "No"
        customerId = str(additional_data.get("create_customer_result", {}).get("customerId", ""))
        account_number = str(
            additional_data.get("account_creation_result", {}).get("details", {}).get("profitsAccountNumber", ""))
        dob = data.get("personal_information", {}).get("date_of_birth", {}).get("value", "")
        dob_formatted = datetime.fromisoformat(dob).strftime("%d-%m-%Y") if dob else ""
        logger.warning(f"the dob is ----{dob} and the formatted dob is ---{dob_formatted}")
        account_creation_date = application_date_formatted
        frequency = data.get("account_preferences", {}).get("statement_preferences", {}).get("value", {}).get("label", "")
        town = data.get("address_information", {}).get("postal_address_town", {}).get("value", "")
        title = data.get('personal_information').get("salutation", {}).get("value", {}).get("label", "")
        branch = data.get('personal_information').get("branch_selection", {}).get("value", {}).get("label", "")
        gender = "female" if data.get("personal_information", {}).get("gender", {}).get("value", {}).get("value", "") == "F" else "male"
        country = data.get('personal_information').get("nationality", {}).get("value", {}).get("label", "")
        non_res = "Yes" if data.get("personal_information", {}).get("residential_status", {}).get("value", {}).get("value", "") == "Y" else "No"
        surname = data.get('personal_information').get("last_name", {}).get("value", "")
        currency = data.get("personal_information", {}).get("prod_currency", {}).get("value", "")
        kin_name = data.get('personal_information').get("kin_name", {}).get("value", "")
        house_num = data.get("address_information", {}).get("postal_address_line1", {}).get("value", "")
        residence = ""
        income = data.get("employment_information", {}).get("income_levels", {}).get("value", {}).get("value", "")
        avg_income = formatted_income(income)
        chequebook = "Yes" if data.get("account_preferences", {}).get("cheque_book", {}).get("value", {}).get("value", "") == "Y" else "No"
        debit_card = "Yes" if data.get("account_preferences", {}).get("debit_card", {}).get("value", {}).get("value", "") == "Y" else "No"
        first_name = data.get("personal_information", {}).get("first_name", {}).get("value", "")
        occupation = data.get("employment_information", {}).get("occupation", {}).get("value", {}).get("label", "")
        other_occupation = ""
        if occupation in ['SALARIED', 'SELF EMPLOYED']:
            occupation = occupation
        else:
            occupation = ""
            other_occupation = occupation
        designation = data.get("employment_information", {}).get("profession", {}).get("value", {}).get("label", "")
        employer_address = data.get("employment_information", {}).get("employer_address", {}).get("value", "")
        country_of_income = data.get("employment_information", {}).get("country_of_income", {}).get("value", {}).get("label", "")
        holder_name = f"{first_name} {surname}"
        kra_pin_num = data.get("personal_information", {}).get("kra_pin", {}).get("value", "")
        middle_name = data.get("personal_information", {}).get("middle_name", {}).get("value", "")
        nationality = data.get("personal_information", {}).get("nationality", {}).get("value", {}).get("label", "")
        other_title = ""
        postal_code = data.get("address_information", {}).get("postal_address_postal_code", {}).get("value", "")
        account_type = account_category_mapping.get(retail_account_category, "")
        current_currency = ""
        current_product_name = ""
        savings_currency = ""
        savings_product_name = ""
        if account_type == "Current":
            current_currency = currency
            current_product_name =product_name
            savings_currency = ""
            savings_product_name = ""
        elif account_type == "Savings":
            current_currency=""
            current_product_name =""
            savings_currency = currency
            savings_product_name = product_name
        else:
            current_currency = ""
            current_product_name = ""
            savings_currency = ""
            savings_product_name = ""
        kin_relation = data.get("personal_information", {}).get("kin_relationship", {}).get("value", {}).get("value", "")

        if data.get('otp_test', {}).get("primary_id_type", {}).get("value", {}).get("label","") == "Passport":
            passport_num = data.get('otp_test', {}).get("passport_id_number", {}).get("value", "")
        else:
            passport_num = data.get('otp_test', {}).get("nid_number", {}).get("value", "")
        # passport_num = data.get("passport_id_number", {}).get("value", "")
        product_name = product_name
        employer_name = data.get("employment_information", {}).get("employer_name", {}).get("value", "")
        marital_status = data.get("personal_information", {}).get("family_status", {}).get("value", {}).get("label", "")
        postal_address = f"{house_num} {town} {postal_code}"
        residency_town = data.get("address_information", {}).get("physical_address_town", {}).get("value", "")
        has_usa_address = "Yes" if data.get("personal_information", {}).get("us_citizen_check", {}).get("value", {}).get("value", "") == "Y" else "No"
        is_usa_resident = "Yes" if data.get("personal_information", {}).get("us_citizen_check", {}).get("value", {}).get("value", "") == "Y" else "No"
        pref_mobile_num = data.get("otp_test", {}).get("phone_number", {}).get("value", "")
        mobile_banking_check = "Yes" if data.get("account_preferences", {}).get("mobile_banking_services", {}).get("value", {}).get("value",
                                                                                                     "") == "Y" else "No"
        online_banking_check = "Yes" if data.get("account_preferences", {}).get("online_banking", {}).get("value", {}).get("value",
                                                                                            "") == "Y" else "No"
        whizz_banking_check = "Yes" if data.get("account_preferences", {}).get("whizz_banking_services", {}).get("value", {}).get("value",
                                                                                            "") == "Y" else "No"
        preferred_code = data.get("accout_preferences", {}).get("whizz_preferred_code", {}).get("value", "")
        daily_limit = data.get("accout_preferences", {}).get("transaction_limit", {}).get("value", "")
        residence_country = data.get("personal_information", {}).get("nationality", {}).get("value", {}).get("label", "")
        specimen_signature = ""
        physical_house_num = data.get("address_information", {}).get("physical_address_line1", {}).get("value", "")
        physical_postal_code = data.get("address_information", {}).get("physical_address_postal_code", {}).get("value", "")
        residential_physical_address = f"{physical_house_num} {residency_town} {physical_postal_code}"
        kin_mobile_number = data.get("personal_information", {}).get("kin_phone_number", {}).get("value", "")
        number_of_cheque_leaves = data.get("account_preferences", {}).get("number_of_cheque_leaves", {}).get("value", {}).get("value", "")
        if number_of_cheque_leaves in ["50", "100"]:
            number_of_cheque_leaves = number_of_cheque_leaves
        else:
            number_of_cheque_leaves = ""

        risk = data.get("document_upload", {}).get("risk_score", {}).get("value", "")
        manager_name = data.get("personal_information", {}).get("manager_name", {}).get("value", {}).get("label", "")
        sales_code = data.get("account_preferences", {}).get("sales_code", {}).get("value", "")
        segment = data.get("account_preferences", {}).get("customer_segment", {}).get("value", "")

        file_name_eform = f"{customerId}_{surname}{first_name[0]}_EF.pdf"
        logger.warning(f"-------------- e_form_file_name is ------- {file_name_eform}")

        logger.info(f"data-----------------------------------")
        logger.info(f"email-->{email}")
        logger.info(f"application_date_formatted -->{application_date_formatted}")
        logger.info(f"dob_formatted-->{dob_formatted}")
        logger.info(f"account_creation_date-->{account_creation_date}")
        logger.info(f"frequency-->{frequency}")
        logger.info(f"town-->{town}")
        logger.info(f"title-->{title}")
        logger.info(f"branch-->{branch}")
        logger.info(f"gender-->{gender}")
        logger.info(f"country-->{country}")
        logger.info(f"non_res-->{non_res}")
        logger.info(f"surname-->{surname}")
        logger.info(f"currency-->{currency}")
        logger.info(f"kin_name-->{kin_name}")
        logger.info(f"house_num-->{house_num}")
        logger.info(f"residence-->{residence}")
        logger.info(f"income-->{income}")
        logger.info(f"avg_income-->{avg_income}")
        logger.info(f"chequebook-->{chequebook}")
        logger.info(f"debit_card-->{debit_card}")
        logger.info(f"first_name-->{first_name}")
        logger.info(f"occupation-->{occupation}")
        logger.info(f"other_occupation --> {other_occupation}")
        logger.info(f"employer address --> {employer_address}")
        logger.info(f"designation --> {designation}")
        logger.info(f"holder_name-->{holder_name}")
        logger.info(f"kra_pin_num-->{kra_pin_num}")
        logger.info(f"middle_name-->{middle_name}")
        logger.info(f"nationality-->{nationality}")
        logger.info(f"other_title-->{other_title}")
        logger.info(f"postal_code-->{postal_code}")
        logger.info(f"account_type-->{account_type}")
        logger.info(f"kin_relation-->{kin_relation}")
        logger.info(f"passport_num-->{passport_num}")
        logger.info(f"product_name-->{product_name}")
        logger.info(f"employer_name-->{employer_name}")
        logger.info(f"marital_status-->{marital_status}")
        logger.info(f"postal_address-->{postal_address}")
        logger.info(f"residency_town-->{residency_town}")
        logger.info(f"has_usa_address-->{has_usa_address}")
        logger.info(f"is_usa_resident-->{is_usa_resident}")
        logger.info(f"pref_mobile_num-->{pref_mobile_num}")
        logger.info(f"mobile_banking_check-->{mobile_banking_check}")
        logger.info(f"online_banking_check-->{online_banking_check}")
        logger.info(f"residence_country-->{residence_country}")
        logger.info(f"specimen_signature-->{specimen_signature}")
        logger.info(f"physical_house_num-->{physical_house_num}")
        logger.info(f"physical_postal_code-->{physical_postal_code}")
        logger.info(f"residential_physical_address-->{residential_physical_address}")
        logger.info(f"kin mobile number --> {kin_mobile_number}")
        logger.info(f"pep_hit --> {pep_hit}")
        logger.info(f"country of income --> {country_of_income}")
        logger.info(f"number of cheque leaves --> {number_of_cheque_leaves}")
        logger.info(f"signature --> {signature}")
        logger.info(f"signature generated url --> {signature_url}")
        logger.info(f"selfie --> {selfie}")
        logger.info(f"selfie generated url --> {selfie_url}")

        logger.info(f"payload-----------------------------------")

        picsum_payload_ntb = {
            "template": "HFC_APP_FORM",
            "file_name": file_name_eform,
            "data": {
                "data": {
                    "personal_joint": {
                        "branch": branch,
                        "date": application_date_formatted,
                        "account_type": account_type,
                        "current": {
                            "currency": current_currency,
                            "product_name": current_product_name
                        },
                        "savings": {
                            "currency": savings_currency,
                            "product_name": savings_product_name
                        },
                        "holder_name": holder_name,
                        "holder_type": "Personal"
                    },
                    "income": {
                        "type": occupation,
                        "place": "",
                        "telNo": "",
                        "street": "",
                        "country": country_of_income,
                        "foreign": "",
                        "phy_addr": employer_address,
                        "avg_income": avg_income,
                        "designation": designation,
                        "postal_code": "",
                        "employer_name": employer_name,
                        "employer_email": "",
                        "postal_address": "",
                        "other_income_type": other_occupation
                    },
                    "banking": {
                        "freq": frequency,
                        "cheque": number_of_cheque_leaves,
                        "services": [
                            {
                                "label": "HF Whizz Mobile Banking",
                                "checked": mobile_banking_check
                            },
                            {
                                "label": "HF Whizz Digital Collection Services",
                                "checked": whizz_banking_check
                            },
                            {
                                "label": "HFC Whizz Online Banking",
                                "checked": online_banking_check
                            }
                        ],
                        "email_indem": "Yes",
                        "preferred": preferred_code,
                        "debit_card": debit_card,
                        "e_statement": "Yes",
                        "daily_transaction_limit": daily_limit,
                        "cheque_book": chequebook
                    },
                    "contact": {
                        "town": town,
                        "email": email,
                        "estate": "",
                        "street": "",
                        "country": country,
                        "kin_name": kin_name,
                        "house_num": house_num,
                        "postal_code": postal_code,
                        "kin_relation": kin_relation,
                        "kin_mobile_num": kin_mobile_number,
                        "postal_address": postal_address,
                        "residency_town": residency_town,
                        "pref_mobile_num": pref_mobile_num,
                        "other_mobile_num": "",
                        "residency_country": residence_country,
                        "resedential_physical_address": residential_physical_address
                    },
                    "mandate": {
                        "account_mandate": "Sole",
                        "other_account_mandate": ""
                    },
                    "treasure": {
                        "dob": "",
                        "gender": "",
                        "minor_name": "",
                        "nationality": "",
                        "guardian_name": "",
                        "minor_cert_num": "",
                        "relation_to_applicant": ""
                    },
                    "official_use": {
                        "acc": account_number,
                        "aof": {
                            "ANS": "",
                            "CBO": "",
                            "DCO": "",
                            "EMB": "",
                            "EOB": ""
                        },
                        "pep": pep_hit,
                        "rim": customerId,
                        "date": "",
                        "form": "",
                        "name": "",
                        "risk": risk,
                        "clari": "",
                        "fatca": is_usa_resident,
                        "input": "",
                        "non_res": non_res,
                        "rel_man": manager_name,
                        "segment": segment,
                        "inp_date": "",
                        "inp_sign": "",
                        "ref_code": "",
                        "verified": "",
                        "auth_date": "",
                        "auth_sign": "",
                        "foreigner": "",
                        "signature": "",
                        "authorised": "",
                        "sales_code": sales_code,
                        "sales_name": "",
                        "id_certified": {
                            "W_nine": is_usa_resident,
                            "KRA_PIN": "",
                            "IPRS_check": "",
                            "App_details": "",
                            "original_ID": "",
                            "Specimen_sign": "",
                            "mandate_completed": "",
                            "Photograph_signatories": ""
                        },
                        "verified_date": "",
                        "verified_sign": ""
                    },
                    "personal_details": {
                        "dob": dob_formatted,
                        "tax": "",
                        "title": title,
                        "gender": gender,
                        "surname": surname,
                        "residence": residence,
                        "first_name": first_name,
                        "granted_poa": "",
                        "kra_pin_num": kra_pin_num,
                        "middle_name": middle_name,
                        "nationality": nationality,
                        "other_title": other_title,
                        "passport_num": passport_num,
                        "marital_status": marital_status,
                        "has_usa_address": has_usa_address,
                        "is_usa_resident": is_usa_resident
                    },
                    "customer_declaration": {
                        "sign_image": selfie_url,
                        "specimen_signature": signature_url
                    }
                }
            }}

        return picsum_payload_ntb

    else:

        logger.info('Creating payload for etb picsum generation')
        logger.info(f"product_name-->{product_name}")
        logger.info(f"customer_type-->{customer_type}")
        logger.info("printing the data")
        logger.info(data)
        email = data.get("otp_test", {}).get("email_id", {}).get("value", "")
        # application_date = str(SingleCIFRT.objects.get(internal_reference=internal_reference,tenant=TENANT).submit_timestamp)
        # application_date = datetime.strptime(application_date, "%Y-%m-%d %H:%M:%S.%f%z")
        # logger.warning(f"the application date is ------------------{application_date}")
        # application_date_formatted = application_date.strftime("%d-%m-%Y") if application_date else ""
        # logger.warning(f"the formatted application date is ------------------{application_date_formatted}")
        submit_timestamp = str(
            get_latest_version_application(internal_reference=internal_reference, tenant=TENANT).get("submit_timestamp"))
        application_date = datetime.fromisoformat(submit_timestamp)
        application_date_kenya = application_date.astimezone(KENYA_TIMEZONE)
        application_date_formatted = application_date_kenya.strftime("%d-%m-%Y")
        logger.warning(
            f"the formatted application date is - {application_date_formatted} and application_date_kenya is - {application_date_kenya} and application date is - {application_date} and submit timestamp is - {submit_timestamp}")
        dob = data.get("secondary_personal_information", {}).get("date_of_birth", {}).get("value", "")
        dob_formatted = datetime.fromisoformat(dob).strftime("%d-%m-%Y") if dob else ""
        logger.warning(f"the dob is ----{dob} and the formatted dob is ---{dob_formatted}")
        account_creation_date = application_date_formatted
        signature = data.get('signature_upload_url', {}).get('value', "")
        signature_url = get_pre_signed_url_from_url(signature)
        selfie = data.get('selfie_upload_url', {}).get('value', "")
        selfie_url = get_pre_signed_url_from_url(selfie)
        frequency = data.get("secondary_account_preferences", {}).get("statement_preferences", {}).get("value", {}).get("label", "")
        town = ""
        title = data.get("secondary_personal_information", {}).get("salutation", {}).get("value", {}).get("label", "")
        branch = data.get("secondary_personal_information", {}).get("branch_selection", {}).get("value", {}).get("label", "")
        gender = "female" if data.get("secondary_personal_information", {}).get("gender", {}).get("value", {}).get("value", "") == "F" else "male"
        country = data.get("secondary_personal_information", {}).get("nationality", {}).get("value", {}).get("label", "")
        non_res = ""
        surname = data.get("secondary_personal_information", {}).get("last_name", "").get("value", "")
        currency = ""
        if data.get("prod_currency_agent", {}).get("value", {}).get("label", "") == "":
            currency = data.get("secondary_personal_information", {}).get("prod_currency_staff", {}).get("value", {}).get("label", "")
        else:
            currency = data.get("secondary_personal_information", {}).get("prod_currency_agent", {}).get("value", {}).get("label", "")
        # currency=data.get("prod_currency", {}).get("value", "")
        kin_name = ""
        residence = ""
        clarify_check_result = additional_data.get('clarify_check_result', {})
        pep_hit = "Yes" if clarify_check_result.get('pep', False) else "No"
        dedup_check_result = additional_data.get("dedup_check_result", {})
        result = dedup_check_result.get("result", {})
        dedup_details = result.get("dedup_details", [])
        customerId = str(dedup_details[0].get("customerCustId")) if dedup_details and isinstance(dedup_details,
                                                                                                 list) else None
        account_number = str(
            additional_data.get("account_creation_result", {}).get("details", {}).get("profitsAccountNumber", ""))
        income = data.get("employment_information", {}).get("income_levels", {}).get("value", {}).get("value", "")
        avg_income = formatted_income(income)
        chequebook = "Yes" if data.get("secondary_account_preferences", {}).get("cheque_book", {}).get("value", {}).get("value", "") == "Y" else "No"
        debit_card = "Yes" if data.get("secondary_account_preferences", {}).get("debit_card", {}).get("value", {}).get("value", "") == "Y" else "No"
        first_name = data.get("secondary_personal_information", {}).get("first_name", "").get("value", "")
        logger.info(f"first_name ==================> {first_name}")
        occupation = data.get("employment_information", {}).get("occupation", {}).get("value", {}).get("label", "")
        other_occupation = ""
        if occupation in ['SALARIED', 'SELF EMPLOYED']:
            occupation = occupation
        else:
            occupation = ""
            other_occupation = occupation
        designation = data.get("employment_information", {}).get("profession", {}).get("value", {}).get("label", "")
        employer_address = data.get("employment_information", {}).get("employer_address", {}).get("value", "")
        country_of_income = data.get("employment_information", {}).get("country_of_income", {}).get("value", {}).get("label", "")
        holder_name = f"{first_name} {surname}"
        kra_pin_num = ""
        middle_name = data.get("secondary_personal_information", {}).get("middle_name", {}).get("value", "")
        nationality = data.get("secondary_personal_information", {}).get("nationality", {}).get("value", {}).get("label", "")
        other_title = ""
        postal_code = ""
        account_type = data.get("secondary_personal_information", {}).get("account_type", {}).get("value", {}).get("label", "")
        current_currency = ""
        current_product_name = ""
        savings_currency = ""
        savings_product_name = ""
        if account_type == "Current":
            current_currency = currency
            current_product_name =product_name
            savings_currency = ""
            savings_product_name = ""
        elif account_type == "Savings":
            current_currency=""
            current_product_name =""
            savings_currency = currency
            savings_product_name = product_name
        else:
            current_currency = ""
            current_product_name = ""
            savings_currency = ""
            savings_product_name = ""
        kin_relation = ""
        house_num = ""
        if data.get("otp_test", {}).get("primary_id_type", {}).get("value", {}).get("label", "") == "Passport":
            passport_num = data.get("otp_test", {}).get("nid_number", {}).get("value", "")
        else:
            passport_num = ""
        employer_name = data.get("employment_information", {}).get("employer_name", {}).get("value", "")
        marital_status = data.get("secondary_personal_information", {}).get("family_status", {}).get("value", {}).get("label", "")
        postal_address = ""
        residency_town = ""
        has_usa_address = ""
        is_usa_resident = ""
        pref_mobile_num = data.get("otp_test", {}).get("phone_number", {}).get("value", "")
        mobile_banking_check = "Yes" if data.get("secondary_account_preferences", {}).get("mobile_banking_services", {}).get("value", {}).get("value",
                                                                                                     "") == "Y" else "No"
        online_banking_check = "Yes" if data.get("secondary_account_preferences", {}).get("online_banking", {}).get("value", {}).get("value",
                                                                                            "") == "Y" else "No"
        residence_country = data.get("secondary_personal_information", {}).get("nationality", {}).get("value", {}).get("label", "")
        specimen_signature = ""
        physical_house_num = ""
        physical_postal_code = ""
        residential_physical_address = ""
        kin_mobile_number = ""
        number_of_cheque_leaves = data.get("secondary_account_preferences", {}).get("number_of_cheque_leaves", {}).get("value", {}).get("value", "")
        if number_of_cheque_leaves in ["50", "100"]:
            number_of_cheque_leaves = number_of_cheque_leaves
        else:
            number_of_cheque_leaves = ""

        risk = data.get("document_upload", {}).get("risk_score", {}).get("value", "")
        manager_name = data.get("secondary_personal_information", {}).get("manager_name", {}).get("value", {}).get("label", "")
        sales_code = data.get("secondary_account_preferences", {}).get("sales_code", {}).get("value", "")
        segment = data.get("secondary_account_preferences", {}).get("customer_segment", {}).get("value", "")
        file_name_eform = f"{customerId}_{surname}{first_name[0]}_EF.pdf"
        logger.warning(f"-------------- e_form_file_name is ------- {file_name_eform}")

        logger.info(f"data-----------------------------------")
        logger.info(f"email-->{email}")
        logger.info(f"application_date_formatted -->{application_date_formatted}")
        logger.info(f"dob_formatted-->{dob_formatted}")
        logger.info(f"account_creation_date-->{account_creation_date}")
        logger.info(f"frequency-->{frequency}")
        logger.info(f"town-->{town}")
        logger.info(f"title-->{title}")
        logger.info(f"branch-->{branch}")
        logger.info(f"gender-->{gender}")
        logger.info(f"country-->{country}")
        logger.info(f"non_res-->{non_res}")
        logger.info(f"surname-->{surname}")
        logger.info(f"currency-->{currency}")
        logger.info(f"kin_name-->{kin_name}")
        logger.info(f"house_num-->{house_num}")
        logger.info(f"residence-->{residence}")
        logger.info(f"income-->{income}")
        logger.info(f"avg_income-->{avg_income}")
        logger.info(f"chequebook-->{chequebook}")
        logger.info(f"debit_card-->{debit_card}")
        logger.info(f"first_name-->{first_name}")
        logger.info(f"occupation-->{occupation}")
        logger.info(f"other_occupation --> {other_occupation}")
        logger.info(f"employer address --> {employer_address}")
        logger.info(f"designation --> {designation}")
        logger.info(f"holder_name-->{holder_name}")
        logger.info(f"kra_pin_num-->{kra_pin_num}")
        logger.info(f"middle_name-->{middle_name}")
        logger.info(f"nationality-->{nationality}")
        logger.info(f"other_title-->{other_title}")
        logger.info(f"postal_code-->{postal_code}")
        logger.info(f"account_type-->{account_type}")
        logger.info(f"kin_relation-->{kin_relation}")
        logger.info(f"passport_num-->{passport_num}")
        logger.info(f"product_name-->{product_name}")
        logger.info(f"employer_name-->{employer_name}")
        logger.info(f"marital_status-->{marital_status}")
        logger.info(f"postal_address-->{postal_address}")
        logger.info(f"residency_town-->{residency_town}")
        logger.info(f"has_usa_address-->{has_usa_address}")
        logger.info(f"is_usa_resident-->{is_usa_resident}")
        logger.info(f"pref_mobile_num-->{pref_mobile_num}")
        logger.info(f"mobile_banking_check-->{mobile_banking_check}")
        logger.info(f"online_banking_check-->{online_banking_check}")
        logger.info(f"residence_country-->{residence_country}")
        logger.info(f"specimen_signature-->{specimen_signature}")
        logger.info(f"physical_house_num-->{physical_house_num}")
        logger.info(f"physical_postal_code-->{physical_postal_code}")
        logger.info(f"residential_physical_address-->{residential_physical_address}")
        logger.info(f"kin mobile number --> {kin_mobile_number}")
        logger.info(f"country of income --> {country_of_income}")
        logger.info(f"number of cheque leaves --> {number_of_cheque_leaves}")
        logger.info(f"signature --> {signature}")
        logger.info(f"signature generated url --> {signature_url}")
        logger.info(f"selfie --> {selfie}")
        logger.info(f"selfie generated url --> {selfie_url}")

        logger.info(f"payload-----------------------------------")

        picsum_payload_etb = {
            "template": "HFC_APP_FORM",
            "file_name": file_name_eform,
            "data": {
                "data": {
                    "personal_joint": {
                        "branch": branch,
                        "date": application_date_formatted,
                        "account_type": account_type,
                        "current": {
                            "currency": current_currency,
                            "product_name": current_product_name
                        },
                        "savings": {
                            "currency": savings_currency,
                            "product_name": savings_product_name
                        },
                        "holder_name": holder_name,
                        "holder_type": "Personal"
                    },
                    "income": {
                        "type": occupation,
                        "place": "",
                        "telNo": "",
                        "street": "",
                        "country": country_of_income,
                        "foreign": "",
                        "phy_addr": employer_address,
                        "avg_income": avg_income,
                        "designation": designation,
                        "postal_code": "",
                        "employer_name": employer_name,
                        "employer_email": "",
                        "postal_address": "",
                        "other_income_type": other_occupation
                    },
                    "banking": {
                        "freq": frequency,
                        "cheque": number_of_cheque_leaves,
                        "services": [
                            {
                                "label": "HF Whizz Mobile Banking",
                                "checked": mobile_banking_check
                            },
                            {
                                "label": "HF Whizz Digital Collection Services",
                                "checked": ""
                            },
                            {
                                "label": "HFC Whizz Online Banking",
                                "checked": online_banking_check
                            }
                        ],
                        "email_indem": "Yes",
                        "preferred": "",
                        "debit_card": debit_card,
                        "e_statement": "Yes",
                        "daily_transaction_limit": "",
                        "cheque_book": chequebook
                    },
                    "contact": {
                        "town": town,
                        "email": email,
                        "estate": "",
                        "street": "",
                        "country": country,
                        "kin_name": kin_name,
                        "house_num": house_num,
                        "postal_code": postal_code,
                        "kin_relation": kin_relation,
                        "kin_mobile_num": kin_mobile_number,
                        "postal_address": postal_address,
                        "residency_town": residency_town,
                        "pref_mobile_num": pref_mobile_num,
                        "other_mobile_num": "",
                        "residency_country": residence_country,
                        "resedential_physical_address": residential_physical_address
                    },
                    "mandate": {
                        "account_mandate": "Sole",
                        "other_account_mandate": ""
                    },
                    "treasure": {
                        "dob": "",
                        "gender": "",
                        "minor_name": "",
                        "nationality": "",
                        "guardian_name": "",
                        "minor_cert_num": "",
                        "relation_to_applicant": ""
                    },
                    "official_use": {
                        "acc": account_number,
                        "aof": {
                            "ANS": "",
                            "CBO": "",
                            "DCO": "",
                            "EMB": "",
                            "EOB": ""
                        },
                        "pep": pep_hit,
                        "rim": customerId,
                        "date": "",
                        "form": "",
                        "name": "",
                        "risk": risk,
                        "clari": "",
                        "fatca": is_usa_resident,
                        "input": "",
                        "non_res": non_res,
                        "rel_man": manager_name,
                        "segment": segment,
                        "inp_date": "",
                        "inp_sign": "",
                        "ref_code": "",
                        "verified": "",
                        "auth_date": "",
                        "auth_sign": "",
                        "foreigner": "",
                        "signature": "",
                        "authorised": "",
                        "sales_code": sales_code,
                        "sales_name": "",
                        "id_certified": {
                            "W_nine": is_usa_resident,
                            "KRA_PIN": "",
                            "IPRS_check": "",
                            "App_details": "",
                            "original_ID": "",
                            "Specimen_sign": "",
                            "mandate_completed": "",
                            "Photograph_signatories": ""
                        },
                        "verified_date": "",
                        "verified_sign": ""
                    },
                    "personal_details": {
                        "dob": dob_formatted,
                        "tax": "",
                        "title": title,
                        "gender": gender,
                        "surname": surname,
                        "residence": residence,
                        "first_name": first_name,
                        "granted_poa": "",
                        "kra_pin_num": kra_pin_num,
                        "middle_name": middle_name,
                        "nationality": nationality,
                        "other_title": other_title,
                        "passport_num": passport_num,
                        "marital_status": marital_status,
                        "has_usa_address": has_usa_address,
                        "is_usa_resident": is_usa_resident
                    },
                    "customer_declaration": {
                        "sign_image": signature_url,
                        "specimen_signature": selfie_url
                    }
                }
            }}

        return picsum_payload_etb
