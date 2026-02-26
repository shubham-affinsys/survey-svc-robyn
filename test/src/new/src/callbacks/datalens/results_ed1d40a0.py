from datalens.services.utils import run_query_filter
from rest_framework.response import Response

property = {
    "type": "select",
    "title": "Results",
    "return_key": "Results__in",
    "request_method": "GET",
    "service": "datalens",
    "data": [{"display_value": "hi", "api_value": "hi"}],
    "dependency": [],
    "config": {},
}
nlq = "select rows with message hi"
profile_nlq = ""
service_nlq = "Select rows where the message is 'hi'."
service_query = """SELECT DISTINCT message FROM analytics_bbmaster.message_log WHERE message = 'hi';"""
profile_query = """"""


def callback(request, *args, **kwargs):
    response = run_query_filter(
        service_sql=service_query, profile_sql=profile_query, request=request
    )
    return Response(response)