import logging
from rest_framework import status
from rest_framework.response import Response
import math

logger = logging.getLogger(__name__)
tenant = "bbmaster"

def callback(request, **kwargs):
    try:
        logger.info(request.data)

        data = request.data

        parsed_data = {item["id"]: item["value"] for item in data["raw_data"]}
        logger.debug(f"Transformed Data---->\n{parsed_data}")
        return Response(parsed_data)

    except Exception as e:
        logger.error(f"Error while transforming response for the LLM Template response")
        logger.error(f"Error---->\n{e}")

        return Response({"status": "Failed",
                         "message": "Error while transforming API response for LLM Template response"},
                        status = status.HTTP_400_BAD_REQUEST)

