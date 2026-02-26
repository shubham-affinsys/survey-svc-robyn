import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

import requests

def callback(request, **kwargs):
    logger.debug("Inside callback reco...")
    
    try:
        data = request.data
        logger.debug(f"request data : {json.dumps(data)}")
        referrer_url = request.META.get('HTTP_REFERER')
        tenant = referrer_url.split("/")[5]

        cookie_tenant = request.COOKIES.get('tenant')

        if tenant!=cookie_tenant:
            tenant = cookie_tenant
        
        headers = {
        'Cookie': f'tenant={tenant}',
        'Content-Type': 'application/json',
        "Customer-Type" : "corporate"
        }
        logger.info(f"Tenant == {tenant},url {referrer_url}")

        def clean_corporate_data(corporate_data):
            data = corporate_data.get("corporate_data", {})
            data.pop("fatca_crs", None)
            data.pop("nature_of_business", None)

            if "company" in data:
                data["company"].pop("income_tax_number", None)
                data["company"].pop("registration_number", None)
                data["company"].pop("ownership", None)
                data["company"].pop("nature_of_business", None)


            if "financial_information" in data and "revenue_and_turnover" in data["financial_information"]:
                rt = data["financial_information"]["revenue_and_turnover"]
                data["financial_information"]["revenue_and_turnover"] = {
                    "net_worth": rt.get("net_worth"),
                    "total_revenue": rt.get("total_revenue")
                }

            return {"corporate_data": data}

        data = clean_corporate_data(data)
        logger.info(f"final cleaned data : {json.dumps(data)}")
        reco_url = "http://bud-core-reco-svc-svc:8515/reco/corporate_reco/recommendation/"
        response = requests.post(reco_url, headers=headers,json=data,timeout=30)
        logger.debug(f"request data : {response.text}")

        return Response(data=response.json(), status=response.status_code)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)