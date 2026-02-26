import ast
from datetime import datetime
import pytz
from metadata.client import get_journey_conf
from ..config.constants import CURRENT_TENANT

# API Settings
ENABLE_API_LOGGING = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT, key="ENABLE_API_LOGGING", default="True"))
VERIFY_SSL = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT, key="VERIFY_SSL", default="False"))
DMS_VERIFY_SSL = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT, key="DMS_VERIFY_SSL", default="False"))
#LOGO
HEADER_LOGO_URL = get_journey_conf(tenant=CURRENT_TENANT, key="HEADER_LOGO_URL")

TIME_STAMP = get_journey_conf(tenant=CURRENT_TENANT, key="TIME_STAMP", default="UTC")

# New Card API
BYPASS_APPLY_NEW_CARD_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                              key="BYPASS_APPLY_NEW_CARD_API",
                                                              default="False"))
APPLY_NEW_CARD_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT,
                                           key="APPLY_NEW_CARD_ENDPOINT", default="https://dev-digitalbankingapi.fmbch.com/Magicxpi/MgWebRequester.dll?appname=IFSISOCardAPI&prgname=HTTP&arguments=-AMainFlow%23Index")
APPLY_NEW_CARD_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                              key="APPLY_NEW_CARD_TIMEOUT",
                                              default=60))
APPLY_NEW_CARD_SERVICE_REQUEST_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                                          key="NEW_CARD_SERVICE_REQUEST_VERSION",
                                                          default="1.0"
                                                          )
APPLY_NEW_CARD_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                              key="APPLY_NEW_CARD_API_VERSION",
                                              default="1.0"
                                              )
APPLY_NEW_CARD_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT,
                                                     key="APPLY_NEW_CARD_SERVICE_REQUEST_ID",
                                                     default="CARDISSUANCE"
                                                     )
APPLY_NEW_CARD_API_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT,
                                                   key="APPLY_NEW_CARD_SERVICE_NAME",
                                                   default="NEWCARD"
                                                   )
# Apply for Chequebook API
BYPASS_APPLY_CHEQUEBOOK_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                                key="BYPASS_APPLY_CHEQUEBOOK_API",
                                                                default="False"))
APPLY_CHEQUEBOOK_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT,
                                             key="APPLY_CHEQUEBOOK_ENDPOINT",
                                             default="https://dev-digitalbankingapi.fmbch.com/Magicxpi/MgWebRequester.dll?appname=IFSWebServices_FA&prgname=HTTP&arguments=-AMainFlow%23Index")
APPLY_CHEQUEBOOK_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                key="APPLY_CHEQUEBOOK_TIMEOUT",
                                                default=60))
APPLY_CHEQUEBOOK_SERVICE_REQUEST_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                                            key="APPLY_CHEQUEBOOK_SERVICE_REQUEST_VERSION",
                                                            default="1.0"
                                                            )
APPLY_CHEQUEBOOK_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                                key="APPLY_CHEQUEBOOK_API_VERSION",
                                                default="1.0"
                                                )
APPLY_CHEQUEBOOK_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT,
                                                       key="APPLY_CHEQUEBOOK_SERVICE_REQUEST_ID",
                                                       default="doChequeBookRequest"
                                                       )
APPLY_CHEQUEBOOK_API_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT,
                                                     key="APPLY_CHEQUEBOOK_API_SERVICE_NAME",
                                                     default="doChequeBookRequest"
                                                     )
APPLY_CHEQUEBOOK_API_REMARKS = get_journey_conf(tenant=CURRENT_TENANT,
                                                key="APPLY_CHEQUEBOOK_API_REMARKS",
                                                default="COB Checkbook Request"
                                                )

# Dedup Check API
BYPASS_DEDUP_CHECK_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_DEDUP_CHECK_API",
                                                           default="False"))
DEDUP_CHECK_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT,
                                        key="DEDUP_CHECK_ENDPOINT")
DEDUP_CHECK_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                           key="DEDUP_CHECK_TIMEOUT",
                                           default=60))
DEDUP_CHECK_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                           key="DEDUP_CHECK_API_VERSION"
                                           )
DEDUP_CHECK_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT,
                                                  key="DEDUP_CHECK_SERVICE_REQUEST_ID",
                                                  )
DEDUP_CHECK_API_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT,
                                                key="DEDUP_CHECK_SERVICE_NAME"
                                                )

# Fetch Customer Details API
BYPASS_FETCH_CUSTOMER_DETAILS_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                                      key="BYPASS_FETCH_CUSTOMER_DETAILS_API",
                                                                      default="False"))
