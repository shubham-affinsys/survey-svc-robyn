from rest_framework import serializers
import logging
from rest_framework.response import Response
from .accessory_check import get_accessory

from rest_framework import status

logger = logging.getLogger(__name__)
tenant = "bbmaster"


def callback(request, **kwargs):
    data = request.data
    logger.info(f"Request data: {data}")

    accessories = {
        "mobile_banking": [],
        "mobile_banking_dropdown": True,
        "internet_banking": [],
        "internet_banking_dropdown": True,
        "sms_alerts": [],
        "sms_alerts_dropdown": True,
        "statements": [],
        "statements_dropdown": True,
        "cheque_book": [],
        "cheque_book_dropdown": True,
        "debit_card": [],
        "debit_card_dropdown": True,
        "whizz_banking": [],
        "whizz_banking_dropdown": True,
    }

    products = data.get("etb_products", [])
    for product in products:
        val = product.get("value")
        logger.info(f"Product value: {val}")

        result = get_accessory(val)
        logger.info(f"Accessory check result: {result}")

        for key, is_enabled in result.items():
            if is_enabled == "yes":
                accessories[key].append({"label": product.get("label"), "value": val})
                accessories[f"{key}_dropdown"] = False

    logger.info(f"Final accessories: {accessories}")
    return Response(accessories, status=status.HTTP_200_OK)
