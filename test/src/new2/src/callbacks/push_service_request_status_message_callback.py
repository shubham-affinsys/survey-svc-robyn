import importlib
from functools import partial
from requests import RequestException
from datetime import datetime
import logging
import enum
import asyncio

from cache import cache
from rest_framework.response import Response
from rest_framework import status
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from channels_interface.controllers.utils import get_channel_object
from channels_interface.controllers.dispatcher import Dispatcher
from core.utils.tracker import TrackerStore
import os

from ..utils.bb_utility_methods import get_env_or_default, update_sr_case
from ..misc.log_utils import APILogger

logger = logging.getLogger(__name__)
logger.setLevel(get_env_or_default("LOGLEVEL", "DEBUG"))

UTTER_SR_STATUS_CANCEL = get_env_or_default(
    "UTTER_SR_STATUS_CANCEL", "utter_service_request_push_status_1"
)
UTTER_SR_STATUS_COMPLETE = get_env_or_default(
    "UTTER_SR_STATUS_COMPLETE", "utter_service_request_push_status_1"
)
tenant = os.getenv("TENANT","dib")
CHANNEL_CODE = "whatsapprcm"
DATE_FORMAT = get_env_or_default("SERVICE_REQUEST_STATUS_DATE_FORMAT", "%Y-%m-%d")


def dispatch_utter(channel_id, utter_name):
    dispatcher = Dispatcher(get_channel_object(CHANNEL_CODE, channel_id, tenant))
    asyncio.run(dispatcher.utter_template(utter_name))


class ServiceRequestTypes(enum.Enum):
    LIABILITY_LETTER = "Liability Letter"
    NO_LIABILITY_LETTER = "No Liability Letter"
    PERSONAL_FINANCE_EARLY_SETTLEMENT = "Personal Finance Early Settlement"
    AUTO_FINANCE_EARLY_SETTLEMENT = "Auto Finance Early Settlement"


class ServiceRequestStatusHeaderSerializer(serializers.Serializer):
    requestUuid = serializers.CharField(
        max_length=20, required=False, allow_null=True, allow_blank=True
    )
    serviceRequestVersion = serializers.CharField(
        max_length=3, required=False, allow_null=True, allow_blank=True
    )


class ServiceRequestStatusPayloadSerializer(serializers.Serializer):
    CIF = serializers.CharField()
    category = serializers.CharField()
    subject = serializers.CharField(allow_null=False, allow_blank=False)
    channelId = serializers.CharField()
    caseId = serializers.CharField()
    caseStatus = serializers.CharField(required=True)
    closureDate = serializers.CharField(
        required=False, allow_null=True, allow_blank=True
    )
    closureComments = serializers.CharField(
        required=False, allow_null=True, allow_blank=True
    )
    closedBy = serializers.CharField(required=False, allow_null=True, allow_blank=True)
    mobileNumber = serializers.CharField()

    def validate_closureDate(self, closureDate):
        if closureDate:
            try:
                datetime.strptime(closureDate, DATE_FORMAT)
                return closureDate
            except (ValueError, TypeError):
                raise ValidationError(
                    detail=f"closureDate should of format {DATE_FORMAT}",
                    code="invalid_closureDate",
                )

        return closureDate

    def validate_category(self, category):
        if not category in ["Service Request"]:
            raise ValidationError(
                detail="Category should be `Service Request`",
                code="invalid_category",
            )
        return category

    def validate_channelId(self, channelId):
        if not channelId == "DPA":
            raise ValidationError(
                detail="channelId should be `DPA`",
                code="invalid_channelId",
            )
        return channelId

    def validate_mobileNumber(self, mobileNumber):
        return mobileNumber.replace("+", "")

    def validate_caseStatus(self,caseStatus):
        if "cancel" in caseStatus.lower():
            return UTTER_SR_STATUS_CANCEL

        elif "complete" in caseStatus.lower():
            return UTTER_SR_STATUS_COMPLETE

        else:
            raise ValidationError(
                detail="caseStatus Can only be cancel or complete",
                code="invalid_caseStatus",
            )


def set_user_slots(data: dict):
    mobileNumber = data.get("mobileNumber")

    TrackerStore.set_slot(tenant, mobileNumber, slot_sr_CIF=data.get("CIF"))
    TrackerStore.set_slot(tenant, mobileNumber, slot_sr_category=data.get("category"))
    TrackerStore.set_slot(tenant, mobileNumber, slot_sr_subject=data.get("subject"))
    TrackerStore.set_slot(tenant, mobileNumber, slot_sr_channelId=data.get("channelId"))
    TrackerStore.set_slot(tenant, mobileNumber, slot_sr_caseId=data.get("caseId"))
    TrackerStore.set_slot(tenant, mobileNumber, slot_sr_caseStatus=data.get("caseStatus"))
    TrackerStore.set_slot(tenant, mobileNumber, slot_sr_closureDate=data.get("closureDate"))
    TrackerStore.set_slot(tenant, mobileNumber, slot_sr_closureComments=data.get("closureComments"))
    TrackerStore.set_slot(tenant, mobileNumber, slot_sr_closedBy=data.get("closedBy"))
    TrackerStore.set_slot(tenant, mobileNumber, channel_code=CHANNEL_CODE)

@APILogger.api_logger("push_service_request_status_message_callback")
def callback(request, *args, **kwargs):
    logger.debug(f"Push service request status message payload {request.data}")

    header_serializer = ServiceRequestStatusHeaderSerializer(data=request.headers)
    header_serializer.is_valid(raise_exception=True)

    serializer = ServiceRequestStatusPayloadSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    requestuuid = header_serializer.validated_data.get("requestUuid")
    data = serializer.validated_data
    logger.info(f"Recieved push notification request for {requestuuid}")

    set_user_slots(data)
    logger.debug(f"Set to user slots")

    # API Logging
    api_log = kwargs["api_log"]
    api_log.channel_id = data.get("mobileNumber")
    api_log.request_id = requestuuid

    try:
        db_status = (
            "cancel"
            if "cancel" in serializer.initial_data.get("caseStatus")
            else "complete"
        )
        update_sr_case(data.get("caseId"), db_status)
        dispatch_utter(data.get("mobileNumber"),data.get("caseStatus"))
        logger.debug("Message sent successfully")
        return Response(
            {"error_code": "000", "message": "Push message sent to karix successfully"},
            status=status.HTTP_200_OK,
        )
    except RequestException as e:
        logger.debug(f"Exception had occurred {e} with code sent as 502")
        return Response(
            {"error_code": "502", "message": "Karix API Failure"},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    except Exception as e:
        logger.debug(f"Exception had occurred {e} with code sent as 500")
        return Response(
            {"error_code": "500", "message": "Something went wrong"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            
        )
