from ...external_api.config.constants import SUCCESS, FAILED

SUCCESS_BYPASS_KRA_PIN_CHECK_API_RESPONSE = {"message": "Valid ID",
                                             "responseCode": "30000",
                                             "status": "OK",
                                             "pin": "A003562214F",
                                             "taxpayerName": "ITONG12 TEST STHER12"
                                             }

SUCCESS_BYPASS_KRA_PIN_CHECK_API = {"status": SUCCESS,
                                    "details": SUCCESS_BYPASS_KRA_PIN_CHECK_API_RESPONSE,
                                    "message": "KRA pin checked Successfully"
                                   }