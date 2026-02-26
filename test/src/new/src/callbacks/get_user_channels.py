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
        data  = request.data
        logger.debug(f"request data : {data}")
        channels = data.get('channel')
        if not channels:
            return Response (data={"result":[]},status=404)
        return Response(data={"result":channels}, status=200)

    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": "Internal Server Error"}, status=500)