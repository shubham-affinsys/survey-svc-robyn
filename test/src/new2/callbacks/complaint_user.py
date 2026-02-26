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
    profile_url = "http://bud-core-profile-svc-svc:8511/profile"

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
        logger.debug(f"Request data : {json.dumps(user_data)}")

        required_fields = ['phone', 'email', 'user_name', 'channel_name', 'channel_id']
        for field in required_fields:
            if not user_data.get(field):
                return Response({"error": f"Missing required field: {field}"}, status=400)

        additional_properties = user_data.get("additional_properties")
        lead_data = additional_properties.get("lead_data")
        prod = lead_data.get('user_sub_cat_name')
        selected_prod=None
        if prod:
            selected_prod = prod.split(" ")[-1]
            
        selected_catgory =  lead_data.get("user_cat_name")
        lead_score = lead_data.get('risk_score')

        payload = {
            "phone_number": str(user_data.get('phone')),
            "email": str(user_data.get('email')),
            "user_name": user_data.get('user_name'),
            "channel": {
                "channel_name": user_data.get('channel_name'),
                "channel_id": user_data.get('channel_id'),
            },
            "tenant": tenant
        }
        
        profile_manager_url=f"{profile_url}/profile_manager/retrieve/"
        response = requests.post(profile_manager_url, headers=headers,json=payload)
        logger.debug(f"profile_manager_url response : {response.text}")
        profile_data = response.json()

        if not profile_data.get("errors") and profile_data.get('profile_id'):
            profile_id = profile_data.get('profile_id')
            complaints_user_data={"user_id":profile_id}
        else:
            logger.debug("User profile does not exists calling /complaint/user/ to create user...")
            response = requests.post(complaints_user_url, headers=headers,json=user_data)
            logger.debug(f"Response : {response.text}")
            complaints_user_data = response.json()
            logger.debug(f"Response : {json.dumps(complaints_user_data)}")


            if complaints_user_data.get("errors"):
                return Response(data=complaints_user_data,status=500)
            
            profile_id = complaints_user_data.get("user_id")
        
        profile_attributes_retrive_url = f"{profile_url}/profile_attributes/retrieve/?profile_id={profile_id}"
        response = requests.get(url=profile_attributes_retrive_url,headers=headers)
        logger.debug(f"Response : {response.text}")
        profile_attr = response.json().get('simple_attributes')
        

        product_details = profile_attr.get('product_details',{})
        interested_products =product_details.get('Interested Product',[])
        flag_has_prod=False
        for in_prod in interested_products:
            if in_prod.get('product_name') == selected_catgory:
                logger.info(f"interested prods {interested_products} , {selected_prod}")
                in_prod['eligibility_score']=lead_score
                in_prod['engagement_count']+=1
                in_prod['product_category']=selected_prod
                flag_has_prod=True
                break

        if not flag_has_prod:
            prod = {
                    "product_name": selected_catgory,
                    "product_category":selected_prod,
                    "eligibility_score": lead_score,
                    "engagement_count": 1
                }
            interested_products.append(prod)

        product_details['Interested Product']=interested_products

        product_details_attributes = {"product_details":product_details}
        
        profile_attributes_update_url = f"{profile_url}/profile_attributes/simple-attributes/"
        payload = {"data":product_details_attributes,"profile_id":profile_id}

        response = requests.patch(url=profile_attributes_update_url,headers=headers,json=payload)
        logger.debug(f"Response : {response.text}")

        if flag_has_prod:
            return Response({"flag_has_prod":flag_has_prod,"user_id":profile_id},status=200)

        return Response(data=complaints_user_data, status=200)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {str(e)}"}, status=500)