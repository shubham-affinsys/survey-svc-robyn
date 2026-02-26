def run():
    global slot_UPDATE_APPLICATION_CALLED_FOR
    global slot_2992_request
    global slot_hashed_request
    global slot_time
    global slot_requestID
    global slot_token
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_hashed_request
    global slot_token
    global slot_2992_request
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_uae_building_name
    global slot_uae_street
    global slot_uae_city
    global slot_user_nationality
    global slot_customer_type_core
    global slot_hashed_request
    global slot_requestID
    global slot_rmn
    global slot_rmn
    global slot_rmn
    global slot_home_building_name
    global slot_home_street
    global slot_home_address_emirate
    global slot_home_country
    global slot_user_cif
    global slot_FinnOneAPSID
    global slot_review_customerSegment
    global slot_pep_flag
    global slot_pep_details
    global slot_2992_request
    global slot_place_of_birth
    global slot_user_moi_nationality
    global slot_accountType
    global slot_iban
    global slot_financeAmount
    global slot_bookingDate
    global slot_fetch_productCode
    global slot_fetch_F1ProductCode
    global slot_customer_scheme
    global slot_salesCode
    global slot_promoCode
    global slot_loanPurpose
    global slot_agentEmailId
    global slot_tenor_selection
    global slot_review_fullName
    global slot_employerCode
    global slot_employerName
    global slot_user_occupation
    global slot_rmn_contry_code
    global slot_rmn
    global slot_email
    global slot_type_of_vehicle
    global slot_selected_vehicle_make
    global slot_selected_vehicle_year
    global slot_traffice_file_number
    global slot_reg_emirate
    global slot_tp_registration_name
    global slot_tp_registration
    global slot_entered_vehicle_value
    global slot_entered_finance_value
    global slot_selected_vehicle_model
    global slot_selected_vehicle_model
    global slot_selected_vehicle_make
    from cache import cache
    from datetime import datetime
    import uuid
    import json
    slot_UPDATE_APPLICATION_CALLED_FOR = "Documents Upload"
    jwt = jpype.JClass("com.company.JWTCreation")
    secretKey = "DPA"
    print(f'getting privkey from: {DPA_JWT_PRIVATE_KEY}')
    privkey=get_from_url(DPA_JWT_PRIVATE_KEY,"key")
    if "+971" in slot_rmn:
        slot_rmn = slot_rmn.replace("+971","0")
    if slot_rmn[:3] == "971":
        slot_rmn = "0" + slot_rmn[3:]
    
    if "+91" in slot_rmn:
        slot_rmn = slot_rmn.replace("+91","")
    if slot_rmn[:2] == "91":
        slot_rmn = slot_rmn[2:]
    
    
    addressInformation = [
        {
            "addressType": "CURRES",
            "address1": slot_uae_building_name,
            "address2": slot_uae_street,
            "address3": "",
            "address4": "",
            "postalCode": "",
            "poBoxNo": "",
            "city": slot_uae_city,
            "state": "",
            "country": "1",
            "isMailingAddress": True
        }
    ]
    if slot_user_nationality != "AE" and slot_customer_type_core != "etb":
        addressInformation.append(
            {
            "addressType": "HOME",
            "address1": slot_home_building_name,
            "address2": slot_home_street,
            "address3": "",
            "address4": "",
            "postalCode": "",
            "poBoxNo": "",
            "city": slot_home_address_emirate,
            "state": "",
            "country": slot_home_country,
            "isMailingAddress": True
        })
    
    
    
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
                    ],
                    "employments": [
                        {
                            "employerCode": slot_employerCode,
                            "employerName": slot_employerName,
                            "occupations": slot_user_occupation
                        }
                    ],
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
                "address": {
                    "preferredAddressType": "CURRES",
                    "addressInformation": addressInformation
                },
                "personal": {
                    "placeOfBirth": slot_place_of_birth,
                    "dateOfBirth": " ",
                    "yrsInCity": " ",
                    "monthsInCity": " ",
                    "gender": "",
                    "nationality": slot_user_moi_nationality,
                    "maritalStatus": ""
                }
            },
        
        "accountInformation": [
            {
                "accountType": slot_accountType,
                "iban": slot_iban
            }
        ],
        "financeInformation": [
            {
                "financeAmount": slot_financeAmount,
                "bookingDate": slot_bookingDate,
                "requestedFrequency": "",
                "modeOfDownPayment": "",
                "feesCollectionByCash": "",
                "effectiveRate": "",
                "flatRate": "",
                "debitAccountNo": "",
                "approvedBy": "",
                "product": {
                    "productCode": slot_fetch_productCode,
                    "F1ProductCode": slot_fetch_F1ProductCode,
                    "schemeType": slot_customer_scheme
                },
                "agencyDetails": {
                    "agencyCode": "2",
                    "agencyName": "",
                    "agencyLocation": "2",
                    "agencyContactNo": "",
                    "agentSalesStaffName": "",
                    "agencyBranch": ""
                },
                "assetInformation": {
                    "salesCode": slot_salesCode,
                    "promoCode": slot_promoCode,
                    "loanPurpose": slot_loanPurpose,
                    "agentEmailId": slot_agentEmailId,
                    "vehicleDetails": {
                        "vehicleType": slot_type_of_vehicle,
                        "vehicleCategory": "10",
                        "vehicleDescription": slot_selected_vehicle_make + " " + slot_selected_vehicle_model,
                        "vehicleMake": slot_selected_vehicle_make,
                        "yearModel": slot_selected_vehicle_year,
                        "engineNumber": "",
                        "chassisNumber": "",
                        "color": "",
                        "noOfCylinders": "",
                        "class": "",
                        "registrationNumber": "",
                        "trafficFileNo": slot_traffice_file_number,
                        "registrationEmirate": slot_reg_emirate,
                        "registrationType": "PR",
                        "registrationName": slot_tp_registration_name,
                        "thirdPartyRegistration": slot_tp_registration,
                        "thirdPartyRelation": self_tp_relationship,
                        "vehicleValue": slot_entered_vehicle_value,
                        "downPayment": slot_entered_finance_value,
                        "chargeType": "",
                        "subModel": slot_selected_vehicle_model
                    }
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
            "additionalRequestField16": slot_pep_flag,
            "additionalRequestField17": slot_pep_details
        }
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
