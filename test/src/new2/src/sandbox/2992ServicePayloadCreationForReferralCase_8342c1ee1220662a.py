def run():
    global slot_2992_request
    global slot_hashed_request
    global slot_time
    global slot_requestID
    global slot_token
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_hashed_request
    global slot_token
    global slot_2992_request
    global slot_rmn
    global slot_hashed_request
    global slot_requestID
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_user_cif
    global slot_FinnOneAPSID
    global slot_review_customerSegment
    global slot_2992_request
    global slot_place_of_birth
    global slot_user_moi_nationality
    global slot_financeAmount
    global slot_bookingDate
    global slot_fetch_productCode
    global slot_fetch_F1ProductCode
    global slot_customer_scheme
    global slot_agentEmailId
    global slot_tenor_selection
    global slot_review_fullName
    global slot_rmn_contry_code
    global slot_rmn
    global slot_email
    from cache import cache
    from datetime import datetime
    import uuid
    import json
    
    
    jwt = jpype.JClass("com.company.JWTCreation")
    secretKey = "DPA"
    print(f'getting privkey from: {DPA_JWT_PRIVATE_KEY}')
    privkey=get_from_url(DPA_JWT_PRIVATE_KEY,"key")
    
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    if slot_rmn[:3] == "971":
        slot_rmn = "0" + slot_rmn[3:]
    if slot_rmn.startswith("+91") or slot_rmn[:3] == "91":
        slot_rmn = "" + slot_rmn[3:]
    
    slot_2992_request = {
        "Data": {
            "customerInformation": {
                "customerId": slot_user_cif,
                "applicationId": slot_FinnOneAPSID,
                "efrValidation": "",
                "customerType": "I",
                "customerSegment": slot_review_customerSegment,
                "branchId": "1",
                "individual": {
                    "name": [
                        {
                            "fullName": slot_review_fullName,
                            "languageType": "ENGLISH",
                            "titlePrefix": "",
                            "firstName": "",
                            "middleName": "",
                            "lastName": "",
                            "legalName": "",
                            "nickName": "",
                            "shortName": "",
                            "guardianName": "",
                            "familyName": ""
                        }
                    ]
                    
                },
                "contact": {
                    "preferredContactType": "MOBILE",
                    "contactInformation": [
                        {
                            "contactType": "MOBILE",
                            "isContactEnabled": True,
                            "primaryContactValue": slot_rmn_contry_code,
                            "secondaryContactValue": slot_rmn,
                            "extension": " "
                        },
                        {
                            "contactType": "EMAIL",
                            "isContactEnabled": True,
                            "primaryContactValue": slot_email,
                            "secondaryContactValue": ""
                        }
                    ]
                },
                "personal": {
                    "placeOfBirth": slot_place_of_birth,
                    "dateOfBirth": "",
                    "yrsInCity": "",
                    "monthsInCity": "",
                    "gender": "",
                    "nationality": slot_user_moi_nationality,
                    "maritalStatus": ""
                }
            },
            "financeInformation": [
                {
                    "financeAmount": slot_financeAmount,
                    "bookingDate": slot_bookingDate,
                    "product": {
                        "productCode": slot_fetch_productCode,
                        "F1ProductCode": slot_fetch_F1ProductCode,
                        "schemeType": slot_customer_scheme
                    },
                    "assetInformation": {
                        "agentEmailId": slot_agentEmailId
                    },
                "tenor": {
                        "tenorInMonths": slot_tenor_selection
                    }
                }
            ],
            "stageInformation": {
                "stage": "DDE",
                "stageInput": "DOC_UPLOAD_COMPLETED",
                "stageRemarks": "InProgress",
                "additionalRequestField16": "",
                "additionalRequestField17": ""
            },
            "transactionDetails": [
                {
                    "transactionReferenceIdentifier": "",
                    "transactionReferenceStatus": ""
                }
            ]
        }
    }
    
    
    
    # slot_2992_request = slot_2992_request.replace("\n"," ")
    # slot_2992_request = slot_2992_request.replace(" ", "")
    
    slot_hashed_request = str(jwt.calcHmacSha256(secretKey, json.dumps(slot_2992_request)))
    
    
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
    slot_requestID = "DPA" + str(int(datetime.now().timestamp() * 1000))
    
    #slot_token = str(jwt.CreateJWTToken(AUDIENCE, EFR_EXPIRATION_TIME, EFR_ISSUER , NOT_BEFORE_MINUTES_IN_PAST , slot_hashed_request, EFR_CHANNEL, slot_requestID, privkey))
    slot_token = str(jwt.CreateJWTToken(audience, expirationTime, issuer, notBeforeMinutesInPast, slot_hashed_request, channel, slot_requestID, privkey))
    
    print("slot_token ==>",slot_token)
    print("slot_2992_request ==>",slot_2992_request)
