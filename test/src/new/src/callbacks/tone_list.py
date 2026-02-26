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



def callback(request, **kwargs):
    data = request.data
    result = ""
    tones = data.get('tones')
    for tone in tones:
        if isinstance(tone, dict):
            result+=tone.get("value")+","
        else:
            result += tone+","
    
    return Response(data={"tone":result},status=200)