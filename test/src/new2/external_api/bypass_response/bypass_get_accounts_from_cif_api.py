SUCCESS_BYPASS_GET_ACCOUNTS_FROM_CIF_API_RESPONSE = {
    "data": {
        "customerId": "C0007017",
        "savingsAcctCount": "",
        "overdraftAcctCount": "",
        "currentAcctCount": "",
        "depositsAcctCount": "",
        "loanAcctCount": "",
        "accounts": [
            {
                "accountId": "0002703022680",
                "accountName": "NORTHWARD HO (PTY) LTD",
                "acctCurrencyCode": "USD",
                "branchId": "008",
                "branchDesc": "MAUN BRANCH",
                "productType": "ODA",
                "productCode": "ODFCY"
            },
            {
                "customer_id": "1234",
                "acc_num": "0002703022681",
                "prod_type": "ODA",
                "acc_name": "NORTHWARDHO(PTY)LTD-1",
                "branch_id": "008-1",
                "branch_desc": "MAUNBRANCH-1",
                "account_currency_code": "USD-1"
            }
        ]

    },
    "status": {
        "isSuccess": True,
        "message": "SUCCESS",
        "errorCode": "000"
    }
}

BYPASSED_ACCOUNTS = {
    "022680": {
        "customer_id": "1234",
        "acc_num": "0002703022680",
        "prod_type": "ODA",
        "acc_name": "NORTHWARDHO(PTY)LTD",
        "branch_id": "008",
        "branch_desc": "MAUNBRANCH",
        "account_currency_code": "USD"
    },
    "022681": {
        "customer_id": "1234",
        "acc_num": "0002703022681",
        "prod_type": "ODA",
        "acc_name": "NORTHWARDHO(PTY)LTD-1",
        "branch_id": "008-1",
        "branch_desc": "MAUNBRANCH-1",
        "account_currency_code": "USD-1"
    }
}
SUCCESS_BYPASS_GET_ACCOUNTS_FROM_CIF_API = {"status": "success",
                                            "details": SUCCESS_BYPASS_GET_ACCOUNTS_FROM_CIF_API_RESPONSE,
                                            "cust_accounts": BYPASSED_ACCOUNTS
                                            }
