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
        headers = {
        'Cookie': f'tenant=bbmaster',
        'Content-Type': 'application/json'
        }
        
        data =json.loads( json.dumps(request.data))

        logger.debug(f"Survey request data: {data}")

        data["status"]="completed"
        data["started_at"]=datetime.fromtimestamp(time.time(), tz=timezone.utc).isoformat()
        data["completed_at"] =datetime.fromtimestamp(time.time(), tz=timezone.utc).isoformat()
        data["session_id"]=uuid.uuid4().hex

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

        
        response = requests.post(survey_url, headers=headers,json=data,timeout=30)
        logger.debug(f"request data : {response.text}")
        return Response(data=response.json(), status=response.status_code)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)