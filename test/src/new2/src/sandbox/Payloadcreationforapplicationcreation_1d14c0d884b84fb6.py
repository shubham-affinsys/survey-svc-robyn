def run():
    global slot_af_confirmation_request
    global slot_hashed_request
    global slot_time
    global slot_requestID
    global slot_token
    global slot_hashed_request
    global slot_token
    global slot_af_confirmation_request
    global slot_hashed_request
    global slot_requestID
    global slot_customerId
    global slot_FinnOneAPSID
    global slot_customerType
    global slot_facematch_review
    global slot_review_customerSegment
    global slot_branchId
    global slot_af_confirmation_request
    global slot_moiPlaceOfBirth
    global slot_moiDateOfBirth
    global slot_moiGenderCode
    global slot_moiNationalityCode
    global slot_moiMaritalCode
    global slot_accountType
    global slot_iban
    global slot_financeAmount
    global slot_bookingDate
    global slot_isIdentitySuccess
    global slot_salesCode
    global slot_promoCode
    global slot_loanPurpose
    global slot_agentEmailId
    global slot_tenor_selection
    global slot_review_fullName
    global slot_moiFullNameArabic
    global slot_moiMotherName
    global slot_moiFamilyBookNumber
    global slot_employerCode
    global slot_employerName
    global slot_doj
    global slot_rmn_contry_code
    global slot_email
    global slot_review_addressType
    global slot_moiStreetDescription
    global slot_moiPOBOX
    global slot_moiPOBOX
    global slot_moiCityCode
    global slot_moiAreaCode
    global slot_moiBuildingName
    global slot_vehicleType
    global slot_salary_payroll
    global slot_identityNumber
    global slot_identityCode
    global slot_eid_issueDate
    global slot_eid_expiryDate
    global slot_issuingCountry
    global slot_primaryIdentityName
    global slot_secondaryIdentityName
    global slot_moiPassportNumber
    global slot_identityCode
    global slot_passport_issueDate
    global slot_passport_expiryDate
    global slot_passport_issuingCountry
    global slot_primaryIdentityName
    global slot_secondaryIdentityName
    from cache import cache
    from datetime import datetime
    import uuid
    import json
    
    print("wihtin af application creation..")
    
    jwt = jpype.JClass("com.company.JWTCreation")
    secretKey = "DPA"
    print(f'getting privkey from: {DPA_JWT_PRIVATE_KEY}')
    privkey=get_from_url(DPA_JWT_PRIVATE_KEY,"key")
    
    
    
    slot_af_confirmation_request = {
    "Data": {
        "customerInformation": {
        "customerId": slot_customerId,
        "applicationId": slot_FinnOneAPSID,
        "customerType": slot_customerType,
        "efrValidation": slot_facematch_review,
        "customerSegment": slot_review_customerSegment,
        "branchId": slot_branchId,
        "individual": {
            "name": [
            {
                "fullName": slot_review_fullName,
                "fullNameArabic": slot_moiFullNameArabic,
                "motherName": slot_moiMotherName,
                "familyBookNumber": slot_moiFamilyBookNumber
            }
            ],
            "employments": [
            {
                "employerCode": slot_employerCode,
                "employerName": slot_employerName,
                "dateOfJoining": slot_doj,
                "salaryInformation": {
                "monthlySalary": slot_salary_payroll
                }
            }
            ],
            "identities": {
            "preferredIdentityType": "NATIONALID",
            "isIdentitySuccess": slot_isIdentitySuccess,
            "identityInformation": [
                {
                "identityType": "NATIONALID",
                "identityNumber": slot_identityNumber,
                "identityCode": slot_identityCode,
                "issueDate": slot_eid_issueDate,
                "expiryDate": slot_eid_expiryDate,
                "issuingCountry": slot_issuingCountry,
                "primaryIdentityName": slot_primaryIdentityName,
                "secondaryIdentityName": slot_secondaryIdentityName
                },
                {
                "identityType": "PASSPORT",
                "identityNumber": slot_moiPassportNumber,
                "identityCode": slot_identityCode,
                "issueDate": slot_passport_issueDate,
                "expiryDate": slot_passport_expiryDate,
                "issuingCountry": slot_passport_issuingCountry,
                "primaryIdentityName": slot_primaryIdentityName,
                "secondaryIdentityName": slot_secondaryIdentityName
                }
            ]
            }
        },
        "contact": {
            "preferredContactType": "MOBILE",
            "contactInformation": [
            {
                "contactType": "MOBILE",
                "isContactEnabled": True,
                "primaryContactValue": slot_rmn_contry_code,
                "secondaryContactValue": ""
            },
            {
                "contactType": "EMAIL",
                "isContactEnabled": True,
                "primaryContactValue": slot_email,
                "secondaryContactValue": ""
            }
            ]
        },
        "addresses": {
            "preferredAddressType": "CURRES",
            "addressInformation": [
            {
                "addressType": slot_review_addressType,
                "address1": "",
                "address2": "",
                "address3": "",
                "address4": "",
                "street": slot_moiStreetDescription,
                "postalCode": slot_moiPOBOX,
                "poBoxNo": slot_moiPOBOX,
                "city": slot_moiCityCode,
                "state": "",
                "country": "1",
                "location": slot_moiAreaCode,
                "isMailingAddress": True,
                "buildingName": slot_moiBuildingName
            }
            ]
        },
        "personal": {
            "placeOfBirth": slot_moiPlaceOfBirth,
            "dateOfBirth": slot_moiDateOfBirth,
            "yrsInCity": " ",
            "monthsInCity": " ",
            "gender": slot_moiGenderCode,
            "nationality": slot_moiNationalityCode,
            "maritalStatus": slot_moiMaritalCode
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
            "assetInformation": {
            "salesCode": slot_salesCode,
            "promoCode": slot_promoCode,
            "loanPurpose": slot_loanPurpose,
            "agentEmailId": slot_agentEmailId,
            "vehicleDetails": {
                "vehicleType": slot_vehicleType
            }
            },
            "tenor": {
            "tenorInMonths": slot_tenor_selection
            }
        }
        ]
    }
    }
    
    
    slot_hashed_request = str(jwt.calcHmacSha256(secretKey, json.dumps(slot_af_confirmation_request)))
    
    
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
    print("slot_af_confirmation_request ==>",slot_af_confirmation_request)
