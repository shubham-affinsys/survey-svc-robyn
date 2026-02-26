from rest_framework import status
from rest_framework.response import Response
from onboarding.helpers.v1.application_utils import get_latest_version_application

import logging

logger = logging.getLogger(__name__)

tenant = "bbmaster"


def callback(request, **kwargs):
    internal_reference = request.query_params.get("internal_reference")
    if internal_reference:
        application_data = get_latest_version_application(internal_reference=internal_reference, tenant=tenant)
        if not application_data:
            logger.warning("No application data found for the provided internal reference.")
            return Response(
                {"status": "error", "message": "No application data found."},
                status=status.HTTP_404_NOT_FOUND
            )
        additional_data = application_data.get("additional_data", {})
        if not additional_data:
            logger.warning("No additional data found in the application.")
            return Response(
                {"status": "error", "message": "No additional data found."},
                status=status.HTTP_404_NOT_FOUND
            )
        data = application_data.get("data", {})
        first_name = data.get("personal_information", {}).get("first_name", {}).get("value", "")
        middle_name = data.get("personal_information", {}).get("middle_name", {}).get("value", "")
        last_name = data.get("personal_information", {}).get("last_name", {}).get("value", "")
        id_type = data.get("otp_test", {}).get("primary_id_type", {}).get("value", "").get("label", "")
        kra_pin = data.get("personal_information", {}).get("kra_pin", {}).get("value", "")
        id_number = application_data.get("common_data", {}).get("id_value", {}).get("value", "")
        nid_serial_number = data.get("otp_test", {}).get("nid_serial_number", {}).get("value", "")
        primary_product = application_data.get("product_name", "")
        if not primary_product:
            logger.warning("No primary product found in the application.")
            return Response(
                {"status": "error", "message": "No primary product found."},
                status=status.HTTP_404_NOT_FOUND
            )
        secondary_products = ", ".join(additional_data.get("secondary_products", []))

        res = {
            "first_name": first_name,
            "middle_name": middle_name,
            "last_name": last_name,
            "id_type": id_type,
            "id_number": id_number,
            "nid_serial_number": nid_serial_number,
            "kra_pin": kra_pin,
            "primary_product": primary_product,
            "secondary_products": secondary_products
        }
        logger.info(f"Response data: {res}")
        return Response(res, status=status.HTTP_200_OK)
    else:
        logger.warning("Invalid data received or missing 'internal_reference'.")
        return Response(
            {"status": "error", "message": "Invalid input or missing 'internal_reference'."},
            status=status.HTTP_400_BAD_REQUEST
        )
