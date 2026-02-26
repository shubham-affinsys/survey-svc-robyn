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

        profile_id = request.query_params.get('profile_id')
        user_name=request.query_params.get("user_name")

        profile_manager_url=f"http://bud-core-profile-svc-svc:8511/profile/profile_manager/?provider=exclude:internal-users&no_pagination=True&user_name={user_name}"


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

        data=response.json().get("results", [])
        for profile in data:
            if profile.get("profile_id") != profile_id:
                profile['slug'] = f"{profile.get('user_name')} - {profile.get('profile_id')}"

        return Response(data={"results":data}, status=response.status_code)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)