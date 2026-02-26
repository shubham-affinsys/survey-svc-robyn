import logging
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
tenant = "bbmaster"

def callback(request, **kwargs):
    try:
        logger.info(request.data)

        data = request.data
        output = {"amount" : 100000,
                  "currency" : "USD",
                  "message" : "Customer is eligible for a pre-approved loan of up to USD 100,000."
                  }
        return Response(output)

    except Exception as e:
        return Response({"status": "Failed",
                         "message": "Failed to fetch offer"},
                        status = status.HTTP_400_BAD_REQUEST)

