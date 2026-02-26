def run():
    global slot_requestID
    global slot_correlation_id
    global slot_applicationDate
    global slot_efr_application_id
    global slot_requestID
    global slot_rmn_contry_code
    global channel_id
    global slot_face_validate
    global slot_face_validate
    global slot_face_validate
    global slot_hashed_request
    global slot_time
    global slot_token
    global slot_link
    global slot_counter
    global slot_logo
    global slot_efr_retries_counter
    global slot_efr_max_retries
    global slot_efr_allow_retry
    global slot_hashed_request
    global slot_token
    global slot_face_validate
    global slot_transaction_id
    global slot_face_validate
    global slot_face_validate
    global slot_face_validate
    global slot_hashed_request
    global slot_requestID
    global slot_user_cif
    global slot_transaction_id
    global slot_NationId
    global slot_correlation_id
    global slot_efr_application_id
    global slot_applicationDate
    global slot_rmn_contry_code
    global slot_rmn_contry_code
    global slot_email
    global slot_transaction_id
    global slot_transaction_id
    global slot_transaction_id
    from cache import cache
    from datetime import datetime
    import uuid
    import json
    time_stamp = datetime.today().strftime('%Y%m%d')
    slot_requestID = "DPA" + str(int(datetime.now().timestamp() * 1000))
    jwt = jpype.JClass("com.company.JWTCreation")
    secretKey = "DPA"
    print(f'getting privkey from: {DPA_JWT_PRIVATE_KEY}')
    privkey=get_from_url(DPA_JWT_PRIVATE_KEY,"key")
    slot_correlation_id = slot_transaction_id[:8] + '-' + slot_transaction_id[8:12] + '-' + slot_transaction_id[12:16] + '-' + slot_transaction_id[16:20] + '-' + slot_transaction_id[20:]
    slot_applicationDate = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    slot_efr_application_id = slot_requestID
    # slot_rmn_contry_code = "971507704377"
    slot_rmn_contry_code = channel_id
    #slot_user_cif = "8611246"
    #slot_NationId = "784198718611246"
    #slot_rmn = "919304047517"
    #slot_email = "komal.singh@dibuat.ae"
    slot_face_validate = json.dumps({
      "Data": {
        "cif": slot_user_cif,
        "isExistingCustomer": "NO",
        "addresses": {
          "phoneNumberHome": {
            "dibPhoneNumberHome": "0XXXXXX"
          },
          "whatsAppNumber": {
            "dibWhatsAppNumber": slot_rmn_contry_code
          },
          "phoneNumberMobile": {
            "dibPhoneNumberMobile": slot_rmn_contry_code
          },
          "email": {
            "dibEmail": slot_email
          }
        },
        "journeyValidationType": "FACE-ONLY",
        "customInformation": {
          "fields": [
            {
              "fieldName": None,
              "fieldValue": None
            }
          ]
        },
        "userInformation": {
          "userAction": None,
          "userRole": {
            "userRoleDescription": None,
            "userRoleId": None
          },
          "user": {
            "userName": "X",
            "userId": "X"
          }
        },
        "registrantEIDANumber": {
          "dibRegistrantEIDANumber": slot_NationId
        },
        "eventInformation": {
          "eventDescription": "",
          "retrievalReferenceNumber": slot_correlation_id,
          "eventType": "HYBRID-JOURNEY"
        },
        "alertInformation": {
          "templateType": "",
          "sourceStageDescription": "PostSanctionDocument",
          "contactType": "EMAILSMS",
          "sourceStageCode": "PDOC",
          "templateId": "FullValidation",
          "applicationReferenceNumber": slot_efr_application_id,
          "applicationDate": slot_applicationDate
        }
      }
    })
    
    
    
    slot_hashed_request = str(jwt.calcHmacSha256(secretKey, slot_face_validate))
    
    """
    audience = "WWW"
    expirationTime = 5
    issuer = "EI"
    notBeforeMinutesInPast = 2
    channel = "WWW"
    subject = "JWTToken"
    """
    audience = AUDIENCE
    expirationTime = int(EFR_EXPIRATION_TIME)
    issuer = EFR_ISSUER
    notBeforeMinutesInPast = int(NOT_BEFORE_MINUTES_IN_PAST)
    channel = EFR_CHANNEL
    subject = SUBJECT
    
    print("slot_hashed_request ===>",slot_hashed_request)
    slot_time = datetime.now().strftime("%Y-%m-%dT%H:%M:%S.%f")
    
    #slot_token = str(jwt.CreateJWTToken(AUDIENCE, EFR_EXPIRATION_TIME, EFR_ISSUER , NOT_BEFORE_MINUTES_IN_PAST , slot_hashed_request, EFR_CHANNEL, slot_requestID, privkey))
    slot_token = str(jwt.CreateJWTToken(audience, expirationTime, issuer, notBeforeMinutesInPast, slot_hashed_request, channel, slot_requestID, privkey))
    slot_face_validate = json.loads(slot_face_validate)
    
    slot_link = ""
    slot_counter = 0
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/face_recognition_failed_new.png"
    
    print("slot_token ==>",slot_token)
    print("slot_face_validate ==>",slot_face_validate)
    slot_efr_retries_counter = 0
    slot_efr_max_retries = int(ENV_EFR_MAX_RETRIES)
    slot_efr_allow_retry = "yes"
    
