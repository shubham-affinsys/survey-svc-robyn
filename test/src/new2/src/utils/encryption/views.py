from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

import logging

logger = logging.getLogger(__name__)


@permission_classes((AllowAny,))
@api_view(["POST"])
def decrypt_data(request):
    try:
        res = decrypt(request.data.get("ciphertext"))
        return Response({"res": res}, status=status.HTTP_200_OK)
    except Exception as e:
        logger.exception(e)
        return Response(
            {"detail": "error during decryption"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
