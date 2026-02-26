def run():
    global slot_case_creation_request
    global slot_requestID
    global slot_email
    global slot_email_before_otp
    global slot_rmn_contry_code
    global channel_id
    global slot_case_creation_request
    global slot_case_creation_request_without_space
    global slot_case_creation_request
    global slot_hashed_request
    global slot_time
    global slot_token
    global slot_iban_selection
    global slot_case_creation_request
    global slot_hashed_request
    global slot_token
    global slot_case_creation_request
    global slot_user_cif
    global slot_case_creation_request
    global slot_case_creation_request_without_space
    global slot_hashed_request
    global slot_requestID
    global slot_user_cif
    global slot_iban_letter_acc_mapping
    global slot_iban_selection
    global slot_email
    global slot_rmn_contry_code
    from django.core.cache import cache
    from datetime import datetime
    import uuid
    import json
    import jpype
    
    slot_case_creation_request = {}
    
    
    
    
    time_stamp = datetime.today().strftime('%Y%m%d')
    slot_requestID = "DPA" + str(int(datetime.now().timestamp() * 1000))
    jwt = jpype.JClass("com.company.JWTCreation")
    secretKey = "DPA"
    privkey=get_from_url(DPA_JWT_PRIVATE_KEY,"key")
    slot_email = slot_email_before_otp
    slot_rmn_contry_code = channel_id
    
    
    
    additional_information = [
            {
                "infoName": "tvs_cif",
                "infoValue": slot_user_cif
            },
            
    ]
    
    if slot_iban_selection != "select_all":
        additional_information.append(
            {
                "infoName": "tvs_BankAccount",
                "infoValue": slot_iban_letter_acc_mapping[slot_iban_selection].get("acc_num")
            })
        additional_information.append(
            {
                "infoName": "tvs_bits1",
                "infoValue": "0"
            })
    else:
        additional_information.append(
            {
                "infoName": "tvs_bits1",
                "infoValue": "1"
            })
    
    slot_case_creation_request.update({
        "Data": {
            "customerInformation": {
                "cif": slot_user_cif,
                "customerSource": "1"
            },
            "contacts": {
                "preferredContactType": "MOBILE",
                "contact": [
                    {
                        "contactType": "MOBILE",
                        "mobileNumber": "+"+slot_rmn_contry_code,
                        "landlineNumber": "",
                        "faxNumber": "",
                        "email": slot_email
                    }
                ]
            },
            "requestInformation": {
                "transactionCode":1242,
                "priority": "1",
                "remarks" : "Creating case for Service Request",
                "metaData": {
                    "initiatingChannel": "WhatsApp",
                    "creationDate": "",
                    "createdBy": "",
                    "updatedDate": "",
                    "updatedBy": "",
                    "closedDate": "",
                    "closedBy": "",
                    "closureComments" : ""
                },
                "references": [
                    {
                        "referenceType": "",
                        "referenceNumber": ""
                    }
                ]
            },
        "additionalInformation":additional_information
        }
    })
    
    
    slot_case_creation_request = json.dumps(slot_case_creation_request,separators=(',', ':'))
    # slot_case_creation_request = slot_case_creation_request.replace("\n"," ")
    # slot_case_creation_request = slot_case_creation_request
    slot_case_creation_request_without_space = slot_case_creation_request
    # slot_case_creation_request = slot_case_creation_request.replace(" ", "")
    # slot_case_creation_request = slot_case_creation_request.replace("{slot_issued_to}",slot_issued_to.replace("_"," ").title())
    # slot_case_creation_request = slot_case_creation_request.replace("{slot_pickup_type}",slot_pickup_type.replace("_"," ").title())
    
    
    slot_hashed_request = str(jwt.calcHmacSha256(secretKey, slot_case_creation_request_without_space))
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
    
    
    print("slot_token ==>",slot_token)
    slot_case_creation_request = json.loads(slot_case_creation_request)
    print("slot_case_creation_request ==>",slot_case_creation_request)
