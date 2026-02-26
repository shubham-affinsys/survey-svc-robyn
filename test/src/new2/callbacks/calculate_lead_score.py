#risk_check
import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

import requests

def convert_to_int_if_possible(data):
    for key, value in data.items():
        if isinstance(value, str) and value.isdigit():
            data[key] = int(value)
    return data

def callback(request, **kwargs):

    logger.debug("Inside callback ...")
    risk_engine_url = "http://bud-core-riskengine-svc-svc:8514/risk-engine/risk-score/"
    
    try:
        referrer_url = request.META.get('HTTP_REFERER')
        tenant = referrer_url.split("/")[5]
        headers = {
                'Cookie': f'tenant={tenant}',
                'Content-Type': 'application/json'
                }

        logger.info(f"Tenant == {tenant} , {referrer_url}")

        logger.info(f" tenant  = {referrer_url.split('/')[5]}")

        user_data=request.data
        logger.info(user_data)
        response = requests.post(risk_engine_url, headers=headers,json=user_data,timeout=30)
        logger.debug(f"request data : {response.text}")
        data = response.json()
        return Response(data=data, status=response.status_code)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)