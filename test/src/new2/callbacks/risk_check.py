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
    complaints_category_url="http://bud-core-complaints-svc-svc:8508/complaint/category/get-agent-categories/"
    
    try:
        referrer_url = request.META.get('HTTP_REFERER')
        tenant = referrer_url.split("/")[5]
        headers = {
                'Cookie': f'tenant={tenant}',
                'Content-Type': 'application/json'
                }

        logger.info(f"Tenant == {tenant} , {referrer_url}")
        logger.info(f" tenant  = {referrer_url.split('/')[5]}")

        response = requests.get(complaints_category_url, headers=headers,timeout=30)
        logger.debug(f"categories data : {response.text}")
        categories = response.json()

        logger.debug(f"request data {json.dumps(request.data)}")

        user_data = request.data.get("value")
        user_data = convert_to_int_if_possible(user_data)

        user_subcategory_id = request.data.get("user_subcategory_id")
        user_category_id = request.data.get("user_category_id")

        if not categories or not user_subcategory_id:
            return Response({"error":"categories and user_subcategory_id required"},staus=400)

        user_sub_cat_id=None

        response = requests.post(risk_engine_url, headers=headers,json=user_data,timeout=30)
        logger.debug(f"request data : {response.text}")
        data = response.json()
        
        user_sub_cat_id=None
        user_cat_name=None
        user_sub_cat_name=None
        for cat in categories:
            if cat.get('id') == user_category_id:
                for sub_cat in cat.get('subcategory'):
                    if sub_cat.get('id') == user_subcategory_id:
                        for sub_sub_cat in sub_cat.get('subcategory'):
                            if "premium" in sub_sub_cat.get('category_name').lower() and data.get('risk_score') > 70:
                                user_sub_cat_id = sub_sub_cat.get('id')
                                user_sub_cat_name= sub_sub_cat.get('category_name')
                                user_cat_name=sub_cat.get('category_name')
                            if "premium" not in sub_sub_cat.get('category_name').lower():
                                user_sub_cat_id = sub_sub_cat.get('id')
                                user_cat_name=sub_cat.get('category_name')
                                user_sub_cat_name= sub_sub_cat.get('category_name')


        logger.info(f"value {json.dumps(user_data)}")
        data['user_sub_cat_id'] = user_sub_cat_id
        data['user_cat_name'] = user_cat_name
        data['user_sub_cat_name'] = user_sub_cat_name
        
        return Response(data=data, status=response.status_code)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)