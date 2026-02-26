from rest_framework import status
from rest_framework.response import Response
import logging
from ...tasks.trigger_pending_verification_email import trigger_pending_verification

logger = logging.getLogger(__name__)

tenant = "bbmaster"


def callback(request, **kwargs):
    from tasks import TaskClient
    # TaskClient().autodiscover_tasks()
    TaskClient().deactivate_task("trigger_pending")
    TaskClient().deactivate_task("trigger_dropout")
    logger.info("sent tasks load request ✅")
    return Response({"success": True}, status=status.HTTP_200_OK)
