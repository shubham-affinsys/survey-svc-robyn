#get_user_channels
import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
import requests


def callback(request, **kwargs):
    try:
        ntis=[76,56,78,89,67,68,77,76,56,86,89,75,64,92,87,68,77,76]
        inits = iter(ntis)
        risk_engine_url = "http://bud-core-riskengine-svc-svc:8504/risk-engine/budget-events/?no_pagination=True"
        response = requests.get(risk_engine_url,headers={"cookie":"tenant=bbmaster"},timeout=30)
        data = response.json()

        events =  data.get("results")
        final_events=[]
        for event in events:
            if event.get("status")=="completed":
                event["roi"] = f"{next(inits)}%"
            else:
                event["roi"]=""
            final_events.append(event)
        
        data={}
        data["results"] = final_events

        return Response(data=data,status=response.status_code)
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)