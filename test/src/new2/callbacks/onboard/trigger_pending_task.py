from rest_framework import status
from rest_framework.response import Response
import logging
from ...tasks.trigger_pending_verification_email import trigger_pending_verification

logger = logging.getLogger(__name__)

tenant = "bbmaster"


def callback(request, **kwargs):
    logger.info("sent tasks load request ✅")
    trigger_pending_verification.delay(duration='120m', task_id='trigger_pending')
    return Response({"success": True}, status=status.HTTP_200_OK)
