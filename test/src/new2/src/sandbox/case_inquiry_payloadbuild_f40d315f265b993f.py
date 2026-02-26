def run():
    global slot_case_inquiry_query_parameters
    global slot_URI_SR_inquiry
    global slot_requestID
    global slot_correlation_id
    global slot_rmn_contry_code
    global channel_id
    global slot_case_inquiry_payload
    global slot_hashed_request
    global slot_time
    global slot_token
    global slot_srs_type
    global slot_ref_number
    global slot_user_cif
    global slot_case_inquiry_query_parameters
    global slot_hashed_request
    global slot_transaction_id
    global slot_hashed_request
    global slot_requestID
    global slot_transaction_id
    global slot_transaction_id
    global slot_case_inquiry_query_parameters
    global slot_transaction_id
    global slot_transaction_id
    from cache import cache
    from datetime import datetime
    import uuid
    import json
    import jpype
    
    
    def dict_to_query_params(input_dict):
        from urllib.parse import urlencode
        """
        Convert a dictionary to a query parameters string.
    
        Args:
            input_dict (dict): The input dictionary to be converted.
    
        Returns:
            str: The query parameters string.
        """
        # Use urlencode to convert the dictionary into a query parameters string
        query_params = urlencode(input_dict)
        return query_params
    
    case_ref_no = ""
    if slot_srs_type == "reference_number":
        case_ref_no = slot_ref_number
    query_params = {
        "cif": slot_user_cif,
        "userMobile": "",
        "channelId": "",
        "noOfRequest": "",
        "caseNumber": case_ref_no,
    }
    slot_case_inquiry_query_parameters = dict_to_query_params(query_params)
    slot_URI_SR_inquiry = "/case-inquiry?" + slot_case_inquiry_query_parameters
    
    
    
    time_stamp = datetime.today().strftime("%Y%m%d")
    slot_requestID = "DPA" + str(int(datetime.now().timestamp() * 1000))
    jwt = jpype.JClass("com.company.JWTCreation")
    secretKey = "DPA"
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
    
    slot_rmn_contry_code = channel_id
    
    slot_case_inquiry_payload = ""
    slot_hashed_request = str(jwt.calcHmacSha256(secretKey, json.dumps(
        "/banking/product/v2/service-request/case-inquiry?"+slot_case_inquiry_query_parameters
    ).replace(" ", "")))
    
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
    
    
