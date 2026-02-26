from datalens.services.utils import run_query_filter
from rest_framework.response import Response

property = {
    "type": "timestamp",
    "title": "Timestamp",
    "return_key": "Timestamp__range",
    "request_method": "GET",
    "service": "datalens",
    "data": [],
    "dependency": [],
    "config": {},
}
nlq = ""
profile_nlq = ""
service_nlq = ""
service_query = ""
profile_query = ""


def callback(request, *args, **kwargs):
    response = run_query_filter(
        service_sql=service_query, profile_sql=profile_query, request=request
    )
    return Response(response)