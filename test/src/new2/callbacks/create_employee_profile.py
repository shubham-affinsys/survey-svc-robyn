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
        name = data.get('name')
        email = data.get('email')
        phone = data.get('phone')
        job_title = data.get('job_title')
        company_name = data.get('company_name')

        print(name,email,phone,job_title,company_name)
        
        profile_group_url=f"http://bud-core-profile-svc-svc:8511/profile/groups/?name={company_name}"

        profile_group_assign_url="http://bud-core-profile-svc-svc:8511/profile/groups/assign/"

        profile_url_create="http://bud-core-profile-svc-svc:8511/profile/profile_manager/"

        profile_attr_url = "http://bud-core-profile-svc-svc:8511/profile/profile_attributes/simple-attributes/"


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

        user_details=  {
                    "channel": {
                        "channel_id": f"{email}",
                        "channel_name": "email"
                    },
                    "user_name": f"{name}",
                    "phone_number": f"{phone}",
                    "email": f"{email}"
                }
        print(user_details)
        response = requests.post(profile_url_create,json=user_details,headers=headers,timeout=30)
        print(response.text)
        user_profile = response.json()
        user_id = user_profile.get("profile_id")

        response = requests.get(profile_group_url,headers=headers,timeout=30)
        print(response.text)
        group_data = response.json()
        group_id = group_data.get("results")[0].get("group_id")

        user_attr = {"job_title":job_title}
        user_attr_payload = {"profile_id":user_id,"data":user_attr}
        response = requests.patch(profile_attr_url,json=user_attr_payload,headers=headers,timeout=30)
        print(response.text)
        logger.info(response.text)

        user_g_payload = {"group_id":group_id,"profile_id":[user_id]}
        response = requests.post(profile_group_assign_url,json=user_g_payload,headers=headers,timeout=30)
        print(response.text)

        return Response("Profile Created and Assigned to Company Success", status=200)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error: {e}"}, status=500)