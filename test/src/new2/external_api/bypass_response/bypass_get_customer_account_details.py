SUCCESS_GET_CUSTOMER_ACCOUNT_DETAILS_CHECK_API = {
    "data": {"customer_name": "Ashok", "cif": "153456465", "branch_code": "4654564",
             "account_number": [{"label": "546466123", "value": "546466123"},
                                {"label": "123123123", "value": "123123123"}], "account_details": [
            {
                "account_name": 'aaaa',
                "account_number": 546466
            },
            {
                "account_name": 'bbbbb',
                "account_number": 487897
            }
        ]}}

SUCCESS_BYPASS_GET_CUSTOMER_ACCOUNT_DETAILS_CHECK_API = {"status": "success",
                                                         "details": SUCCESS_GET_CUSTOMER_ACCOUNT_DETAILS_CHECK_API,
                                                         "message": "Customer Details Fetched Successfully"
                                                         }
