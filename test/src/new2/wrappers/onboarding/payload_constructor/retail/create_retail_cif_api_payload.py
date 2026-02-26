import uuid
from lib.exception_handling import StandardException
from rest_framework import status
import logging
from ....config.core_config import BASE_HEADER, CHANNEL_ID
from ....config.application_config import (CREATE_RETAIL_CIF_SERVICE_REQUEST_ID,
                                           CREATE_RETAIL_CIF_API_NAME,
                                           CREATE_RETAIL_CIF_API_VERSION,
                                           CREATE_RETAIL_CIF_SERVICE_REQUEST_VERSION)

logger = logging.getLogger(__name__)


def create_retail_cif_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        request_id = str(uuid.uuid4())
        header = BASE_HEADER
        header["serviceRequestVersion"] = CREATE_RETAIL_CIF_SERVICE_REQUEST_VERSION
        header["apiVersion"] = CREATE_RETAIL_CIF_API_VERSION
        header["serviceRequestId"] = CREATE_RETAIL_CIF_SERVICE_REQUEST_ID
        header["serviceName"] = CREATE_RETAIL_CIF_API_NAME
        header["channelId"] = CHANNEL_ID

        payload = {
            "header": header,
            "data": {
                "requestId": data["requestId"],
                "customerId": data["customerId"],
                "customerType": data["customerType"],
                "salutation": data["salutation"],
                "firstName": data["firstName"],
                "middleName": data["middleName"],
                "lastName": data["lastName"],
                "dateOfBirth": data["dateOfBirth"],
                "gender": data["gender"],
                "isNonResident": data["isNonResident"],
                "nationality": data["nationality"],
                "branchCode": data["branchCode"],
                "qualification": data["qualification"],
                "occupation": data["occupation"],
                "baseCurrency": data["baseCurrency"],
                "customerSegment": data["customerSegment"],
                "customerSubSegment": data["customerSubSegment"],
                "maritalStatus": data["maritalStatus"],
                "isStaff": data["isStaff"],
                "employeeId": data["employeeId"],
                "riskRating": data["riskRating"],
                "employmentType": data["employmentType"],
                "manager": data["manager"],
                "sector": data["sector"],
                "subSector": data["subSector"],
                "nameOfEmployer": data["nameOfEmployer"],
                "natureOfIncome": data["natureOfIncome"],
                "sourceOfIncome": data["sourceOfIncome"],
                "address": data["address"],
                "contact": data["contact"],
                "documents": data["documents"],
                "schemeCode": data["schemeCode"],
                "schemeType": data["schemeType"],
                "glSubheadCode": data["glSubheadCode"],
                "acctCurrency": data["acctCurrency"],
                "relPartyCode": data["relPartyCode"],
                "signatureBase64": data["signatureBase64"],
                "requireStatementDelivery": data["requireStatementDelivery"],
                "statementDeliveryChannel": data["statementDeliveryChannel"],
                "frequencyOfStatement": data["frequencyOfStatement"],
                "availTradeFinance": data["availTradeFinance"],
                "nativeLanguageCode": data["nativeLanguageCode"],
                "requireAlert": data["requireAlert"],
                "enableInternetBanking": data["enableInternetBanking"],
                "enableUSSDBanking": data["enableUSSDBanking"],
                "enableMobileBanking": data["enableMobileBanking"],
                "purgeAllowed": data["purgeAllowed"],
                "assetClassificationControl": data["assetClassificationControl"],
                "preferentialExpiryDate": data["preferentialExpiryDate"],
                "enableCrmAlerts": data["enableCrmAlerts"],
                "pepIndicator": data["pepIndicator"],
                "nonResidentCountryType": data["nonResidentCountryType"],
                "incomeFrequency": data["incomeFrequency"],
                "employmentPeriod": data["employmentPeriod"],
                "addressOfEmployer": data["addressOfEmployer"],
                "region": data["region"],
                "language": data["language"],
                "alertChannel": data["alertChannel"],
                "staffID": data["staffID"],
                "incomeAmount": data["incomeAmount"],
                "incomeAmountCurrency": data["incomeAmountCurrency"],
                "identificationType": data["identificationType"],
                "NREBecomingDt": data["NREBecomingDt"],
                "occupationLegal": data["occupationLegal"],
                "makerId": data["makerId"],
                "verifierId": data["verifierId"],
                "cobApplicationId": data["cobApplicationId"],
                "riskProfileScore": data['riskProfileScore'],
                "pepDescription": data['pepDescription']
            },
        }

        return payload, request_id, header
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)

