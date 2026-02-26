#docs_parser

from rest_framework import status
from rest_framework.response import Response
from rest_framework import serializers
import requests
import logging
import json
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

def callback(request, **kwargs):
    logger.debug(f"Request data: {request.data}")

    data = request.data.get("data")
    ls=[]
    for k,v in data.items():
        for i,j in v.items():
            obj={}
            obj["doc_catgeory"]=k.replace('_', ' ').title()
            obj["doc_name"]=i.replace('_', ' ').title()
            if j:
                obj['link']=j.split("?")[0]
            else:
                obj['link']=j
            ls.append(obj)

    logger.debug(f" list: {ls}")
    return Response(ls, status=200)