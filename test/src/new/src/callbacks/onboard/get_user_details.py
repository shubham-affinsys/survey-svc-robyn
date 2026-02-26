from rest_framework import status
from rest_framework.response import Response
import logging
from metadata.exceptions import StandardException as MetadataStandardException

logger = logging.getLogger(__name__)


def callback(request, **kwargs):
    user_id = request.headers.get("Bb-User-Id")
    username = request.headers.get("Bb-Username")
    provider = request.headers.get("Bb-Provider")
    attributes = []
    attributes["user_id"] = user_id
    attributes["username"] = username.lower()
    attributes["provider"] = provider.lower() if provider else None
    if attributes:
        return Response({"results": attributes}, status=status.HTTP_200_OK)
    else:
        raise MetadataStandardException(code="ER-0009", detail="Failed to list attributes",
                                        status_code=status.HTTP_400_BAD_REQUEST)