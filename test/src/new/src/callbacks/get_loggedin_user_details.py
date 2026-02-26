from rest_framework import status
from rest_framework.response import Response
import logging
from ...utils.callback.queue_list import TENANT
from ...utils.callback.get_attributes_from_user_id import get_attributes
from metadata.exceptions import StandardException as MetadataStandardException

logger = logging.getLogger(__name__)


def callback(request, **kwargs):
    user_id = request.headers.get("Bb-User-Id")
    username = request.headers.get("Bb-Username")
    attributes = get_attributes(user_id, TENANT)
    attributes["user_id"] = user_id
    attributes["username"] = username.lower()
    if attributes:
        return Response({"results": attributes}, status=status.HTTP_200_OK)
    else:
        raise MetadataStandardException(code="ER-0009", detail="Failed to list attributes",
                                        status_code=status.HTTP_400_BAD_REQUEST)