FETCH_CUSTOMER_DETAILS_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT,
                                                   key="FETCH_CUSTOMER_DETAILS_ENDPOINT")
FETCH_CUSTOMER_DETAILS_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                      key="FETCH_CUSTOMER_DETAILS_TIMEOUT",
                                                      default=60))
FETCH_CUSTOMER_DETAILS_SERVICE_REQUEST_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                                                  key="FETCH_CUSTOMER_DETAILS_SERVICE_REQUEST_VERSION"
                                                                  )
FETCH_CUSTOMER_DETAILS_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                                      key="FETCH_CUSTOMER_DETAILS_API_VERSION"
                                                      )
FETCH_CUSTOMER_DETAILS_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT,
                                                             key="FETCH_CUSTOMER_DETAILS_SERVICE_REQUEST_ID",
                                                             )
FETCH_CUSTOMER_DETAILS_API_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="FETCH_CUSTOMER_DETAILS_SERVICE_NAME",
                                                           )

# Get Account from CIF API
BYPASS_GET_ACCOUNTS_FROM_CIF_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                                     key="BYPASS_GET_ACCOUNTS_FROM_CIF_API",
                                                                     default="False"))
GET_ACCOUNTS_FROM_CIF_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT,
                                                  key="GET_ACCOUNTS_FROM_CIF_ENDPOINT")
GET_ACCOUNTS_FROM_CIF_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                     key="GET_ACCOUNTS_FROM_CIF_TIMEOUT",
                                                     default=60))
GET_ACCOUNTS_FROM_CIF_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                                     key="GET_ACCOUNTS_FROM_CIF_API_VERSION",
                                                     )
GET_ACCOUNTS_FROM_CIF_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT,
                                                            key="GET_ACCOUNTS_FROM_CIF_SERVICE_REQUEST_ID",
                                                            )
GET_ACCOUNTS_FROM_CIF_API_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT,
                                                          key="GET_ACCOUNTS_FROM_CIF_API_SERVICE_NAME",
                                                          )

# Get CIF from Mobile API
BYPASS_GET_CIF_FROM_MOBILE_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                                   key="BYPASS_GET_CIF_FROM_MOBILE_API",
                                                                   default="False"))
GET_CIF_FROM_MOBILE_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="GET_CIF_FROM_MOBILE_ENDPOINT")
GET_CIF_FROM_MOBILE_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                   key="GET_CIF_FROM_MOBILE_TIMEOUT",
                                                   default=60))
GET_CIF_FROM_MOBILE_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT,
                                                          key="GET_CIF_FROM_MOBILE_SERVICE_REQUEST_ID",
                                                          )
GET_CIF_FROM_MOBILE_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                                   key="GET_CIF_FROM_MOBILE_API_VERSION",
                                                   )
GET_CIF_FROM_MOBILE_API_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT,
                                                        key="GET_CIF_FROM_MOBILE_API_SERVICE_NAME",
                                                        )

# Get Relationship Manager API
BYPASS_GET_RELATIONSHIP_MANAGER_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                                        key="BYPASS_GET_RELATIONSHIP_MANAGER_API",
                                                                        default="False"))
GET_RELATIONSHIP_MANAGER_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT,
                                                     key="GET_RELATIONSHIP_MANAGER_ENDPOINT")
GET_RELATIONSHIP_MANAGER_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                        key="GET_RELATIONSHIP_MANAGER_TIMEOUT",
                                                        default=60))

# Get Staff ID API
BYPASS_GET_STAFF_ID_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                            key="BYPASS_GET_STAFF_ID_API",
                                                            default="False"))
GET_STAFF_ID_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="GET_STAFF_ID_ENDPOINT")
GET_STAFF_ID_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="GET_STAFF_ID_TIMEOUT", default=60))

# World Check API
BYPASS_WORLD_CHECK_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_WORLD_CHECK_API",
                                                           default="False"))
WORLD_CHECK_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="WORLD_CHECK_ENDPOINT")
WORLD_CHECK_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="WORLD_CHECK_TIMEOUT", default=60))
WORLD_CHECK_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT, key="WORLD_CHECK_API_VERSION")
WORLD_CHECK_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT, key="WORLD_CHECK_SERVICE_REQUEST_ID")
WORLD_CHECK_API_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT, key="WORLD_CHECK_SERVICE_NAME")
WORLD_CHECK_GROUP_ID = get_journey_conf(tenant=CURRENT_TENANT, key="WORLD_CHECK_GROUP_ID",
                                        default="5jb7mybcrxcc1gx9ind54412e")


