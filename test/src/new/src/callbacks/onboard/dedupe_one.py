from rest_framework import status
from rest_framework.response import Response
from rest_framework import serializers
import requests
import logging
import json
from metadata.client import get_journey_conf
from ...utils.combined_dedup_check_util import combined_dedup_check_util
from ...external_api.config.constants import SUCCESS

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

tenant = "bbmaster"

class CombinedDedupCheckSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    tenant = serializers.CharField(required=False, default="bbmaster")
    internal_reference = serializers.CharField()
    external_reference = serializers.CharField()
    nid_number = serializers.CharField(required=False, allow_blank=True, allow_null=True)

def callback(request, **kwargs):
    logger.debug(f"Request data: {request.data}")
    serializer = CombinedDedupCheckSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    validated_data = serializer.validated_data

    result = combined_dedup_check_util(
        phone_number=validated_data["phone_number"],
        tenant=validated_data["tenant"],
        internal_reference=validated_data["internal_reference"],
        external_reference=validated_data["external_reference"],
        nid_number=validated_data.get("nid_number")
    )
    resp={}
    
    if result['status'] == SUCCESS:
        resp['customer_type'] = "etb" if result['is_cust'] else 'ntb'
        resp['message'] = result['message']
    
    return Response(resp, status=status.HTTP_200_OK if result["status"] == SUCCESS else status.HTTP_400_BAD_REQUEST)