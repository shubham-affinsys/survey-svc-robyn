import uuid
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework import status
from rest_framework import serializers
from requests import RequestException
import logging

from core.utils.tracker import TrackerStore

from ..utils import TENANT
from ..utils.bb_utility_methods import get_env_or_default
from ..utils.profile_db import get_attributes
from .push_service_request_status_message_callback import dispatch_utter

logger = logging.getLogger(__name__)
logger.setLevel(get_env_or_default("LOGLEVEL", "DEBUG"))


class SendNotificationIVRHeaderSerializer(serializers.Serializer):
    requestUuid = serializers.CharField(
        max_length=20, required=False, allow_null=True, allow_blank=True
    )
    serviceRequestVersion = serializers.CharField(
        max_length=3, required=False, allow_null=True, allow_blank=True
    )


class SendNotificationIVRPayloadSerializer(serializers.Serializer):
    ALLOWED_MESSAGES = {
        "AGENT_REDIRECT": get_env_or_default(
            "UTTER_AGENT_REDIRECT", "utter_service_request_push_status_1"
        )
    }
    mobileNumber = serializers.CharField()
    validateUserSubscription = serializers.BooleanField(
        help_text="If true, validate if user is subscribed. If false, skip validation."
    )
    messageId = serializers.CharField(
        max_length=100, help_text="Template ID to be sent. Example: AGENT_REDIRECT"
    )
    message = serializers.CharField(help_text="Completely constructed message content.")
    sourceChannel = serializers.ChoiceField(
        choices=["IWS","IVR", "CCM"],
        help_text="Source channel that calls DPA. Example: IVR or CCM",
    )

    def validate_mobileNumber(self, mobileNumber):
        return mobileNumber.replace("+", "")

    def validate_messageId(self, messageId):
        if not messageId in self.ALLOWED_MESSAGES:
            raise ValidationError(
                detail=f"The message ID provided is invalid",
                code="invalid_messageId",
            )
        return self.ALLOWED_MESSAGES[messageId]


def callback(request, *args, **kwargs):
    logger.debug(f"Push service request status message payload {request.data}")

    header_serializer = SendNotificationIVRHeaderSerializer(data=request.headers)
    header_serializer.is_valid(raise_exception=True)

    serializer = SendNotificationIVRPayloadSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    requestuuid = header_serializer.validated_data.get("requestUuid")
    data = serializer.validated_data
    mobileNumber = data["mobileNumber"]
    validateUserSubscription = data["validateUserSubscription"]

    user_attributes = get_attributes(TENANT, mobileNumber, "whatsapprcm")
    logger.debug(f"Fetched User attributes ====>{user_attributes}")
    
    user_subscription_status = user_attributes.get("is_subscribed")

    if validateUserSubscription and user_subscription_status is not True:
        return Response(
            {
                "statusCode": "400",
                "statusDescription": "user not subscribed",
                "notificationSent": False,
                "isCustomerSubscribed": False,
                "customerType": None,
            },
            status=status.HTTP_200_OK,
        )

    message = data["message"]

    logger.info(f"Recieved push notification request for {requestuuid}")

    # set_user_slots(data)
    logger.debug(f"Set to user slots")

    TrackerStore.set_slot_many(TENANT, mobileNumber, **{"slot_ivr_message": message})

    try:
        dispatch_utter(
            channel_id=data.get("mobileNumber"), utter_name=data.get("messageId")
        )
        logger.debug("Message sent successfully")
        return Response(
            {
                "statusCode": "000",
                "statusDescription": "Message sent to user",
                "notificationSent": True,
                "isCustomerSubscribed": True,
                "customerType": user_attributes.get("customer_type"),
            },
            status=status.HTTP_200_OK,
        )
    except RequestException as e:
        logger.debug(f"Exception had occurred {e} with code sent as 502")
        return Response(
            {"statusCode": "502", "statusDescription": "Karix API Failure"},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    except Exception as e:
        logger.debug(f"Exception had occurred {e} with code sent as 500")
        return Response(
            {"statusCode": "500", "statusDescription": "Something went wrong"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
