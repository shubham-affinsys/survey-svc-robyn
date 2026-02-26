import logging
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
from pubsub import PubSub
import json

def get_tenant(request):
    logger.info(f"Request data ============================ {request}")
    referrer_url = request.META.get('HTTP_REFERER')
    tenant = referrer_url.split("/")[5]
    cookie_tenant = request.COOKIES.get('tenant')

    if tenant!=cookie_tenant:
        tenant = cookie_tenant
    return tenant

def callback(request,*args, **kwargs):
    user_data = request.data.get("user_data")
    ticket_data = request.data.get("ticket_data")
    # tenant=get_tenant(request)
    tenant="bbmaster"
    
    data = {
        "user": user_data,
        "ticket": ticket_data,
        "tenant": tenant
    }

    p =PubSub().produce(
        stream="complaint_events",
        subject="complaint.events.ticket_create",
        body=json.dumps(data)
    )
    print(p)

    return Response({"message":"Ticket Created Successfully"},status=200)