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

        company_name = request.query_params.get(f'company_name')
        if not company_name:
            return Response({"error":"company_name required"},400)

        profile_group_url=f"http://bud-core-profile-svc-svc:8511/profile/groups/?name={company_name}"
        profile_manager_url="http://bud-core-profile-svc-svc:8511/profile/groups/retrieve/?no_pagination=True"
        profile_url="http://bud-core-profile-svc-svc:8511/profile/profile_manager/retrieve/?no_pagination=True/"
        profile_attr_url = "http://bud-core-profile-svc-svc:8511/profile/profile_attributes/retrieve/?profile_id="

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


        associated_profiles=[]

        response = requests.get(profile_group_url,headers=headers,timeout=30)

        logger.info(f"group id {response.text}")
        group_data = response.json()
        group_id = group_data.get("results")[0].get("group_id")
 
        print(group_id)

        response = requests.post(profile_manager_url, headers=headers,json={"group_id":group_id},timeout=30)
        if response.ok:
            data = response.json()
            profiles= data.get("profiles")
            print(profiles)
            for profile_id in profiles:
                
                prof={}
                attr={}
                response = requests.post(profile_url,headers=headers,json={"profile_id":profile_id},timeout=30)
                logger.info(f"profs {response.text}")
                prof = response.json()
                # response = requests.get(profile_attr_url+f"{profile_id}",headers=headers,timeout=30)
                # data=response.json()
                # print(data)
                # atr = data.get("simple_attributes")

                # associated_profiles.append(prof|attr)
                if prof.get("user_name") !=company_name:
                    associated_profiles.append(prof)

        return Response({"results":associated_profiles}, status=200)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": "Internal Server Error: {e}"}, status=500)