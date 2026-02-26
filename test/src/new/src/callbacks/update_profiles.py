import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

import requests

def callback(request, **kwargs):
    logger.debug("Inside callback Test...")
    profile_simple_attr_patch_url= "http://bud-core-profile-svc-svc:8511/profile/profile_attributes/simple-attributes/"
    
    
    all_profiles_url= "http://bud-core-profile-svc-svc:8511/profile/profile_manager/?no_pagination=True?provider=corporate_onboarding"
    
    try:
        false=False
        null=None
        true=True
        common_dummy_data={
    "directors": [
        {
            "name": "Harper Brown",
            "role": "CEO",
            "email": "harper.brown@well-retail.com",
            "phone": "+62-453-6446"
        },
        {
            "name": "Aisha Johnson",
            "role": "CFO",
            "email": "aisha.johnson@well-retail.com",
            "phone": "+42-990-4090"
        },
        {
            "name": "Emma Taylor",
            "role": "Head of Treasury",
            "email": "emma.taylor@well-retail.com",
            "phone": "+50-339-7730"
        }
    ],
    "documents": {
        "general_documents": {
            "credit_bureau_rating": "AA",
            "public_esg_report_link": "https://well-retail.com/investors/esg",
            "public_trade_license_link": "https://well-retail.com/docs/trade-license"
        }
    },
    "fatca_crs": {
        "giin": "NNO.2025.LE.523",
        "crs_details": "Reporting Financial Institution under CRS with obligations for multinational disclosures",
        "fatca_status": "Active NFFE",
        "tax_residency": [
            "Singapore",
            "India",
            "United Arab Emirates"
        ]
    },
    "rm_details": {
        "name": "Aisha Taylor",
        "email": "aisha.taylor@ex.com",
        "phone": "+44-799-346-9153"
    },
    "product_holdings": {
        "lending": [
            {
                "type": "Revolving Credit",
                "amount": 87035181.18,
                "currency": "GBP",
                "outstanding_balance": 78275290.31
            },
            {
                "type": "Term Loan",
                "amount": 10421313.93,
                "currency": "GBP",
                "outstanding_balance": 9674661.62
            }
        ],
        "deposits": [
            {
                "type": "Call Deposit",
                "amount": 49421858.7,
                "currency": "GBP",
                "maturity_date": "2028-02-07"
            },
            {
                "type": "Certificate of Deposit",
                "amount": 49042825.12,
                "currency": "GBP",
                "maturity_date": "2027-04-09"
            },
            {
                "type": "Term Deposit",
                "amount": 6399688.86,
                "currency": "GBP",
                "maturity_date": "2028-08-02"
            }
        ],
        "trade_finance": [
            {
                "type": "LC",
                "limit": 8063615.38,
                "utilized": 7022868.5
            },
            {
                "type": "BG",
                "limit": 4666584.16,
                "utilized": 3647053.54
            }
        ],
        "digital_banking": [
            {
                "type": "API Banking"
            }
        ],
        "treasury_products": [
            {
                "type": "Option",
                "amount": 8250924.82,
                "expiry_date": "2025-10-07",
                "currency_pair": "EUR/GBP"
            }
        ]
    },
    "date_of_onboarding": "2018-06-13",
    "nature_of_business": {
        "sector": "Retail Trade",
        "source_of_income": "Product Sales, Franchise Fees, Online Marketplace Revenue, and Value-added Services",
        "detailed_activity": "Retail operations involving supermarkets, convenience stores, and e-commerce platforms offering consumer goods, apparel, electronics, and household essentials",
        "purpose_of_account": "Processing customer payments, managing supplier settlements, supporting inventory procurement, and facilitating franchise operations",
        "countries_of_operation": [
            "United Arab Emirates",
            "India",
            "Singapore",
            "United Kingdom",
            "United States",
            "Saudi Arabia"
        ]
    },
   
    "risk_and_compliance": {
        "esg_risk": "Low",
        "kyc_status": {
            "status": "Active",
            "expiry_date": "2026-09-03"
        },
        "pep_status": false,
        "overdue_amounts": "GBP 0",
        "credit_risk_rating": 3,
        "sanctions_screening": "Clear"
    },
    "associated_companies": [
        {
            "name": "Meta Logistics",
            "country": "India",
            "association": "Joint Venture"
        }
    ],
    "associated_employees": [
        {
            "email": "arjun.mehta@wellretail.in",
            "user_name": "Arjun Mehta",
            "profile_id": "EMP004101",
            "phone_number": "+91-9812345678"
        },
        {
            "email": "priya.nair@wellretail.in",
            "user_name": "Priya Nair",
            "profile_id": "EMP004102",
            "phone_number": "+91-9823456789"
        },
        {
            "email": "rohan.sharma@wellretail.in",
            "user_name": "Rohan Sharma",
            "profile_id": "EMP004103",
            "phone_number": "+91-9834567890"
        },
        {
            "email": "sneha.iyer@wellretail.in",
            "user_name": "Sneha Iyer",
            "profile_id": "EMP004104",
            "phone_number": "+91-9845678901"
        },
        {
            "email": "karan.verma@wellretail.in",
            "user_name": "Karan Verma",
            "profile_id": "EMP004105",
            "phone_number": "+91-9856789012"
        }
    ],
    "financial_information": {
        "banking_activity": [
            {
                "liquidity_ratio": 2.29,
                "debt_to_equity_ratio": 0.21,
                "ebitda_margin_percent": 17.02,
                "recent_payment_delinquency": "None"
            }
        ],
        "financial_statements": [
            {
                "type": "Annual",
                "net_profit": "165,000,000",
                "total_assets": "3,500,000,000",
                "total_revenue": "1,250,000,000",
                "financial_year": "2024",
                "profit_before_tax": "220,000,000",
                "total_liabilities": "1,950,000,000"
            },
            {
                "type": "Annual",
                "net_profit": "140,000,000",
                "total_assets": "3,200,000,000",
                "total_revenue": "1,100,000,000",
                "financial_year": "2023",
                "profit_before_tax": "190,000,000",
                "total_liabilities": "1,800,000,000"
            },
            {
                "type": "Quarterly",
                "net_profit": "41,000,000",
                "total_assets": "3,650,000,000",
                "total_revenue": "320,000,000",
                "financial_year": "Q1 2025",
                "profit_before_tax": "55,000,000",
                "total_liabilities": "2,000,000,000"
            }
        ],
        "revenue_and_turnover": {
            "net_worth": 531205832.02,
            "total_revenue": 33402245.76,
            "annual_turnover": "152098227.15",
            "monthly_turnover": "23259991.21",
            "projected_turnover": "165000000.00",
            "quarterly_turnover": "38024556.79",
            "number_of_employees": "420",
            "previous_year_turnover": "147000000.00"
        }
    },
    "authorized_signatories": [
        {
            "dob": "1986-04-18",
            "name": "Mei Ling Tan",
            "gender": "Female",
            "id_number": "SG7845632",
            "nationality": "Singaporean"
        },
        {
            "dob": "1990-09-27",
            "name": "Devika Pillai",
            "gender": "Female",
            "id_number": "MY6723490",
            "nationality": "Malaysian"
        },
        {
            "dob": "1983-02-11",
            "name": "Ahmad Firdaus",
            "gender": "Male",
            "id_number": "SG8934720",
            "nationality": "Singaporean"
        },
        {
            "dob": "1992-07-05",
            "name": "Siti Nur Aisyah",
            "gender": "Female",
            "id_number": "ID5632875",
            "nationality": "Indonesian"
        }
    ]
}

        # referrer_url = request.META.get('HTTP_REFERER')
        # tenant = referrer_url.split("/")[5]

        tenant = request.query_params.get("tenant")
        logger.info(f"tennat :{tenant}")
        
        headers = {
        'Cookie': f'tenant={tenant}',
        'Content-Type': 'application/json'
        }
        logger.info(f"Tenant == {tenant}")
        
        response = requests.get(all_profiles_url ,headers=headers,timeout=30)
        logger.debug(f"Profiles Response Data: {response.json()}")
        
        # if response.status_code != 200:
        #     return Response(data={"error": "Failed to fetch profiles"}, status=response.status_code)

        # profile_ids = [profile.get("profile_id") for profile in response.json().get("results", [])]
        
        profile_ids = ["f96312c2a9fb498fb53913c6db6e8cdf"]
        
        result = {
            "profiles": profile_ids
        }
        # logger.debug(f"Request Data: {data}")

        for  prof  in profile_ids:
            if prof in ["e5d1ba78e48c421da59f26273d6722d6","85f0d744084342b3b5ab483de140f859","46e29fa8a5df40e69b2ffb6f215a58fc"]:
                logger.info(f"Not Sending data for profile: {prof}")
            else:
                logger.info(f"Sending data for profile: {prof}")
                profile_simple_attr_retrieve= f"http://bud-core-profile-svc-svc:8511/profile/profile_attributes/retrieve/profile_id={prof}"
                response  =requests.get(profile_simple_attr_retrieve,headers=headers,timeout=30)
                
                data = response.json().get("simple_attributes")

                result["profile_data_old"][prof]= data
                
                data["company"].update({
                    "nature_of_business": "Healthcare",
                    "income_tax_number": "TX-51178850",
                    "registration_number": "REG-2016-99925"
                })
                data.update(common_dummy_data)
                
                response = requests.patch(profile_simple_attr_patch_url ,headers=headers,json=data,timeout=30)
                logger.debug(f'{prof} update {response.text}')
                result["profile_data_new"][prof]= data
                logger.debug(f"Update Response for profile {prof}: {result['profile_data_new'][prof]}")

        logger.info(f"Result: {result}")
        return Response(data=result,status=200)

    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error: {e}"}, status=500)