# TPIN Check API
BYPASS_TPIN_CHECK_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_TPIN_CHECK_API",
                                                           default="False"))
TPIN_CHECK_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="TPIN_CHECK_ENDPOINT")
TPIN_CHECK_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="TPIN_CHECK_TIMEOUT", default=10))
TPIN_CHECK_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT, key="TPIN_CHECK_API_VERSION")
TPIN_CHECK_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT, key="TPIN_CHECK_SERVICE_REQUEST_ID")
TPIN_CHECK_API_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT, key="TPIN_CHECK_SERVICE_NAME", default="ZRA")
BILLER_ID = get_journey_conf(tenant=CURRENT_TENANT, key="BILLER_ID",
                                        default="ZRA")
TPIN_LOOKUP_TYPE = get_journey_conf(tenant=CURRENT_TENANT, key="TPIN_LOOKUP_TYPE",
                                        default="TPIN")

BYPASS_WORLD_CHECK_PICSUM_API = ast.literal_eval(
    get_journey_conf(tenant=CURRENT_TENANT, key="BYPASS_WORLD_CHECK_PICSUM", default="False"))

# SMS API
BYPASS_SMS_UTILITY_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_SMS_UTILITY_API",
                                                           default="False"))
SMS_UTILITY_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="SMS_UTILITY_ENDPOINT", default="http://172.16.42.43:10000/sendSMS")
SMS_UTILITY_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="SMS_UTILITY_TIMEOUT", default=60))
SMS_UTILITY_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT, key="SMS_UTILITY_API_VERSION")
SMS_UTILITY_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT,
                                                  key="SMS_UTILITY_SERVICE_REQUEST_ID",
                                                  default="sendSMS")
SMS_UTILITY_API_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT,
                                                key="SMS_UTILITY_SERVICE_NAME",
                                                default="sendSMS"
                                                )
SMS_MAX_RETRY = int(get_journey_conf(tenant=CURRENT_TENANT, key="SMS_MAX_RETRY", default=5))

# Secondary Account Creation API
BYPASS_SECONDARY_ACCOUNT_CREATION_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                                          key="BYPASS_SECONDARY_ACCOUNT_CREATION_API",
                                                                          default="False"))
SECONDARY_ACCOUNT_CREATION_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT,
                                                       key="SECONDARY_ACCOUNT_CREATION_ENDPOINT")
SECONDARY_ACCOUNT_CREATION_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                          key="SECONDARY_ACCOUNT_CREATION_TIMEOUT",
                                                          default=60))
SECONDARY_ACCOUNT_CREATION_SERVICE_REQUEST_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                                                      key="SECONDARY_ACCOUNT_CREATION_SERVICE_REQUEST_VERSION",
                                                                      )
SECONDARY_ACCOUNT_CREATION_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                                          key="SECONDARY_ACCOUNT_CREATION_API_VERSION",
                                                          )
SECONDARY_ACCOUNT_CREATION_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT,
                                                                 key="SECONDARY_ACCOUNT_CREATION_SERVICE_REQUEST_ID",
                                                                 )
SECONDARY_ACCOUNT_CREATION_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="SECONDARY_ACCOUNT_CREATION_SERVICE_NAME",
                                                           )

# Create Retail CIF API
BYPASS_CREATE_RETAIL_CIF_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                                 key="BYPASS_CREATE_RETAIL_CIF_API",
                                                                 default="False"))
CREATE_RETAIL_CIF_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT,
                                              key="CREATE_RETAIL_CIF_ENDPOINT")
CREATE_RETAIL_CIF_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                 key="CREATE_RETAIL_CIF_TIMEOUT",
                                                 default=60))
CREATE_RETAIL_CIF_SERVICE_REQUEST_VERSION = get_journey_conf(tenant=CURRENT_TENANT,
                                                             key="CREATE_RETAIL_CIF_SERVICE_REQUEST_VERSION"
                                                             )

CREATE_RETAIL_CIF_API_VERSION = get_journey_conf(tenant=CURRENT_TENANT, key="CREATE_RETAIL_CIF_API_VERSION"
                                                 )
CREATE_RETAIL_CIF_SERVICE_REQUEST_ID = get_journey_conf(tenant=CURRENT_TENANT,
                                                        key="CREATE_RETAIL_CIF_SERVICE_REQUEST_ID"
                                                        )
CREATE_RETAIL_CIF_SERVICE_NAME = get_journey_conf(tenant=CURRENT_TENANT, key="CREATE_RETAIL_CIF_SERVICE_NAME",
                                                  )

