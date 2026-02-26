import importlib
from functools import partial
from requests import RequestException
from datetime import datetime
import logging, json, os
import enum

from rest_framework.response import Response
from rest_framework import status
from rest_framework import serializers
from rest_framework.exceptions import ValidationError


from ..utils.bb_utility_methods import get_env_or_default, is_int, customize_amount
from ..utils import TENANT
from .push_service_request_status_message_callback import dispatch_utter
from core.utils.tracker import TrackerStore

logger = logging.getLogger(__name__)
logger.setLevel(get_env_or_default("LOGLEVEL", "DEBUG"))

UTTER_AF_RESUME_APPLICATION = get_env_or_default(
    "UTTER_AF_RESUME_APPLICATION", "utter_3x1_resume_application_dev"
)

UTTER_SIA_ATM_NOTIFICATION = get_env_or_default("UTTER_SIA_ATM_NOTIFICATION", "utter_sia_atm_notification_dev")

UTTER_AF_RESUME_CONTRACT = get_env_or_default(
    "UTTER_AF_RESUME_CONTRACT", "utter_3x1_resume_contract_dev"
)

UTTER_AF_PAYMENT_SUCCESS = get_env_or_default(
    "UTTER_AF_PAYMENT_SUCCESS", "utter_3x1_downpayment_success_dev"
)

UTTER_AF_PAYMENT_FAILED = get_env_or_default(
    "UTTER_AF_PAYMENT_FAILED", "utter_3x1_downpayment_failed_dev"
)

UTTER_GENERIC_TANLA_TEMPLATE = get_env_or_default(
    "UTTER_GENERIC_TANLA_TEMPLATE", "utter_generic_tanla_template"
)

UTTER_EMI_DEFERMENT_NOTIFICATION = get_env_or_default(
    "UTTER_EMI_DEFERMENT_NOTIFICATION", "utter_emi_deferment_notification"
)

CHANNEL_CODE = "whatsapprcm"
DATE_FORMAT = get_env_or_default(
    "TRIGGER_NOTIFICATION_DATE_FORMAT", "%Y-%m-%dT%H:%M:%S"
)


class TriggerNotificationHeaderSerializer(serializers.Serializer):
    requestUuid = serializers.CharField(max_length=20, required=False, allow_null=True)
    serviceRequestVersion = serializers.CharField(
        max_length=3, required=False, allow_null=True
    )


class TriggerNotificationPayloadSerializer(serializers.Serializer):
    channel_id = serializers.CharField()
    consumer = serializers.CharField()
    mobileNumber = serializers.CharField()
    message_date_time = serializers.DateTimeField(format="%Y-%m-%dT%H:%M:%S")
    triggerNotification = serializers.CharField()
    useTemplateText = serializers.BooleanField()
    messageText = serializers.CharField(required=False, allow_null=True)
    additionalDetails = serializers.JSONField(required=False, allow_null=True)

    def validate_channel_id(self, channel_id):
        if not channel_id == "DPA":
            raise ValidationError(
                detail="channel_id should be `DPA`",
                code="invalid_channel_id",
            )
        return channel_id

    def validate_consumer(self, consumer):
        if consumer not in ["Finnone","ATM"]:
            raise ValidationError(
                detail="Invalid consumer",
                code="invalid_consumer"
            )
        return consumer

    def validate_mobileNumber(self, mobileNumber):
        mobileNumber = mobileNumber.replace("+", "")
        if not is_int(mobileNumber) or len(mobileNumber) < 7 or len(mobileNumber) > 15:
            raise ValidationError(
                detail="Invalid Mobile Number",
                code="invalid_mobileNumber"
            )
        return mobileNumber

    # def validate_messageDateTime(self, messageDateTime):
    #     if messageDateTime:
    #         try:
    #             datetime.strptime(messageDateTime, DATE_FORMAT)
    #             return messageDateTime
    #         except (ValueError, TypeError):
    #             raise ValidationError(
    #                 detail=f"messageDateTime should of format {DATE_FORMAT}",
    #                 code="invalid_message_date_time",
    #             )

    #     return messageDateTime

    def validate_triggerNotification(self, triggerNotification):
        
        logger.debug(f"in validate triggerNotification --> {triggerNotification}")
        if triggerNotification not in ["SIA_ATM_NOTIFICATION", "AF_RESUME_APPLICATION", "AF_RESUME_CONTRACT", "AF_PAYMENT_SUCCESS", "AF_PAYMENT_FAILED", 
                                       "GENERIC_TANLA_TEMPLATE", "EMI_DEFERMENT_NOTIFICATION"]:
            raise ValidationError(
                detail="Invalid triggerNotification",
                code="invalid_triggerNotification"
            )

        return triggerNotification

    def validate_additionalDetails(self, additionalDetails):
        try:
            json.loads(json.dumps(additionalDetails))
            return json.dumps(additionalDetails)
        except ValueError as e:
            raise ValidationError(
                detail="additionalDetails field should be a valid json object",
                code="invalid_additionalDetails",
            )


