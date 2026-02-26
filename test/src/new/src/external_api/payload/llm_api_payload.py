import logging
import uuid
from lib.exception_handling import StandardException
from rest_framework import status

logger = logging.getLogger(__name__)


def llm_api_payload(data: dict, identity: dict) -> tuple:
    if data and type(data) is dict:
        if data.get("template"):
            payload = {
                "tenant": data['tenant'],
                # "category": data['category'],
                "base64_pdf": data['base64_pdf'],
                "template": data['template']
            }
        else:
            payload = {
                "tenant": data['tenant'],
                "category": data['category'],
                "base64_pdf": data['base64_pdf']
            }
        headers = {'Cookie': f'tenant={identity["tenant"]}',
                   'Content-Type': 'application/json',
                   'Bb-User-Id': identity['request_by_uuid'],
                   'Bb-Username': identity['request_by_username']
                   }
        request_id = str(uuid.uuid4())
        return payload, request_id, headers
    else:
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
