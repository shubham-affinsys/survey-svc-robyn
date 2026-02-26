import logging
from rest_framework import status
from rest_framework.response import Response
import requests

def callback(request, **kwargs):
    logger = logging.getLogger(__name__)
    logger.debug(f"Request data: {request.data}")
    logger.debug(f"KWARGS: {kwargs}")

    data = request.data
    try:
        amount = data['principal']
        currency = data['currency']
        payload = {'charge_codes': ['STL_KATS', 'CHG1'], 'amount': amount, 'user_category': '0', 'currency': 'PGK', 'cashback_code': '', 'merchant_id': 'KyR6E3ZSTLzS1vmdwLDVzg'}
        logger.info(f"Payload: {payload}")

        response = requests.post('http://bud-core-charges-svc-svc:8514/charges/compute/', headers={
            "Cookie": "tenant=bbmaster"
        }, json=payload, timeout=30)
        resp = response.json()
        if "charges" in resp:
            logger.info(f"Charges computed successfully: {resp['charges']}")
            charges = [charge for charge in resp['charges'].values()]
            resp['charges'] = charges

        return Response(resp, status=status.HTTP_200_OK)
    except KeyError as e:
        logger.error(f"KeyError: {e}")
        return Response({"error": "Invalid input data"}, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        logger.error(f"Exception: {e}")
        return Response({"error": "An error occurred while processing the request"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)