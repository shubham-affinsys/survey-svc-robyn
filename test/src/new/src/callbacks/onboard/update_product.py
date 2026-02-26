import logging
from onboarding.helpers.v1.product_utils.postgresql.update_product_helper import update_product_helper
from onboarding.helpers.v1.product_utils.postgresql.retrieve_product_helper import retrieve_product_helper
from ...utils.publishers.product_event_publish import publish_product_event
from rest_framework.response import Response
from rest_framework import status
from lib.exception_handling import StandardException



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
    Wrapper callback: cleans payload, validates status_definitions, then calls update_product_helper.
    """
    try:
        body = request.data
        metadata = body.get("product_metadata", {})
        route = body.get("route", "")

        cleaned_metadata = transform_product_metadata(metadata)
        body["product_metadata"] = cleaned_metadata

        # product_status = cleaned_metadata.get("status")
        # status_definitions = cleaned_metadata.get("status_definitions", [])

        logger.info(f"Retrieved product: {retrieve_product_helper(body.get('product_key'), tenant=kwargs.get('tenant'))}")
        product = retrieve_product_helper(body.get("product_key"), tenant=kwargs.get("tenant")) 

        product_created_by = product.get("product_metadata", {}).get("created_by", None)
        logger.info(f"Product created by: {product_created_by}")
        current_user = getattr(request.user, "username", None)
        logger.info(f"Current user: {current_user}")

        if route == "ACTIVE":
            if not current_user:
                raise StandardException(
                    detail="User authentication missing — cannot verify creator.",
                    status_code=status.HTTP_403_FORBIDDEN
                )

            if product_created_by and product_created_by == current_user:
                raise StandardException(
                    detail="Product creators cannot activate their own product.",
                    status_code=status.HTTP_403_FORBIDDEN
                )

            status_definitions = cleaned_metadata.get("status_definitions", []) 
            
            has_base = any(item.get("is_base_status") == True for item in status_definitions)
            has_closed = any(item.get("is_closed_status") == True for item in status_definitions)

            if not has_base or not has_closed:
                missing = []
                if not has_base:
                    missing.append("base status")
                if not has_closed:
                    missing.append("closed status")
                raise StandardException(
                    detail=f"Missing required statuses: {', '.join(missing)}",
                    status_code=status.HTTP_400_BAD_REQUEST
                )
            
            accounting_entry_definitions = cleaned_metadata.get("accounting_entry_definitions", [])
            accounting_entry_definitions_db = cleaned_metadata.get("accounting_entry_definitions_db", [])
            if (not any(entry.get("event") == "DISBURSAL" for entry in accounting_entry_definitions) or
                not any(entry.get("event") == "ACCRUAL" for entry in accounting_entry_definitions) or
                not any(entry.get("event") == "AUTO_REPAYMENT" for entry in accounting_entry_definitions) or
                not any(entry.get("event") == "MANUAL_REPAYMENT" for entry in accounting_entry_definitions)):
                raise StandardException(
                    detail="Accounting entries must include DISBURSAL, ACCRUAL, AUTO REPAYMENT, and MANUAL REPAYMENT events.",
                    status_code=status.HTTP_400_BAD_REQUEST
                )
            
            for entry in accounting_entry_definitions:
                entry["is_active"] = True
            for entry in accounting_entry_definitions_db:
                entry["is_active"] = True

            cleaned_metadata["accounting_entry_definitions"] = accounting_entry_definitions
            cleaned_metadata["accounting_entry_definitions_db"] = accounting_entry_definitions_db
            cleaned_metadata["status"] = "ACTIVE"
            body["product_metadata"] = cleaned_metadata

        logger.info("Validated and cleaned product payload: %s", body)

        resp = update_product_helper(body, tenant=kwargs.get("tenant"))
        if resp.get("status") == "success":
            try:
                publish_product_event(
                    payload=body,
                    event_type="UPDATE",
                    tenant=kwargs.get("tenant", "bbmaster")
                )
            except Exception as e:
                logger.error(f"Error publishing product update event: {e}", exc_info=True)

        return Response(resp, status=status.HTTP_200_OK)

    except StandardException:
        raise
    except Exception as e:
        logger.error("Error transforming payload: %s", e, exc_info=True)
        raise StandardException(
            detail="Failed to process product metadata",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
 