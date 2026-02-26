import logging
from datetime import datetime

import pytz

from ..config.journey_config import (CREATE_RETAIL_CIF_SERVICE_REQUEST_ID,
                                     CREATE_RETAIL_CIF_SERVICE_NAME, COUNTRY_CODE, TIME_STAMP, SERVICE_REQ_VERSION,
                                     CHANNEL_ID,
                                     )

logger = logging.getLogger(__name__)


def create_retail_cif_payload(data: dict) -> tuple:
    base_header = {
        "requestUUId": "ReqId_" + str(int(datetime.now(pytz.timezone(TIME_STAMP)).timestamp() * 1000)),
        "serviceRequestVersion": SERVICE_REQ_VERSION,
        "channelId": CHANNEL_ID,
        "messageDateTime": datetime.now(pytz.timezone(TIME_STAMP)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3],
        "countryCode": COUNTRY_CODE,
    }
    header = base_header
    header["serviceRequestId"] = CREATE_RETAIL_CIF_SERVICE_REQUEST_ID
    header["serviceName"] = CREATE_RETAIL_CIF_SERVICE_NAME
    request_id = header["requestUUId"]

    payload = {
        "header": header,
        "data": {
            "requestId": data["request_id"],
            "customerId": "",
            "customerType": "RETAIL",
            "salutation": data["salutation"],
            "firstName": data["first_name"],
            "middleName": data["middle_name"],
            "lastName": data["last_name"],
            "shortName": data["short_name"],
            "preferredName": data["preferred_name"],
            "guardianName": data["guardian_name"],
            "guardianCode": data["guardian_code"],
            "guardianRelType": data["guardian_rel_type"],
            "guardianCIFID": data["guardian_cif_id"],
            "isMinor": data["is_minor"],
            "dateOfBirth": data["date_of_birth"],
            "custHealthCode": data["health_code"],
            "secureId": data["secure_id"],
            "foreignTaxReporting": data["foreign_tax"],
            "dateOfJoining": data["date_of_joining"],
            "PrefMobAlertType": data["pref_mobile_alert_type"],
            "residingCountry": data["residing_country"],
            "class": data["class"],
            "section": data["section"],
            "rmCode": data["rm_code"],
            "gender": data["gender"],
            "isNonResident": data["is_non_resident"],
            "nationality": data["nationality"],
            "branchCode": data["primary_sol_id"],
            "qualification": "",
            "occupation": data["occupation"],
            "baseCurrency": data["base_currency"],
            "customerSegment": data["segment"],
            "customerSubSegment": data["subsegment"],
            "maritalStatus": data["marital_status"],
            "isStaff": data["is_staff"],
            "employeeId": data["employment_id"],
            "riskRating": data['risk_rating'],
            "employmentType": data["employment_type"],
            "manager": data["relationship_manager_id"],
            "sector": data["sector"],
            "subSector": data["subsector"],
            "nameOfEmployer": data["employer_name"],
            "natureOfIncome": data["nature_of_income"],
            "sourceOfIncome": data["source_of_income"],
            "address": data["address"],
            "contact": data["contact"],
            "documents": data["documents"],
            "schemeCode": data['scheme_code'],
            "schemeType": data['scheme_type'],
            "glSubheadCode": data['gl_sub_head_code'],
            "acctCurrency": data["account_currency"],
            "relPartyCode": "",
            "signatureBase64": data['signature_base64'],
            "requireStatementDelivery": data["delivery_of_statement"],
            "statementDeliveryChannel": data["delivery_channel"],
            "frequencyOfStatement": data["delivery_frequency"],
            "availTradeFinance": data["avail_inland_finance"],
            "nativeLanguageCode": data["native_language_code"],
            "requireAlert": data["alert_required"],
            "enableInternetBanking": data["enable_internet_banking"],
            "enableUSSDBanking": data["enable_ussd"],
            "enableMobileBanking": data["enable_mobile_app"],
            "purgeAllowed": data["purge_allowed"],
            "assetClassificationControl": data["assert_classification_control"],
            "preferentialExpiryDate": data["preferential_expiry_date"],
            "enableCrmAlerts": data["enable_crm_alerts"],
            "pepIndicator": data["pep_indicator"],
            "nonResidentCountryType": data["non_resident_country_type"],
            "incomeFrequency": data["income_frequency"],
            "employmentPeriod": data["employment_period"],
            "addressOfEmployer": data["employer_address"],
            "region": data["region"],
            "language": data["language"],
            "alertChannel": data["alert_channel"],
            "staffID": data["staff_id"],
            "incomeAmount": data["income_amount"],
            "incomeAmountCurrency": data["income_currency"],
            "identificationType": "",
            "NREBecomingDt": data["turned_non_resident_on"],
            "occupationLegal": data["occupation_legal"],
            "makerId": data["maker_id"],
            "verifierId": data["verifier_id"],
            "cobApplicationId": data['cob_application_id'],
            "riskProfileScore": data['risk_profile_score'],
            "pepDescription": data['pep_description']
        }
    }
    return payload, request_id

