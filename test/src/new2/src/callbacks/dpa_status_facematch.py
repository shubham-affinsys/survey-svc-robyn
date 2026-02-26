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

from ..utils.bb_utility_methods import send_message_on_user_behalf


logger = logging.getLogger(__name__)

tenant = os.getenv("TENANT","dib")


class FacematchHeaderSerializer(serializers.Serializer):
    requestUuid = serializers.CharField(max_length=20)
    serviceRequestVersion = serializers.CharField(max_length=3)


    def validate_request_uuid(self, requestUuid):
        if not requestUuid.startswith("DPA"):
            raise ValidationError(
                detail="request uuid should start with DPA92355200626635",
                code="invalid_requestUuid",
            )

        return requestUuid


    def validate_serviceRequestVersion(self, serviceRequestVersion):
        if serviceRequestVersion != "1.0":
            raise ValidationError(
                detail="service Request Version should be 1.0",
                code="invalid_serviceRequestVersion",
            )
        return serviceRequestVersion

class FacematchDataSerializer(serializers.Serializer):
    channel_id = serializers.CharField(max_length=15)
    message_date_time = serializers.DateTimeField(format="%Y-%m-%dT%H:%M:%S")
    correlation_id = serializers.UUIDField()
    is_facematch = serializers.BooleanField()
    message = serializers.CharField(max_length= 500)
    error_code = serializers.CharField(max_length= 3)
    Data = serializers.JSONField(required=False, allow_null=True)
    #tenant = serializers.CharField(max_length=30)

    def validate_error_code(self, error_code):
        if error_code not in ["000","222","888"]:
            raise ValidationError(
                detail="error code should be 000,222 & 888",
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
    
    def validate_Data(self, Data):
        try:
            print(f"Data ---> {Data}")
            json.loads(json.dumps(Data))
            return json.dumps(Data)
        except ValueError as e:
            raise ValidationError(
                detail= "Data field should be a valid json object",
                code="invalid_Data"
            )


def callback(request,*args,**kwargs):
    logger.debug("Face Match Triggered ")
    
    header_serializer = FacematchHeaderSerializer(data=request.headers)
    header_serializer.is_valid(raise_exception=True)
    logger.debug(f"Face Match Headers {header_serializer.validated_data}")
    
    
    data_serializer = FacematchDataSerializer(data=request.data)
    data_serializer.is_valid(raise_exception=True)
    logger.debug(f"Face Match Body {data_serializer.validated_data}")
    print(f"\n\n\n\nFace Match Body {data_serializer.validated_data}")
    print(f"Data ---> {data_serializer.validated_data.get('Data')}")
    
    
    
    channel_id = data_serializer.validated_data.get("channel_id","")
    correlation_id_from_api = request.data.get("correlation_id","")
    
    # Get the slots of the current user.
    slot_transaction_id_from_flow = TrackerStore.get_slot(tenant, channel_id,"slot_transaction_id" )
    slot_efr_data = ""
    # Check if the user session has
    if slot_transaction_id_from_flow:
        if correlation_id_from_api.replace("-", "") == slot_transaction_id_from_flow:
            slot_facematch_done = ""
            error_code_from_api = data_serializer.validated_data.get("error_code")
            
            if error_code_from_api == "000":
                if data_serializer.validated_data.get("is_facematch"):
                    logger.debug("Face match Successfully done")
                    slot_facematch_done = "yes"
                    slot_efr_data = json.loads(data_serializer.validated_data.get("Data"))
                    if not slot_efr_data:
                        return Response({'message': 'Data field is mandatory'}, status=status.HTTP_400_BAD_REQUEST)
                
                else:
                    logger.debug("Face match set to no")
                    slot_facematch_done = "no"

            elif error_code_from_api == "222":
                logger.debug("Face match set to api error")
                slot_facematch_done = "no"

            elif error_code_from_api == "888":
                logger.debug("Face match set to no")
                slot_facematch_done = "api_error"

            else:
                slot_facematch_done = "no_update"
            
            TrackerStore.set_slot(tenant, channel_id, slot_facematch_done=slot_facematch_done,slot_efr_data=slot_efr_data)
            send_message_on_user_behalf(channel_id,"query_timeout")
            return Response({'message': 'callback received'}, status=status.HTTP_200_OK)
        
        else:
            return Response({'message': 'Invalid Corelation ID'}, status=status.HTTP_400_BAD_REQUEST)

    else:
        return Response({'message': 'Invalid Channel ID'}, status=status.HTTP_400_BAD_REQUEST) 