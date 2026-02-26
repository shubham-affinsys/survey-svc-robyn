def run():
    global slot_deferment_finances
    global slot_financeInformation
    global slot_2409_request
    global slot_hashed_request
    global slot_time
    global slot_requestID
    global slot_token
    global slot_deferment_finances
    global slot_hashed_request
    global slot_requestID
    global slot_deferment_finances
    global slot_salary_account_number
    global slot_user_cif
    global slot_2409_request
    global slot_hashed_request
    global slot_token
    global slot_2409_request
    global slot_user_acc_dict
    global slot_user_acc_dict
    from cache import cache
    from datetime import datetime
    import uuid
    import json
    
    
    jwt = jpype.JClass("com.company.JWTCreation")
    secretKey = "DPA"
    logger.debug(f'getting privkey from: {DPA_JWT_PRIVATE_KEY}')
    privkey=get_from_url(DPA_JWT_PRIVATE_KEY,"key")
    
    
    
    slot_deferment_finances = []
    
    for finance in slot_financeInformation:
        slot_deferment_finances.append({
            "accountNumber":slot_salary_account_number,
            "customerSegment": "318" if "Auto" in slot_user_acc_dict[finance["contractReferenceNumber"]]["product_type"] else "320",
            "branchId":"1",
            "contractReferenceNumber": finance["contractReferenceNumber"],
            "valueDate":get_current_uae_date()[1].strftime("%Y%m%d"),
            "product":{
                "schemeType":"666" if "Auto" in slot_user_acc_dict[finance["contractReferenceNumber"]]["product_type"] else "703",
                "productDescription": ""
            },
            "installment":[{
                "nextPaymentDate": finance["installment"][0]["nextPaymentDate"].replace("-",""),
                "updatednextPaymentDate":""
            }]
        })
    
    
    slot_2409_request = {
        "Data":
        {
            "customerInformation":{
                "cif":slot_user_cif,
                "userId":"DPAUSER"
            },
            "financeInformation":slot_deferment_finances
        }
    
    }
    
    
    slot_hashed_request = str(jwt.calcHmacSha256(secretKey, json.dumps(slot_2409_request)))
    
    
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
    
    logger.debug(f"slot_hashed_request ===> {slot_hashed_request}")
    slot_time = datetime.now().strftime("%Y-%m-%dT%H:%M:%S.%f")
    slot_requestID = "DPA" + str(int(datetime.now().timestamp() * 1000))
    
    #slot_token = str(jwt.CreateJWTToken(AUDIENCE, EFR_EXPIRATION_TIME, EFR_ISSUER , NOT_BEFORE_MINUTES_IN_PAST , slot_hashed_request, EFR_CHANNEL, slot_requestID, privkey))
    slot_token = str(jwt.CreateJWTToken(audience, expirationTime, issuer, notBeforeMinutesInPast, slot_hashed_request, channel, slot_requestID, privkey))
    
    logger.debug(f"slot_token ==> {slot_token}")
    logger.debug(f"slot_emi_deferral_request ==> {slot_2409_request}")
