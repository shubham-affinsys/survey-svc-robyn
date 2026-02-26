from datetime import datetime

import pytz
from lib.exception_handling import StandardException
from rest_framework import status
import logging
import uuid

logger = logging.getLogger(__name__)


def clarify_name_nat_payload(data: dict) -> tuple:
    if data and type(data) is dict:
        request_id = str(uuid.uuid4())[:10]
        payload = {
            "refresh": True,
            "WlMatch": {
                "query": {
                    "ruleName": "WL_NAME_ID_NAT",
                    "fields": [
                        {
                            "name": "name",
                            "value": data.get("name")
                        },
                        {
                            "name": "nationality",
                            "value": data.get("nationality")
                        }

                    ]

                }
            }
        }

        return payload, request_id
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
