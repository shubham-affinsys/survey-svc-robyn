def run():
    global slot_case_creation_request
    global slot_issued_to_updated
    global slot_additionalInformation
    global slot_requestID
    global slot_correlation_id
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
    global slot_link
    global slot_counter
    global slot_payment_mode_api
    global slot_payment_mode_api
    global slot_issued_to
    global slot_ll_transaction_code
    global slot_case_creation_request
    global slot_hashed_request
    global slot_token
    global slot_case_creation_request
    global slot_clr_acc_abort
    global slot_clr_account
    global slot_issued_to_updated
    global slot_payment_mode_api
    global slot_pickup_type_API
    global slot_liablity_letter_charge
    global slot_org_type
    global slot_ll_transaction_code
    global slot_ll_transaction_code
    global slot_transaction_id
    global slot_case_creation_request
    global slot_case_creation_request_without_space
    global slot_hashed_request
    global slot_requestID
    global slot_case_creation_request
    global slot_additionalInformation
    global slot_additionalInformation
    global slot_additionalInformation
    global slot_additionalInformation
    global slot_acc_num
    global slot_issued_to
    global slot_transaction_id
    global slot_user_cif
    global slot_ll_transaction_code
    global slot_org_type
    global slot_transaction_id
    global slot_email
    global slot_rmn_contry_code
    global slot_selected_bank
    global slot_transaction_id
    global slot_ll_solution_hub
    global slot_transaction_id
    global slot_reason_letter
    from cache import cache
    from datetime import datetime
    import uuid
    import json
    import jpype
    
    slot_case_creation_request = {}
    if slot_clr_acc_abort != "no_accounts_found" and slot_clr_account != "cash":
        slot_payment_mode_api = "Account Debit"
        slot_case_creation_request.update(
            {
                "accountInformation": {"accountNumber": slot_acc_num},
            }
        )
    
    else:
        slot_payment_mode_api = "Cash"
    
    
    slot_issued_to_updated = slot_issued_to.replace("_", " ").title()
    slot_additionalInformation = [
        {
            "infoName": "tvs_ATMCDMID",
            "infoValue": f"{slot_reason_letter.replace('_',' ').title().replace('~',' ')}",
        },
        {"infoName": "tvs_AddressedTo", "infoValue": slot_issued_to_updated},
        {
            "infoName": "tvs_VehicleBrandname",
            "infoValue": slot_payment_mode_api,
        },
        {
            "infoName": "tvs_DealerCodeinFinnone",
            "infoValue": slot_pickup_type_API,
        },
        {"infoName": "tvs_curr1", "infoValue": slot_liablity_letter_charge},
    ]
    
    if slot_issued_to == "financial_institutions":
        slot_additionalInformation.append(
            {
                "infoName": "tvs_text3",
                "infoValue": " ".join(
                    [i if i.isupper() else i.title() for i in slot_selected_bank.split("_")]
                ),
            }
        )
        slot_additionalInformation.append(
            {
                "infoName": "tvs_iscasevalidinvalidnew",
                "infoValue": f"{slot_ll_solution_hub.replace('_',' ').title()}",
            }
        )
    
        slot_ll_transaction_code = "1243"
    else:
        if slot_org_type == "others":
            slot_ll_transaction_code = "1238"
        else:
            slot_ll_transaction_code = "1148"
        slot_additionalInformation.append(
            {"infoName": "tvs_MurabahaCrCard", "infoValue": slot_org_type.title()},
        )
    
    time_stamp = datetime.today().strftime("%Y%m%d")
    slot_requestID = "DPA" + str(int(datetime.now().timestamp() * 1000))
    jwt = jpype.JClass("com.company.JWTCreation")
    secretKey = "DPA"
    print(f"getting privkey from: {DPA_JWT_PRIVATE_KEY}")
    privkey = get_from_url(DPA_JWT_PRIVATE_KEY, "key")
    slot_correlation_id = (
        slot_transaction_id[:8]
        + "-"
        + slot_transaction_id[8:12]
        + "-"
        + slot_transaction_id[12:16]
        + "-"
        + slot_transaction_id[16:20]
        + "-"
        + slot_transaction_id[20:]
    )
    
    slot_email = slot_email_before_otp
    slot_rmn_contry_code = channel_id
    slot_case_creation_request.update(
        {
            "Data": {
                "customerInformation": {"cif": slot_user_cif, "customerSource": "1"},
                "contacts": {
                    "preferredContactType": "MOBILE",
                    "contact": [
                        {
                            "contactType": "MOBILE",
                            "mobileNumber": "+" + slot_rmn_contry_code,
                            "landlineNumber": "",
                            "faxNumber": "",
                            "email": slot_email,
                        }
                    ],
                },
                "requestInformation": {
                    "transactionCode": slot_ll_transaction_code,
                    "priority": "1",
                    "remarks": "Creating case for Service Request",
                    "metaData": {
                        "initiatingChannel": "WhatsApp",
                        "creationDate": "",
                        "createdBy": "",
                        "updatedDate": "",
                        "updatedBy": "",
                        "closedDate": "",
                        "closedBy": "",
                        "closureComments": "",
                    },
                    "references": [{"referenceType": "", "referenceNumber": ""}],
                },
                "additionalInformation": slot_additionalInformation,
            }
        }
    )
    slot_case_creation_request = json.dumps(
        slot_case_creation_request, separators=(",", ":")
    )
    # slot_case_creation_request = slot_case_creation_request.replace("\n"," ")
    # slot_case_creation_request = slot_case_creation_request
    slot_case_creation_request_without_space = slot_case_creation_request
    # slot_case_creation_request = slot_case_creation_request.replace(" ", "")
    # slot_case_creation_request = slot_case_creation_request.replace("{slot_issued_to}",slot_issued_to.replace("_"," ").title())
    # slot_case_creation_request = slot_case_creation_request.replace("{slot_pickup_type}",slot_pickup_type.replace("_"," ").title())
    
    
    slot_hashed_request = str(
        jwt.calcHmacSha256(secretKey, slot_case_creation_request_without_space)
    )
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
    
    print("slot_hashed_request ===>", slot_hashed_request)
    slot_time = datetime.now().strftime("%Y-%m-%dT%H:%M:%S.%f")
    
    # slot_token = str(jwt.CreateJWTToken(AUDIENCE, EFR_EXPIRATION_TIME, EFR_ISSUER , NOT_BEFORE_MINUTES_IN_PAST , slot_hashed_request, EFR_CHANNEL, slot_requestID, privkey))
    slot_token = str(
        jwt.CreateJWTToken(
            audience,
            expirationTime,
            issuer,
            notBeforeMinutesInPast,
            slot_hashed_request,
            channel,
            slot_requestID,
            privkey,
        )
    )
    
    slot_link = ""
    slot_counter = 0
    
    print("slot_token ==>", slot_token)
    slot_case_creation_request = json.loads(slot_case_creation_request)
    print("slot_case_creation_request ==>", slot_case_creation_request)
    
