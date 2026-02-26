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

        primary_profile_id = data.get("primary_profile_id")
        associated_profile = data.get("associated_profile")

        profile_group_url=f"http://bud-core-profile-svc-svc:8511/profile/groups/?name={primary_profile_id}"
        profile_group__create_url="http://bud-core-profile-svc-svc:8511/profile/groups/"

        profile_group_assign_url="http://bud-core-profile-svc-svc:8511/profile/groups/assign/"

        profile_attr_url = f"http://bud-core-profile-svc-svc:8511/profile/profile_attributes/retrieve/?profile_id={associated_profile}"
        
        profile_assign_attr_url = "http://bud-core-profile-svc-svc:8511/profile/profile_attributes/simple-attributes/"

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

        response = requests.get(profile_group_url,headers=headers,timeout=30)
        print(response.text)
        group_data = response.json()
        group_data = group_data.get("results")

        if group_data:
            group_id = group_data[0].get("group_id")
        else:
            group_build_payload = {"name":primary_profile_id}
            response = requests.post(profile_group__create_url,json=group_build_payload,headers=headers,timeout=30)
            print(response.text)
            group_id = response.json().get("group_id")



        response = requests.get(profile_attr_url,headers=headers,timeout=30)
        print(response.text)
        logger.info(response.text)
        simple_attr = response.json().get("simple_attributes")
        linked_to_group=simple_attr.get("group_id")
        
        if linked_to_group:
            
            return Response({
                            "errors": [
                            {
                                "code": "ER-0001",
                                "detail": "This Profile is already linked to a group",
                                "attr": None
                                }
                            ]
                        },status=409)

        else:
            user_attr = {"group_id":group_id}
            user_attr_payload = {"profile_id":associated_profile,"data":user_attr}
            response = requests.patch(profile_assign_attr_url,json=user_attr_payload,headers=headers,timeout=30)
            print(response.text)
        
        user_g_payload = {"group_id":group_id,"profile_id":[associated_profile]}
        response = requests.post(profile_group_assign_url,json=user_g_payload,headers=headers,timeout=30)
        print(response.text)

        return Response("Profile Created and Assigned to Company Success", status=200)
        # return Response({"data":response.json()}, status=200)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error: {e}"}, status=500)