CELERY_TASK_TENANT = get_journey_conf(tenant=CURRENT_TENANT, key="CELERY_TASK_TENANT", default="bbmaster")

# API Settings

SERVICE_REQ_VERSION = get_journey_conf(tenant=CURRENT_TENANT, key="API_SERVICE_REQ_VERSION", default="1.0")
CHANNEL_ID = get_journey_conf(tenant=CURRENT_TENANT, key="CHANNEL_ID", default="COB")
COUNTRY_CODE = get_journey_conf(tenant=CURRENT_TENANT, key="COUNTRY_CODE", default="ZM")
HOST_COUNTRY = get_journey_conf(tenant=CURRENT_TENANT, key="HOST_COUNTRY", default="ZM")
TIME_STAMP = get_journey_conf(tenant=CURRENT_TENANT, key="TIME_STAMP", default="Africa/Maputo")
BANK_LOCATION = get_journey_conf(tenant=CURRENT_TENANT, key="BANK_LOCATION", default="Zambia")

BASE_HEADER = {
    "requestUUId": "ReqId_"
                   + str(int(datetime.now(pytz.timezone(TIME_STAMP)).timestamp() * 1000)),
    "serviceRequestVersion": SERVICE_REQ_VERSION,
    "channelId": CHANNEL_ID,
    "messageDateTime": datetime.now(pytz.timezone(TIME_STAMP)).strftime(
        "%Y-%m-%dT%H:%M:%S.%f"
    )[:-3],
    "countryCode": COUNTRY_CODE,
}

# DMS Settings
NUXEO_URL_1 = get_journey_conf(tenant=CURRENT_TENANT, key="NUXEO_URL_1")
NUXEO_URL_2 = get_journey_conf(tenant=CURRENT_TENANT, key="NUXEO_URL_2")
NUXEO_API_VERIFY = get_journey_conf(tenant=CURRENT_TENANT, key="NUXEO_API_VERIFY", default=False)
NUXEO_API_AUTHORIZATION_KEY = get_journey_conf(tenant=CURRENT_TENANT,
                                               key="NUXEO_API_AUTHORIZATION_KEY"
                                               )
API_HEADERS_NUXEO = {
    "Content-Type": "application/json",
    "Authorization": f"Basic {NUXEO_API_AUTHORIZATION_KEY}",
}

# DMS Batch Creation API

BYPASS_DMS_BATCH_CREATION_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                 key="BYPASS_DMS_BATCH_CREATION_API",
                                                 default="False"))
DMS_BATCH_CREATION_API_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                      key="DMS_BATCH_CREATION_API_TIMEOUT",
                                                      default=30))

# DMS Document Creation API
BYPASS_DMS_DOCUMENT_CREATION_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                    key="BYPASS_DMS_DOCUMENT_CREATION_API",
                                                    default="False"))
DMS_DOCUMENT_CREATION_API_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                         key="DMS_DOCUMENT_CREATION_API_TIMEOUT",
                                                         default=30))
# DMS File Upload API Name
BYPASS_DMS_FILE_UPLOAD_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                              key="BYPASS_DMS_FILE_UPLOAD_API",
                                              default="False"))
DMS_FILE_UPLOAD_API_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                   key="DMS_FILE_UPLOAD_API_TIMEOUT",
                                                   default=30))

# DMS Folder Creation API
BYPASS_DMS_FOLDER_CREATION_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                  key="BYPASS_DMS_FOLDER_CREATION_API",
                                                  default="False"))
DMS_FOLDER_CREATION_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT,
                                                   key="DMS_FOLDER_CREATION_TIMEOUT",
                                                   default=30))

BYPASS_DOWNLOAD_APPLICATION_PICSUM_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                                           key="BYPASS_DOWNLOAD_APPLICATION_PICSUM_API",
                                                                           default="False"))

HEAD_OFFICE_SOL = get_journey_conf(tenant=CURRENT_TENANT, key="HEAD_OFFICE_SOL")

#IPRS CHECK API
BYPASS_IPRS_CHECK_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                               key="BYPASS_IPRS_CHECK_API",
                                                           default="False"))
IPRS_CHECK_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="IPRS_CHECK_ENDPOINT")
IPRS_CHECK_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="IPRS_CHECK_TIMEOUT", default=60))

#create customer request api
BYPASS_CREATE_CUSTOMER_REQUEST = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_CREATE_CUSTOMER_REQUEST",
                                                           default="False"))
CREATE_CUSTOMER_REQUEST_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="CREATE_CUSTOMER_REQUEST_ENDPOINT")
CREATE_CUSTOMER_REQUEST_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="CREATE_CUSTOMER_REQUEST_TIMEOUT", default=60))

