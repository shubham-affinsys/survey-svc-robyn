from functools import partial

from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework import status
from cache import cache
from rest_framework import serializers
from datetime import datetime
import json
import logging
from core.utils.tracker import TrackerStore
import os

logger = logging.getLogger(__name__)

tenant = os.getenv("TENANT","dib")


class AffordabilityHeaderSerializer(serializers.Serializer):
    requestUuid = serializers.CharField(max_length=20)
    serviceRequestVersion = serializers.CharField(max_length=3)




    def validate_request_uuid(self, requestUuid):
        if not requestUuid.startswith("DPA"):
            raise ValidationError(
                detail="request uuid should start with DPA92355200626635",
                code="invalid_request_uuid",
            )
        return requestUuid

    def validate_serviceRequestVersion(self, serviceRequestVersion):
        if serviceRequestVersion != "1.0":
            raise ValidationError(
                detail="service Request Version should be 1.0",
                code="invalid_serviceRequestVersion",
            )
        return serviceRequestVersion


class AffordabilityDataSerializer(serializers.Serializer):
    channel_id = serializers.CharField(max_length=15)
    message_date_time = serializers.DateTimeField(format="%Y-%m-%dT%H:%M:%S")
    correlation_id = serializers.UUIDField()
    is_affordable = serializers.BooleanField()
    message = serializers.CharField(max_length= 500)
    error_code = serializers.CharField(max_length= 3)
    #tenant = serializers.CharField(max_length=30)

    def validate_error_code(self, error_code):
        if error_code not in ["000","111","222","777","888"]:
            raise ValidationError(
                detail="error code should be 000,111,222,777 & 888",
                code="invalid_error_code",
            )
        return error_code



    def validate_channel_id(self, channel_id):
        if not channel_id.isnumeric():
            raise ValidationError(
                detail="channel id should be valid mobile number with country code",
                code="invalid_channel_id",
            )
        return channel_id


def callback(request,*args, **kwargs):
    header_serializer = AffordabilityHeaderSerializer(data=request.headers)
    header_serializer.is_valid(raise_exception=True)
    data_serializer = AffordabilityDataSerializer(data=request.data)
    data_serializer.is_valid(raise_exception=True)
    logger.warning(f"Inside affordability request .. {data_serializer.validated_data}")
    
    channel_id = request.data.get("channel_id")
    logger.warning(f'channel_id: {channel_id}')
    check_transaction_id = TrackerStore.get_slot(tenant, channel_id,"slot_transaction_id" )

    if check_transaction_id:
        if check_transaction_id != request.data.get("correlation_id").replace("-", ""):
            TrackerStore.set_slot(tenant, channel_id, slot_affordability_done=None)
            return Response({'message': 'Invalid Corelation ID'}, status=status.HTTP_400_BAD_REQUEST)
        else:   
            if data_serializer.validated_data.get("error_code") == "000":
                slot_affordability_done = "yes"

            elif data_serializer.validated_data.get("error_code") == "111":
                slot_affordability_done = "cancel"

            elif data_serializer.validated_data.get("error_code") == "888":
                slot_affordability_done = "api_error"

            else:
                slot_affordability_done = "no_update"

            TrackerStore.set_slot(tenant, channel_id, slot_affordability_done=slot_affordability_done)
            return Response({'message': 'callback received'}, status=status.HTTP_200_OK)
    else:
        return Response({'message': 'Invalid Channel ID'}, status=status.HTTP_400_BAD_REQUEST)
        







