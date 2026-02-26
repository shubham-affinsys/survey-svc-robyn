from rest_framework import status
from rest_framework.response import Response
from onboarding.helpers.v1.application_utils import get_latest_version_application
from onboarding.models import ProductMapping
from onboarding.helpers.v1.database_misc import generic_filter
from onboarding.helpers.v1.product_utils import filter_products_with_statement
import logging

logger = logging.getLogger(__name__)

tenant = "bbmaster"

def callback(request, **kwargs):
    data = request.data
    if "internal_reference" in data:
        application_data = get_latest_version_application(internal_reference=data["internal_reference"], tenant=tenant)
        if not application_data:
            logger.warning("No application data found for the provided internal reference.")
            return Response(
                {"status": "error", "message": "No application data found."},
                status=status.HTTP_404_NOT_FOUND
            )
        data["product_key"] = application_data["product_key"]
        data["product_name"] = application_data["product_name"]
        data["product_channel"] = application_data["onboarding_channel"]
        selectables = {
            "id": "id",
            "product_key": "product_key",
            "product_name": "product_name",
        }
        filters = {
            "tenant": "bbmaster",
            "product_category": "etb",
            "product_channel": data["product_channel"],
            "product_key": {"not": data["product_key"]},
            "product_name": {"not": data["product_name"]}
        }
        filter_paths = {
            "tenant": "tenant",
            "product_key": "product_key",
            "product_channel": "product_channel",
            "product_name": "product_name",
            "product_category": "product_metadata->>product_category"
        }
        statement = generic_filter(
            model = ProductMapping,
            selectables=selectables,
            filters=filters,
            filter_paths=filter_paths
        )
        b = filter_products_with_statement(statement, tenant)
        resp = {
            "products": b,
            "status": "success"
        }
        return Response(resp, status=status.HTTP_200_OK)
    else:
        logger.warning("Invalid data received or missing 'internal_reference'.")
        return Response(
            {"status": "error", "message": "Invalid input or missing 'internal_reference'."},
            status=status.HTTP_400_BAD_REQUEST
        )