#bulk_profiles_create
from rest_framework import status
from rest_framework.response import Response
from rest_framework import serializers
# from core.api.message.dispatcher.utils import Dispatcher
from django.core.cache import cache
from django.http import HttpResponse
from rest_framework.exceptions import APIException
from rest_framework.exceptions import ValidationError
from core.utils.process_api import ApiFulfilment
# from core.utils.misc import get_channel_object
from channels_interface.controllers.utils import get_channel_object
from channels_interface.controllers.dispatcher import Dispatcher
import logging,json
import asyncio

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
import csv
import io

import requests

def callback(request, **kwargs):
    uploaded_file = request.POST.get('file')
    logger.debug(f"file is {uploaded_file}")

    if not uploaded_file:
        logger.error("No file provided in request")
        return Response(data={"message":"Please upload a valid csv file"},status=400)

    csv_file = io.StringIO(uploaded_file.decode("utf-8"))
    csv_reader = csv.DictReader(csv_file)

    formatted_data = [
        {
            "user_name": row["user_name"],
            "channel": {
                "channel_id": row["channel_id"],
                "channel_name": row["channel_name"]
            }
        }
        for row in csv_reader
    ]
    logger.debug(f"formatted file data : {formatted_data}")
    logger.debug("calling profile bulk-create")
    
    profile_url = "http://bud-core-profile-svc-svc:8511/profile/profile_manager/bulk-create/"

    payload = formatted_data

    tenant = request.COOKIES.get('tenant')

    headers = {
    'Cookie': f'tenant={tenant}',
    'Content-Type': 'application/json'
    }

    try:
        response = requests.post(profile_url, headers=headers, json=payload)
        logger.debug(f"Status Code: {response.status_code}, Response: {response.text}")

        if response.status_code not in [200, 201]:
            return Response(data={"error": "Error while creating profiles"}, status=500)

        return Response(data={"message": "Profiles created successfully"}, status=201)

    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": "Internal Server Error"}, status=500)