def set_user_slots(data: dict):
    mobileNumber = data.get("mobileNumber")
    logger.debug(f"data set : {data}") 
    TrackerStore.set_slot(
        TENANT,
        mobileNumber,
        slot_transaction_reference_number=data.get("transactionReferenceNumber"),
        slot_cust_name = data.get("name")
    )


def callback(request, *args, **kwargs):
    logger.debug(f"Push service request status message payload {request.data}")

    header_serializer = TriggerNotificationHeaderSerializer(data=request.headers)
    header_serializer.is_valid(raise_exception=True)

    serializer = TriggerNotificationPayloadSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    requestuuid = header_serializer.validated_data.get("requestUuid")
    data = serializer.validated_data
    logger.info(f"Recieved push notification request for {requestuuid}")

    logger.debug(f"Set to user slots")
    utter_to_be_sent = ""

    triggerNotification = data.get("triggerNotification")

    additionalDetails = json.loads(serializer.validated_data.get("additionalDetails"))

    if triggerNotification == "AF_RESUME_APPLICATION":
        utter_to_be_sent = UTTER_AF_RESUME_APPLICATION
        data = {"name": "Customer", "mobileNumber": data.get("mobileNumber")}
        set_user_slots(data)

    elif triggerNotification == "AF_RESUME_CONTRACT":
        utter_to_be_sent = UTTER_AF_RESUME_CONTRACT

        
    elif triggerNotification == "SIA_ATM_NOTIFICATION":
        utter_to_be_sent = UTTER_SIA_ATM_NOTIFICATION
        
    elif triggerNotification == "AF_PAYMENT_SUCCESS":
        utter_to_be_sent = UTTER_AF_PAYMENT_SUCCESS
        if additionalDetails:
            if "transactionReferenceNumber" in additionalDetails:
                data = {
                    "mobileNumber": data.get("mobileNumber"),
                    "transactionReferenceNumber": additionalDetails[
                        "transactionReferenceNumber"
                    ],
                }
                set_user_slots(data)
            else:
                return Response(
                    {"message": "transactionReferenceNumber is missing."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
        else:
            return Response(
                {"message": "additionalDetails missing"}, status=status.HTTP_400_BAD_REQUEST
            )
    
    elif triggerNotification == "EMI_DEFERMENT_NOTIFICATION":
        utter_to_be_sent = UTTER_EMI_DEFERMENT_NOTIFICATION
        if additionalDetails:
            missing = [key for key in ["murabahaNumber", "emiAmount", "dueDate", "status", "financeType"] if key not in additionalDetails]
            if not missing:
                TrackerStore.set_slot(
                    TENANT,
                    data.get("mobileNumber"),
                    slot_finance_type=additionalDetails["financeType"],
                    slot_murabaha_number=additionalDetails["murabahaNumber"],
                    slot_emi_amount = "AED " + customize_amount(additionalDetails["emiAmount"]),
                    slot_due_date = additionalDetails["dueDate"],
                    slot_status = additionalDetails["status"],
                )
            else:
                return Response(
                    {"message": ", ".join(missing) + " key(s) missing"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
        else:
            return Response(
                {"message": "additionalDetails missing"}, status=status.HTTP_400_BAD_REQUEST
            )

    elif triggerNotification == "AF_PAYMENT_FAILED":
        utter_to_be_sent = UTTER_AF_PAYMENT_FAILED

    elif triggerNotification == "GENERIC_TANLA_TEMPLATE":
        utter_to_be_sent = UTTER_GENERIC_TANLA_TEMPLATE

    logger.debug(f"additionalDetails --> {additionalDetails}")

    try:
        dispatch_utter(channel_id=data.get("mobileNumber"), utter_name=utter_to_be_sent)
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
