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
        headers = {
        'Cookie': f'tenant={tenant}',
        'Content-Type': 'application/json'
        }

        response = requests.get(complaints_category_url, headers=headers)
        logger.debug(f"request data : {response.json()}")

        data = [sub_category for sub_category in response.json() if sub_category.get('level')<=1 and sub_category.get('is_active')==True]
        return Response(data=data, status=200)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {str(e)}"}, status=500)