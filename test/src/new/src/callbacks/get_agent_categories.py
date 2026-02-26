import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

import requests

def callback(request, **kwargs):
    logger.debug("Inside callback get_agent_categories...")
    complaints_category_url="http://bud-core-complaints-svc-svc:8508/complaint/category/get-agent-categories/"
    
    try:
        referrer_url = request.META.get('HTTP_REFERER')
        tenant = referrer_url.split("/")[5]

        cookie_tenant = request.COOKIES.get("tenant")
        if cookie_tenant!=tenant:
            tenant=cookie_tenant

        headers = {
        'Cookie': f'tenant={tenant}',
        'Content-Type': 'application/json'
        }
        logger.info(f"Tenant == {tenant} , {referrer_url}")

        logger.info(f" tenant  = {referrer_url.split('/')[5]}")

        response = requests.get(complaints_category_url, headers=headers,timeout=20)
        logger.debug(f"request data : {response.text}")
        return Response(data=response.json(), status=200)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": "Internal Server Error"}, status=500)