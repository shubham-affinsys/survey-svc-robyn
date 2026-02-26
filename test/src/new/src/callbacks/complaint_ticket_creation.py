#complaint_ticket_creation

import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

import requests

def callback(request, **kwargs):
    logger.debug("Inside callback ...")
    complaints_url="http://bud-core-complaints-svc-svc:8508/complaint/ticket/"

    
    try:
        referrer_url = request.META.get('HTTP_REFERER')
        tenant = referrer_url.split("/")[5]
        headers = {
        'Cookie': f'tenant={tenant}',
        'Content-Type': 'application/json'
        }


        response = requests.post(complaints_url, headers=headers,json=request.data)
        logger.debug(f"response data : {response.text}")
        return Response(data=response.json(), status=response.status_code)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": "Internal Server Error"}, status=500)