#KRA PIN CHECK API
BYPASS_KRA_PIN_CHECK_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_KRA_PIN_CHECK_API",
                                                           default="False"))
KRA_PIN_CHECK_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="KRA_PIN_CHECK_ENDPOINT")
KRA_PIN_CHECK_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="KRA_PIN_CHECK_TIMEOUT", default=60))

#CREATE AGREEMENT API
BYPASS_CREATE_AGREEMENT_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_CREATE_AGREEMENT_API",
                                                           default="False"))
CREATE_AGREEMENT_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="CREATE_AGREEMENT_ENDPOINT")
CREATE_AGREEMENT_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="CREATE_AGREEMENT_TIMEOUT", default=60))

#RETRIEVE AGREEMENT API
BYPASS_RETRIEVE_AGREEMENT_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_RETRIEVE_AGREEMENT_API",
                                                           default="False"))
RETRIEVE_AGREEMENT_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="RETRIEVE_AGREEMENT_ENDPOINT")
RETRIEVE_AGREEMENT_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="RETRIEVE_AGREEMENT_TIMEOUT", default=60))

#FINALIZE AGREEMENT API
BYPASS_FINALIZE_AGREEMENT_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_FINALIZE_AGREEMENT_API",
                                                           default="False"))
FINALIZE_AGREEMENT_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="FINALIZE_AGREEMENT_ENDPOINT")
FINALIZE_AGREEMENT_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="FINALIZE_AGREEMENT_TIMEOUT", default=60))

#channel id
CHANNEL_ID = get_journey_conf(tenant=CURRENT_TENANT, key="CHANNEL_ID", default="871269")

#passkey
PASSKEY = get_journey_conf(tenant=CURRENT_TENANT, key="PASSKEY", default="Dw9j+NxvPeg")

#Update Account Status API
BYPASS_UPDATE_ACCOUNT_STATUS_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_UPDATE_ACCOUNT_STATUS_API",
                                                           default="False"))
UPDATE_ACCOUNT_STATUS_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="UPDATE_ACCOUNT_STATUS_ENDPOINT")
UPDATE_ACCOUNT_STATUS_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="UPDATE_ACCOUNT_STATUS_TIMEOUT", default=60))

#clarify api
BYPASS_CLARIFY_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_CLARIFY_API",
                                                           default="False"))
CLARIFY_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="CLARIFY_ENDPOINT")
CLARIFY_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="CLARIFY_TIMEOUT", default=60))

#create account api
BYPASS_CREATE_ACCOUNT_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_CREATE_ACCOUNT_API",
                                                           default="False"))
CREATE_ACCOUNT_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="CREATE_ACCOUNT_ENDPOINT")
CREATE_ACCOUNT_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="CREATE_ACCOUNT_TIMEOUT", default=60))

# Cross DB Configuration
KYC_SCHEMA_1 = get_journey_conf(tenant=CURRENT_TENANT, key="KYC_SCHEMA_1", default="onboard_bbmaster")

#PROFITS FILE UPLOAD API
BYPASS_PROFITS_FILE_UPLOAD_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                               key="BYPASS_PROFITS_FILE_UPLOAD_API",
                                                           default="False"))
PROFITS_FILE_UPLOAD_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="PROFITS_FILE_UPLOAD_ENDPOINT")
PROFITS_FILE_UPLOAD_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="PROFITS_FILE_UPLOAD_TIMEOUT", default=60))

#STK push
BYPASS_STK_PUSH_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_STK_PUSH_API",
                                                           default="False"))
STK_PUSH_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="STK_PUSH_ENDPOINT")
STK_PUSH_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="STK_PUSH_TIMEOUT", default=60))
STK_PUSH_CALLBACK_URL = get_journey_conf(tenant=CURRENT_TENANT, key="STK_PUSH_CALLBACK_URL",default="https://darajauat.hfgroup.co.ke/Callback/AccountDeposit/DAO")


#NID Lookup API
BYPASS_NID_LOOKUP_API = ast.literal_eval(get_journey_conf(tenant=CURRENT_TENANT,
                                                           key="BYPASS_NID_LOOKUP_API",
                                                           default="True"))
NID_LOOKUP_ENDPOINT = get_journey_conf(tenant=CURRENT_TENANT, key="NID_LOOKUP_ENDPOINT")
NID_LOOKUP_TIMEOUT = int(get_journey_conf(tenant=CURRENT_TENANT, key="NID_LOOKUP_TIMEOUT", default=60))