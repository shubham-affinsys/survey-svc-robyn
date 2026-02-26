#get_agent_subcategories
import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

import requests

def callback(request, **kwargs):
    try:
            
        category_id = request.query_params.get('category_id')
        logger.debug(f"Inside callback get_agent_categories {category_id}")
        complaints_category_url=f"http://bud-core-complaints-svc-svc:8508/complaint/category/get-agent-subcategories/?category_id={category_id}"
        referrer_url = request.META.get('HTTP_REFERER')
        tenant = referrer_url.split("/")[5]
        cookie_tenant = request.COOKIES.get('tenant')

        # set tennat from cookies if called from navbar mount screen
        if cookie_tenant!=tenant:
            tenant=cookie_tenant

        headers = {
        'Cookie': f'tenant={tenant}',
        'Content-Type': 'application/json'
        }

        response = requests.get(complaints_category_url, headers=headers,timeout=30)
        logger.debug(f"request data : {response.text}")

        data = response.json()
        return Response(data=data, status=200)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {str(e)}"}, status=500)