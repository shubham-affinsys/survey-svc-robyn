import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

import requests

def callback(request, **kwargs):
    logger.debug("Inside callback cust_profile_handler...")

    complaints_user_url="http://bud-core-complaints-svc-svc:8508/complaint/user/"

    try:
        referrer_url = request.META.get('HTTP_REFERER')
        tenant = referrer_url.split("/")[5]
        cookie_tenant = request.COOKIES.get('tenant')

        if tenant!=cookie_tenant:
            tenant = cookie_tenant

        headers = {
        'Cookie': f'tenant={tenant}',
        'Content-Type': 'application/json'
        }
        logger.info(f"Tenant == {tenant},url {referrer_url}")

        user_data = request.data
        response = requests.post(complaints_user_url, headers=headers,json=user_data,timeout=30)
        return Response(data=response.json(),status=response.status_code)

    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {str(e)}"}, status=500)