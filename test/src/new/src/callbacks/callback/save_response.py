#save_response
import logging
import json
from rest_framework import status
from datetime import datetime, timezone
import time
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
import uuid
import requests


def callback(request, **kwargs):
    logger.debug("Inside callback survey_create...")
    
    try:
        survey_url=f"http://bud-core-survey-svc-svc:8001/survey/response/"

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

        data =json.loads(json.dumps(request.data))

        logger.debug(f"Survey request data: {data}")

        data["status"]="completed"
        data["session_id"]=uuid.uuid4().hex
        logger.info(f"Survey session_is set to {data['session_id']}")

        res = data.get("response")
        def safe_str_to_int(s):
            try:
                return int(s)
            except (ValueError, TypeError):
                return s 

        for r in res:
            k = r.get('user_response')
            r['user_response']=safe_str_to_int(k)

        logger.debug(f"Survey request data: {json.dumps(data)}")
        
        response = requests.post(survey_url, headers=headers,json=data,timeout=120)
        logger.debug(f"request data : {response.text}")
        return Response(data=response.json(), status=response.status_code)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)