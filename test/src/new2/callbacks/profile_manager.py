import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

import requests

def callback(request, **kwargs):
    logger.debug("Inside callback profile_manager...")
    
    try:

        profile_id = request.query_params.get(f'profile_id')

        if profile_id:
            profile_manager_url=f"http://bud-core-profile-svc-svc:8511/profile/profile_manager/?provider=internal-users&no_pagination=True&profile_id={profile_id}"
        else:
            profile_manager_url="http://bud-core-profile-svc-svc:8511/profile/profile_manager/?provider=internal-users&no_pagination=True"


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

        response = requests.get(profile_manager_url, headers=headers,timeout=30)
        logger.debug(f"request data : {response.text}")
        return Response(data=response.json(), status=response.status_code)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": "Internal Server Error"}, status=500)