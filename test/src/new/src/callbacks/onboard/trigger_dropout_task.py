from rest_framework import status
from rest_framework.response import Response
import logging
from ...tasks.trigger_dropout_email import trigger_dropout_email

logger = logging.getLogger(__name__)

tenant = "bbmaster"


def callback(request, **kwargs):
    logger.info("sent tasks load request ✅")
    trigger_dropout_email.delay(duration='120m', task_id='trigger_dropout')
    return Response({"success": True}, status=status.HTTP_200_OK)
