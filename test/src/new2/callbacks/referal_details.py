import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

import requests

def callback(request, **kwargs):
    logger.debug("Inside callback referal_details...")
    req_data = request.data
    user_name = req_data.get('user_name')
    if not user_name:
        return Response({"error":"user_name field is required"}, status = 400)

    try:

        referal_details_url= "http://bud-core-analytics-svc-svc:8505/analytics-new/reports/lead_management_dashboard/leads_management_profile_referral_conversion_rate_details/"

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

        response = requests.post(referal_details_url, headers=headers)
        logger.debug(f"request data : {response.text}")
        response_data = response.json()

        data = {}
        referal_details=[]

        n=0
        percent_sum=0
        total_leads=0
        total_l=0

        for res in response_data:
            if res.get('Referral_Name') == user_name:
                n+=1
                percent_sum+=res.get('Converted_Percentage')
                total_leads+=res.get('Converted_Leads')
                total_l += res.get('Total_Leads')
                res['Converted_Percentage'] = f"{'{:.2f}'.format(res.get('Converted_Percentage'))}%"
                referal_details.append(res)


        total_conversion_rate = (percent_sum / n) if n!=0 else 0        

        tier_list=["Bronze","Silver","Gold"]
        tier_checkpoint = [0,5,10] # total_leads required for equivilent tier

        logger.debug(f"tier_list: {tier_list} ,tier_checkpoint: {tier_checkpoint} " )

        tier = "Bronze"
        tier_idx = 0
        ref_needed = 0

        for i in range(len(tier_checkpoint)-1):
            if  tier_checkpoint[i] > total_leads:
                tier = tier_list[i-1]
                ref_needed = tier_checkpoint[i] - total_leads
                tier_idx = i-1
                
        # assign last tier
        if total_leads >= tier_checkpoint[-1]:
            tier = tier_list[-1]
            data['status'] = f"{tier} tier"
        else:
            data['status'] = f"{tier} tier ({ref_needed} more referrals needed for {tier_list[tier_idx + 1]})"


        referal_details.append(   {
            "Category_Name": "Total",
            "Sub_Category_Name": "-",
            "Total_Leads": total_l,
            "Converted_Leads": total_leads,
            "Converted_Percentage": f"{'{:.4f}'.format(total_conversion_rate)}%"
            })

        data['total_conversion_rate'] =  f"{'{:.4f}'.format(total_conversion_rate)}%"
        data['referal_details'] = referal_details
        logger.debug(f"Referal Details {json.dumps(data)}")
        return Response(data=data, status=response.status_code)
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {str(e)}"}, status=500)