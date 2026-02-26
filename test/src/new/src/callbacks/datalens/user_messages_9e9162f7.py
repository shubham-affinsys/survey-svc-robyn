from datalens.services.utils import run_chart_callback

selected_chart_type = "table"
title = "User Messages"
property = {
    "type": "group",
    "chartType": "table_chart",
    "title": "User Messages",
    "description": "User Messages",
    "cols": 12,
    "rows": 1,
    "service": "datalens",
    "config": {
        "User_Intent___in": "ml.intent IN <User_Intent___in-value>",
        "Timestamp__range": "ml.timestamp BETWEEN <Timestamp__range-start> AND <Timestamp__range-end>",
    },
    "applyConfig": True,
    "Property": {
        "screenshot": False,
        "column": [],
        "color": {},
        "pdf": True,
        "csv": True,
        "xlsx": False,
    },
}
nlq = "User Conversations details in bot"
profile_nlq = ""
service_nlq = "Retrieve user conversations details in bot."
service_query = "SELECT ml.channel_id, ml.session_id, ml.message, ml.intent, ml.timestamp FROM analytics_mashreqdemo.message_log ml JOIN analytics_mashreqdemo.interaction i ON ml.channel_id = i.channel_id {applied_filters} AND ml.source = 'user'"
profile_query = ""


def callback(request, *args, **kwargs):
    response = run_chart_callback(
        service_sql_query=service_query,
        profile_sql_query=profile_query,
        chart_type=property.get("chartType"),
        property=property,
        request=request,
        title=title,
    )
    return response