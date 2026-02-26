#get_user_activity_count
import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

import requests

def callback(request, **kwargs):
    logger.debug("Inside callback ...")
    
    try:
        user_data = request.data.get("user_activities")
        if not user_data:
            return Response({"error":"user_activities is a required field"},400)

        actitivty_count={}
        for activity in user_data.get("activities"):
            if activity.get("type") not  in actitivty_count.keys():
                actitivty_count[activity.get("type")]=1
            else:
                actitivty_count[activity.get("type")]+=1

        return Response(data=actitivty_count, status=200)
    
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)