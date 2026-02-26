import uuid
from datetime import datetime
import random
import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ..config.journey_config import COUNTRY_CODE, TIME_STAMP, CHANNEL_ID, SERVICE_REQ_VERSION
from ..config.journey_config import (DEDUP_CHECK_API_VERSION,
                                     DEDUP_CHECK_SERVICE_REQUEST_ID,
                                     DEDUP_CHECK_API_SERVICE_NAME)
from ...wrappers.onboarding.client_utils.retail.date_utils import convert_date_to_dd_mm_yyyy
from ..utils.password_token import password_generator

logger = logging.getLogger(__name__)


def create_customer_request_payload(data: dict) -> tuple:
    if isinstance(data, dict) and data:
        logger.info(f"the data is ------------ {data}")
        # id_type = data.get('id_type')
        # id_number = data.get('id_number')
        address = data.get("addressline1", "")
        if not address:
            address = "1"
        request_id = str(uuid.uuid4())[:10]
        password, timestamp = password_generator()
        payload = {
            "messageId": str(uuid.uuid4())[:10],
            "channelId": CHANNEL_ID,
            "password": password,
            "timestamp": timestamp,
            "country": data.get("nationality", ""),
            "mobileNumber": data.get("phone_number", ""),
            "postalCode": data.get("postal_address_postal_code", ""),
            "personalEmail": data.get("email_id", ""),
            "salutationTitle": data.get("salutation", ""),
            "branchCode": data.get("branch_selection", ""),
            "firstName": data.get("first_name", ""),
            "postalAddress": address,
            "nationality": data.get("nationality", ""),
            "lastName": data.get("last_name", ""),
            "gender": data.get("gender", ""),
            "city": data.get("postal_address_town", ""),
            "statementFrequency": data.get("statement_preferences", ""),
            "kraPinNumber": data.get("kra_pin", ""),
            "educationLevel": data.get("education_level", ""),
            "countryCode": data.get("nationality", ""),
            "currency": data.get("currency", ""),
            "dateOfBirth": data.get("date_of_birth", ""),
            "productCode": "31103",
            "nationalIdNumber": data.get("nid_number", ""),
            "middleName": data.get("middle_name", ""),
            "idDateOfIssue": data.get("passport_date_of_issue", "")
        }
        # payload = {
        #     "messageId": uuid.uuid4().hex[:10],
        #     "channelId": CHANNEL_ID,
        #     "password": password,
        #     "timestamp": timestamp,
        #     "country": data.get("nationality", ""),
        #     "kinRelationship": data.get("kin_relationship", ""),
        #     "mobileNumber": data.get("phone_number", ""),
        #     "postalCode": data.get("postal_address_postal_code", ""),
        #     "personalEmail": data.get("email_id", ""),
        #     "atm": data.get("debit_card", ""),
        #     "prevHfcAccountNumber": "null",
        #     "salutationTitle": data.get("salutation", ""),
        #     "signatoryPersons": data.get("signatories", ""),
        #     "uniqueId": "jUTSRQPOweuINJBQD",
        #     "passportNumber": data.get("passport_id_number", ""),
        #     "w9": "",
        #     "accountTypeCode": data.get("account_type", ""),
        #     "kinPhone": "",
        #     "emailIndemnity": "",
        #     "idBackCopy": "",
        #     "branchCode": data.get("branch_selection", ""),
        #     "firstName": data.get("first_name", ""),
        #     "postalAddress": address,
        #     "nationality": data.get("nationality", ""),
        #     "kraPinCopy": "",
        #     "maritalStatus": data.get("family_status", ""),
        #     "lastName": data.get("last_name", ""),
        #     "acctHolder": "",
        #     "employerBusiness": "",
        #     "secondaryMobileNumber": "",
        #     "gender": data.get("gender", ""),
        #     "city": data.get("postal_address_town", ""),
        #     "signature": "",
        #     "smsAlerts": data.get("sms_alerts", ""),
        #     "houseNumber": "",
        #     "statementFrequency": data.get("statement_preferences", ""),
        #     "iapplyId": "CA205228",
        #     "accHolderOtherInstruction": "",
        #     "kraPinNumber": data.get("kra_pin", ""),
        #     "educationLevel": data.get("education_level", ""),
        #     "countryCode": data.get("nationality", ""),
        #     "citizenshipCountries": "null",
        #     "idRefNumber": "null",
        #     "currency": data.get("currency", ""),
        #     "digitalCollectionServices": "",
        #     "kinName": data.get("kin_name", ""),
        #     "dailyTransactionLimit": "",
        #     "dateOfBirth": data.get("date_of_birth", ""),
        #     "chequeLeaves": data.get("number_of_cheque_leaves", ""),
        #     "productCode": "31103",
        #     "internetBanking": data.get("online_banking", ""),
        #     "mobileBanking": data.get("mobile_banking_services", ""),
        #     "nationalIdNumber": data.get("nid_number", ""),
        #     "cheque": data.get("chequebook", ""),
        #     "netIncome": "",
        #     "middleName": data.get("middle_name", ""),
        #     "idDateOfIssue": data.get("passport_date_of_issue", ""),
        #     "isHfcAccountHolder": "",
        #     "idCopy": ""
        # }
        logger.info(f"This is the generated payload ---- {payload}")
        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
