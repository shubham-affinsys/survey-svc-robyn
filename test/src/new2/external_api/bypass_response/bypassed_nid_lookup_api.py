SUCCESS_BYPASS_ETB_NID_LOOKUP_API_RESPONSE = {
    "id": 1640281661,
    "custId": 1164551,
    "firstName": "ANTHONY",
    "middleName": None,
    "lastName": "MUNYI",
    "dob": 263433600000,
    "email": "TONNYMUNYI@GMAIL.COOM",
    "gender": "M",
    "nationalId": "22438724",
    "phoneNumber": "254721915586",
    "otherPhoneNumbers": None,
    "openDate": 1684886400000,
    "lastUpdatedDate": -62135769600000,
    "branch": "WESTLANDS BRANCH",
    "type": "1",
    "status": "1",
    "segment": "MASS",
    "dateCreated": 1747540494759,
    "cDigit": "9",
    "cdigit": "9"
}
SUCCESS_BYPASS_NTB_NID_LOOKUP_API_RESPONSE = {
    "code": 400,
    "description": "Customer not found"
}

SUCCESS_BYPASS_NTB_NID_LOOKUP_CHECK_API = {"status": "failed",
                                            "message": "Customer Details Not Found"
                                  }
                                  
SUCCESS_BYPASS_ETB_NID_LOOKUP_CHECK_API = {"status": "Success",
                                           "details": SUCCESS_BYPASS_ETB_NID_LOOKUP_API_RESPONSE,
                                            "message": "NID Lookup API Success & Customer Found"
                                  }


DEDUP_NO_RECORD_FOUND = None