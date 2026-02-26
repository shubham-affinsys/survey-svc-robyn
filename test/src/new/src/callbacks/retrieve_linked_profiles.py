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
        data = request.data
        group_name = data.get("group_name")
        profile_data = data.get("profile_data")
        
        if not group_name:
            return Response({"error":"group_name is required"},400)

        profile_group_url=f"http://bud-core-profile-svc-svc:8511/profile/groups/?name={group_name}"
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

        profile_manager_url="http://bud-core-profile-svc-svc:8511/profile/profile_manager/?provider=exclude:internal-users&no_pagination=True"
        response = requests.get(profile_manager_url, headers=headers,timeout=30)
        logger.info(response.json())
        profile_data = response.json().get("results")

        response = requests.get(profile_group_url,headers=headers,timeout=30)

        logger.info(f"group id {response.text}")
        group_data = response.json()
        logger.info(f"Group data:{group_data}")

        group_data = group_data.get("results")
        if not group_data:
            return Response({"results":[]},status=200)

        group_profiles=group_data[0].get("profiles")

        print(profile_data)
        print(group_profiles)
        associated_full_profiles=[]
        for prof in profile_data:
            if prof.get("profile_id") in group_profiles:
                associated_full_profiles.append(prof)
        
        return Response({"results":associated_full_profiles}, status=200)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error: {e}"}, status=500)