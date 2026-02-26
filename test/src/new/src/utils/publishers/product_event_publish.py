import logging
from onboarding.helpers.v1.config.publish_product import publish_product_amqp
from lib.exception_handling import StandardException
from rest_framework import status
from rest_framework import serializers

logger = logging.getLogger(__name__)

class PreferencesSerializer(serializers.Serializer):
    maximum_interest_rate = serializers.FloatField()
    minimum_interest_rate = serializers.FloatField()
    maximum_penalty_interest_rate = serializers.FloatField()
    minimum_penalty_interest_rate = serializers.FloatField()
    maximum_penalty_principal_rate = serializers.FloatField()
    minimum_penalty_principal_rate = serializers.FloatField()

class LoanProductSerializer(serializers.Serializer):
    end_date = serializers.IntegerField()
    loan_code = serializers.CharField()
    loan_desc = serializers.CharField()
    loan_name = serializers.CharField()
    loan_type = serializers.CharField()
    maximum_interest_rate = serializers.FloatField()
    minimum_interest_rate = serializers.FloatField()

class StatusDefinitionSerializer(serializers.Serializer):
    status_code = serializers.CharField()
    status_name = serializers.CharField()
    overdue_days = serializers.CharField(allow_blank=True)
    is_base_status = serializers.BooleanField()
    status_sequence = serializers.IntegerField()
    is_closed_status = serializers.BooleanField()
    is_writeoff_status = serializers.BooleanField()
    curr_disabled_flags = serializers.ListField(child=serializers.CharField(), required=False)
    is_escalation_status = serializers.BooleanField()
    is_first_overdue_status = serializers.BooleanField()
    is_accruals_suspended_status = serializers.BooleanField()
    is_interest_accrual_reversal_status = serializers.BooleanField()
    is_penalty_interest_reversal_status = serializers.BooleanField()
    is_penalty_principal_reversal_status = serializers.BooleanField()

class AccountingEntryDefinitionSerializer(serializers.Serializer):
    event = serializers.CharField()
    # rec_no = serializers.IntegerField()
    tenant = serializers.CharField()
    account = serializers.CharField(required=False)
    # account_label = serializers.CharField()
    cc_code = serializers.CharField(allow_null=True)
    location = serializers.CharField()
    is_active = serializers.BooleanField(required=False)
    basis_amount = serializers.FloatField(allow_null=True)
    customer_alert = serializers.BooleanField(required=False)
    transaction_code = serializers.CharField()
    debit_credit_index = serializers.CharField(required=False)
    transaction_component = serializers.CharField()

class ProductMetadataSerializer(serializers.Serializer):
    status = serializers.CharField()
    end_date = serializers.CharField()
    loan_code = serializers.CharField()
    loan_name = serializers.CharField()
    loan_type = serializers.CharField()
    start_date = serializers.CharField()
    preferences = PreferencesSerializer()
    auto_closure = serializers.BooleanField()
    loan_product = LoanProductSerializer()
    max_int_rate = serializers.FloatField()
    max_loan_amt = serializers.FloatField()
    min_int_rate = serializers.FloatField()
    min_loan_amt = serializers.FloatField()
    reminder_days = serializers.IntegerField()
    reminder_time = serializers.IntegerField()
    rounding_method = serializers.CharField()
    processing_rules = serializers.DictField(allow_null=True, required=False)
    product_category = serializers.CharField()
    accrual_frequency = serializers.CharField()
    holiday_processing = serializers.CharField()
    status_definitions = StatusDefinitionSerializer(
        many=True, required=False, allow_null=True, default=list
    )
    product_description = serializers.CharField()
    # accounting_entry_definitions = AccountingEntryDefinitionSerializer(
    #     many=True, required=False, allow_null=True, default=list
    # )
    accounting_entry_definitions_db = AccountingEntryDefinitionSerializer(
        many=True, required=False, allow_null=True, default=list
    )
    retail_product_category = serializers.CharField(required=False, allow_null=True)
    account_currency = serializers.CharField(required=False, allow_null=True)
    applicable_gender = serializers.CharField(required=False, allow_null=True)
    nationality = serializers.CharField(required=False, allow_null=True)

class SchemeDescriptionSerializer(serializers.Serializer):
    features = serializers.ListField(
        child=serializers.CharField(),
        required=False
    )
    description = serializers.CharField(required=False)
class DocumentRequiredSerializer(serializers.Serializer):
    icon = serializers.CharField()
    label = serializers.CharField()

class PayloadSerializer(serializers.Serializer):
    event_type = serializers.ChoiceField(choices=["CREATE", "UPDATE", "DELETE"])
    product_key = serializers.CharField(max_length=100)
    product_name = serializers.CharField(max_length=255)
    product_icon_path = serializers.CharField(max_length=255, required=False, allow_blank=True)
    product_channel = serializers.CharField(max_length=100)
    scheme_description = SchemeDescriptionSerializer(required=False)
    documents_required = serializers.ListField(
        child=DocumentRequiredSerializer(),
        required=False
    )
    action_perform_by = serializers.CharField(max_length=100, required=False)
    action_perform_by_user_id = serializers.CharField(max_length=100, required=False)
    action_perform_by_provider = serializers.CharField(max_length=100, required=False)
    action_perform_timestamp = serializers.CharField(max_length=100, required=False)
    product_metadata = ProductMetadataSerializer()


def publish_product_event(payload: dict, event_type: str, tenant: str = "bbmaster") -> bool:
    try:
        if event_type not in ["UPDATE", "CREATE", "DELETE"]:
            logger.error(f"Cannot Publish the event, Invalid event type: {event_type}")
            return False

        payload["event_type"] = event_type

        if "product_metadata" in payload:
            metadata_serializer = ProductMetadataSerializer(data=payload["product_metadata"])
            if not metadata_serializer.is_valid():
                logger.error(f"Invalid Product Metadata: {metadata_serializer.errors}")
                raise StandardException(
                    message="Invalid product metadata",
                    status_code=status.HTTP_400_BAD_REQUEST,
                    details=metadata_serializer.errors,
                )
        
            payload["product_metadata"] = metadata_serializer.validated_data

        serializer = PayloadSerializer(data=payload)
        if not serializer.is_valid():
            logger.error(f"Invalid Payload: {serializer.errors}")
            raise StandardException(
                message="Invalid product event payload",
                status_code=status.HTTP_400_BAD_REQUEST,
                details=serializer.errors,
            )

        validated_payload = serializer.validated_data
        validated_payload["method"] = "onboarding_product"

        logger.info(f"----Validated Payload: {validated_payload}----")

        # Publish using AMQP
        publish_product_amqp(validated_payload, tenant)
        logger.info(f"Successfully published {event_type} event for product {validated_payload.get('product_key')}")

        return True

    except StandardException as se:
        logger.error(f"StandardException while publishing event: {se}")
        raise

    except Exception as e:
        logger.exception("Unexpected error occurred while publishing product event")
        raise StandardException(
            message="Unexpected error occurred while publishing product event",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            details=str(e),
        )
