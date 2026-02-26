#edit_object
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

    data = request.data
    ls = data.get("ls")
    obj_old = data.get("obj_old")
    obj_new = data.get("obj_new")

    if not isinstance(ls, list):
        return Response({"error": "'ls' must be a list"}, status=400)
    if not isinstance(obj_old, dict) or not isinstance(obj_new, dict):
        return Response({"error": "'obj_old' and 'obj_new' must be dicts/objects"}, status=400)

    replaced = False
    for i, d in enumerate(ls):
        if d == obj_old:
            ls[i] = obj_new
            replaced = True
            break

    final_ls=[]
    for l in ls:
        if l :
            final_ls.append(l)

    logger.debug(f"Updated list: {ls}")
    return Response(final_ls, status=200)