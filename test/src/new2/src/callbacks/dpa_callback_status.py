import os
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework import status
from rest_framework import serializers
from datetime import datetime
import json
import logging

from ..utils.bb_utility_methods import send_message_on_user_behalf
from core.utils.tracker import TrackerStore

TENANT = os.getenv("TENANT", "dib")
logger = logging.getLogger(__name__)


class CallbackHeaderSerializer(serializers.Serializer):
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


class CallbackDataSerializer(serializers.Serializer):
    channel_id = serializers.CharField(max_length=15)
    message_date_time = serializers.DateTimeField(format="%Y-%m-%dT%H:%M:%S")
    correlation_id = serializers.UUIDField()
    message = serializers.CharField(max_length=500)
    error_code = serializers.CharField(max_length=3)
    task_concluded = serializers.CharField(max_length=225)
    additionalDetails = serializers.JSONField(required=False, allow_null=True)

    def validate_error_code(self, error_code):
        if error_code not in ["000", "888", "201"]:
            raise ValidationError(
                detail="Invalid Error code passed",
                code="invalid_error_code",
            )
        return error_code

    def validate_task_concluded(self, task_concluded):
        if task_concluded not in ["upload_documents", "payment_processed"]:
            raise ValidationError(
                detail="Invalid task passed",
                code="invalid_task_concluded",
            )
        return task_concluded

    def validate_channel_id(self, channel_id):
        if not channel_id.isnumeric():
            raise ValidationError(
                detail="channel id should be valid mobile number with country code",
                code="invalid_channel_id",
            )
        return channel_id

    def validate_additionalDetails(self, additionalDetails):
        try:
            print(f"additionalDetails ---> {additionalDetails}")
            json.loads(json.dumps(additionalDetails))
            return json.dumps(additionalDetails)
        except ValueError as e:
            raise ValidationError(
                detail="additionalDetails field should be a valid json object",
                code="invalid_additionalDetails",
            )


def callback(request, *arg, **kwargs):
    logger.debug("Callback Triggered ")

    header_serializer = CallbackHeaderSerializer(data=request.headers)
    header_serializer.is_valid(raise_exception=True)
    logger.debug(f"Callback Headers {header_serializer.validated_data}")

    data_serializer = CallbackDataSerializer(data=request.data)
    data_serializer.is_valid(raise_exception=True)
    logger.debug(f"Callbackh Body {data_serializer.validated_data}")

    channel_id = data_serializer.validated_data.get("channel_id", "")
    correlation_id_from_api = request.data.get("correlation_id", "")

    slot_uae_pgs_callback_details = {}
    additionalDetails = {}
    # Check if the user session has
    if TrackerStore.get_slot(TENANT, channel_id, "slot_transaction_id"):
        if correlation_id_from_api.replace("-", "") == TrackerStore.get_slot(
            TENANT, channel_id, "slot_transaction_id"
        ):
            slot_callback_received = ""
            error_code_from_api = data_serializer.validated_data.get("error_code")
            task_concluded = data_serializer.validated_data.get("task_concluded")
            slot_payment_processed = ""
            if task_concluded == "upload_documents":

                if error_code_from_api == "000":
                    slot_callback_received = "yes"

                elif error_code_from_api == "888":
                    slot_callback_received = "api_error"

                else:
                    slot_callback_received = "no_update"
                    return Response(
                        {"message": "Invalid Error Code."},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

            elif task_concluded == "payment_processed":
                slot_uae_pgs_callback_details = json.loads(
                    data_serializer.validated_data.get("additionalDetails")
                )
                required_tags = {
                    "pp_Amount",
                    "pp_BankID",
                    "pp_BillReference",
                    "pp_MerchantID",
                    "pp_Password",
                    "pp_TxnCurrency",
                    "pp_TxnDateTime",
                    "pp_AuthCode",
                    "pp_TxnRefNo",
                }
                missing_tags = required_tags - set(slot_uae_pgs_callback_details.keys())
                if missing_tags:
                    return Response(
                        {"message": f" ,".join(missing_tags) + " tag(s) missing."},
                        status=status.HTTP_400_BAD_REQUEST,
                    )
                else:
                    if error_code_from_api in ["000", "201", "888"]:
                        slot_callback_received = "yes"
                        slot_payment_processed = error_code_from_api
                        if error_code_from_api == "888":
                            slot_callback_received = "api_error"
                    else:
                        slot_callback_received = "no_update"
                        return Response(
                            {"message": "Invalid error_code passed"},
                            status=status.HTTP_400_BAD_REQUEST,
                        )

            if slot_payment_processed:
                TrackerStore.set_slot(
                    TENANT, channel_id, slot_payment_processed=slot_payment_processed
                )

            if slot_uae_pgs_callback_details:
                TrackerStore.set_slot(
                    TENANT,
                    channel_id,
                    slot_uae_pgs_callback_details=slot_uae_pgs_callback_details,
                )

            TrackerStore.set_slot(
                TENANT, channel_id, slot_callback_received=slot_callback_received
            )
            send_message_on_user_behalf(channel_id,"query_timeout")
            return Response({"message": "callback received"}, status=status.HTTP_200_OK)

        else:
            return Response(
                {"message": "Invalid Corelation ID"}, status=status.HTTP_400_BAD_REQUEST
            )

    else:
        return Response(
            {"message": "Invalid Channel ID"}, status=status.HTTP_400_BAD_REQUEST
        )
