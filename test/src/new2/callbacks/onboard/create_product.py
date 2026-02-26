import logging
from onboarding.helpers.v1.product_utils.postgresql.create_product_helper import create_product_helper
from ...utils.publishers.product_event_publish import publish_product_event
from rest_framework.response import Response
from rest_framework import status


logger = logging.getLogger(__name__)

def to_bool(value):
    if isinstance(value, str):
        if value.lower() == "true":
            return True
        if value.lower() == "false":
            return False
    return value


def normalize_rounding(value):
    if isinstance(value, str):
        return value.upper()
    return value


def normalize_frequency(value):
    mapping = {
        "Daily": "D",
        "Monthly": "M",
        "Weekly": "W",
        "Yearly": "Y",
    }
    return mapping.get(value, value)


def normalize_holiday(value):
    mapping = {
        "Before Weekend": "B",
        "After Weekend": "A",
    }
    return mapping.get(value, value)


def transform_product_metadata(metadata: dict) -> dict:
    """
    Clean and normalize product_metadata payload.
    """
    if not metadata:
        return metadata

    cleaned = {}

    for k, v in metadata.items():
        if isinstance(v, dict):
            cleaned[k] = transform_product_metadata(v)
        elif isinstance(v, list):
            cleaned[k] = [transform_product_metadata(i) if isinstance(i, dict) else to_bool(i) for i in v]
        else:
            cleaned[k] = to_bool(v)

    if "rounding_method" in cleaned:
        cleaned["rounding_method"] = normalize_rounding(cleaned["rounding_method"])

    if "accrual_frequency" in cleaned:
        cleaned["accrual_frequency"] = normalize_frequency(cleaned["accrual_frequency"])

    if "holiday_processing" in cleaned:
        cleaned["holiday_processing"] = normalize_holiday(cleaned["holiday_processing"])

    if "loan_product" in cleaned:
        cleaned["loan_product"]["rounding_method"] = normalize_rounding(
            cleaned["loan_product"].get("rounding_method", "")
        )
        cleaned["loan_product"]["auto_closure_after_repayments"] = to_bool(
            cleaned["loan_product"].get("auto_closure_after_repayments", False)
        )

    if "processing_rules" in cleaned:
        cleaned["processing_rules"]["rounding_method"] = normalize_rounding(
            cleaned["processing_rules"].get("rounding_method", "")
        )
        cleaned["processing_rules"]["auto_closure_after_repayments"] = to_bool(
            cleaned["processing_rules"].get("auto_closure_after_repayments", False)
        )
    
    if "status_definitions" in cleaned and isinstance(cleaned["status_definitions"], list):
        for status in cleaned["status_definitions"]:
            if "overdue_days" in status:
                try:
                    status["overdue_days"] = int(status["overdue_days"])
                except (ValueError, TypeError):
                    status["overdue_days"] = 0  

    return cleaned


def callback(request, **kwargs):
    """
    Wrapper callback: cleans payload, then calls cdef callback():
    passore helper.
    """
    try:
        body = request.data
        metadata = body.get("product_metadata", {})

        cleaned_metadata = transform_product_metadata(metadata)
        body["product_metadata"] = cleaned_metadata
        
        user = getattr(request.user, "username", None)
        body["product_metadata"]["created_by"] = user

        logger.info("Cleaned product payload: %s", body)
        resp = create_product_helper(body, tenant=kwargs.get("tenant"))
        if resp.get("status") == "success":
            try:
                publish_product_event(
                    payload=body,
                    event_type="CREATE",
                    tenant=kwargs.get("tenant", "bbmaster")
                )
            except Exception as e:
                logger.error(f"Error publishing product create event: {e}", exc_info=True)
        return Response(resp, status=status.HTTP_201_CREATED)

    except Exception as e:
        logger.error("Error transforming payload: %s", e, exc_info=True)
        raise
 