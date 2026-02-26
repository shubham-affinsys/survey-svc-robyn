from ..config.constants import SUCCESS

SUCCESS_BYPASS_CLARIFY_API_NAME_RESPONSE = {
    "total": "0",
    "maxScore": "0.000",
    "matchedRecords": [ 
        {
            "id": None,
            "score": None,
            "listName": None,
            "fields": None
        }
    ]
}

SUCCESS_BYPASS_CLARIFY_NAME_API = {"status": SUCCESS,
                                  "details": SUCCESS_BYPASS_CLARIFY_API_NAME_RESPONSE}


CLARIFY_NAME_NO_RECORD_FOUND={
    "total": "0",
    "maxScore": "0.000",
    "matchedRecords": [ 
        {
            "id": None,
            "score": None,
            "listName": None,
            "fields": None
        }
    ]
}