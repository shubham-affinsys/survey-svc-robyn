import json
import time
import logging
import requests
from rest_framework.response import Response
from metadata.client import get_journey_conf

logger = logging.getLogger(__name__)
TENANT = "mashreqdev"
BASE_URL = "http://bud-core-llm-svc-svc:6334"
HTTP_TIMEOUT = 60

def list_repo_docs():
    try:
        resp = requests.get(
            f"{BASE_URL}/llm/upload/",
            headers={
                "Content-Type": "application/json",
                "Cookie": f"tenant={TENANT}",
            },
            params={"no_pagination": True},
            timeout=HTTP_TIMEOUT,
        )
        resp.raise_for_status()
        return resp.json()
    except Exception:
        logger.exception("Repo fetch failed")
        return []

def callback(request, **kwargs):
    try:
        data = list_repo_docs()
        
        if data:
            return Response(data, 200)

        return Response({"results": "Could not fetch documents"}, 500)

    except Exception:
        logger.exception("Unhandled error in callback")
        return Response({"error": "Internal Server Error"}, status=500)