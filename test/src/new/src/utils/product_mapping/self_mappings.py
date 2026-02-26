SELF_PRODUCTS_MAPPINGS = [
    {
        "tenant": "bbmaster",
        "product_key": "SL001",
        "product_name": "Retail Loan Application",
        "product_icon_path": "https://devdao.hfgroup.co.ke/images/static/crossover-savings-account.jpg",
        "product_channel": "Self",
        "scheme_description": {
            "description": "At HFC we realize that everyone has dreams. Whatever it is, you will need a savings plan in order to achieve these dreams. The Crossover Savings Account is a savings account that helps you on this journey.",
            "features": [
                "Competitive interest paid on your savings",
                "No ledger fees / Charges on the account",
                "Easy pre-qualification when applying for a mortgage loan or a cash cover facility",
                "Unlimited credit from cash deposit, Mpesa, funds transfer and standing orders"
            ]
        },
        "documents_required": [
            {
                "label": "Signature",
                "icon": "https://devdao.hfgroup.co.ke/images/icons/sign.png"
            },
            {
                "label": "National ID",
                "icon": "https://devdao.hfgroup.co.ke/images/icons/card.png"
            }
        ],
        "key_fact_path": "",
        "product_metadata": {
            "applicable_gender": "For All",
            "scheme_code": "31715",
            "scheme_type": "SAVINGS",
            "gl_subhead_code": "",
            "customer_nationality": "KENYAN RESIDENTS",
            "account_currency": "KES",
            "annual_income": "NA",
            "account_type": "Retail",
            "retail_account_category": "SAVINGS",
            "retail_account_type": "Single",
            "modes": {
                "amend": "retail_loan_amend",
                "add": "retail_loan_amend",
                "all": "retail_loan_all",
                "exception": "ntb_exception_queue",
                "verify": "retail_loan_verify",
                "review": "ntb_review_queue",
                "remediate": "ntb_remediate_queue",
                "rbo_reviewer": "ntb_rbo_reviewer_queue",
                "rbo_checker": "ntb_rbo_checker_queue",
                "governance": "ntb_governance_queue",
            },
            "product_category": "ntb"
        }
    },
    {
        "tenant": "bbmaster",
        "product_key": "SL002",
        "product_name": "Corporate Loan Application",
        "product_icon_path": "https://devdao.hfgroup.co.ke/images/static/crossover-savings-account.jpg",
        "product_channel": "Self",
        "scheme_description": {
            "description": "At HFC we realize that everyone has dreams. Whatever it is, you will need a savings plan in order to achieve these dreams. The Crossover Savings Account is a savings account that helps you on this journey.",
            "features": [
                "Competitive interest paid on your savings",
                "No ledger fees / Charges on the account",
                "Easy pre-qualification when applying for a mortgage loan or a cash cover facility",
                "Unlimited credit from cash deposit, Mpesa, funds transfer and standing orders"
            ]
        },
        "documents_required": [
            {
                "label": "Signature",
                "icon": "https://devdao.hfgroup.co.ke/images/icons/sign.png"
            },
            {
                "label": "National ID",
                "icon": "https://devdao.hfgroup.co.ke/images/icons/card.png"
            }
        ],
        "key_fact_path": "",
        "product_metadata": {
            "applicable_gender": "For All",
            "scheme_code": "31715",
            "scheme_type": "SAVINGS",
            "gl_subhead_code": "",
            "customer_nationality": "KENYAN RESIDENTS",
            "account_currency": "KES",
            "annual_income": "NA",
            "account_type": "Retail",
            "retail_account_category": "SAVINGS",
            "retail_account_type": "Single",
            "modes": {
                "amend": "corporate_loan_amend",
                "add": "corporate_loan_amend",
                "all": "corporate_loan_all",
                "exception": "etb_exception_queue",
                "verify": "corporate_loan_verify",
                "review": "etb_review_queue",
                "remediate": "etb_remediate_queue",
                "rbo_reviewer": "etb_rbo_reviewer_queue",
                "rbo_checker": "etb_rbo_checker_queue",
                "governance": "etb_governance_queue",
            },
            "product_category": "ntb"
        }
    },
]