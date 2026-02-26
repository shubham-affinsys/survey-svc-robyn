from datalens.services.utils import run_chart_callback

selected_chart_type = "graph"
title = "Total Sessions "
property = {
    "type": "group",
    "chartType": "big_number",
    "title": "Total Sessions ",
    "description": "Total Sessions ",
    "cols": 12,
    "rows": 1,
    "service": "datalens",
    "config": {
        "User_Intent___in": "ml.intent IN <User_Intent___in-value>",
        "Timestamp__range": "ml.timestamp BETWEEN <Timestamp__range-start> AND <Timestamp__range-end>",
    },
    "applyConfig": False,
    "Property": {
        "screenshot": False,
        "trend_line": False,
        "alias": False,
        "color": {"0": ""},
    },
}
nlq = "Total Sessions happening in the bot"
profile_nlq = ""
service_nlq = "Find the total number of sessions happening in the bot."
service_query = "SELECT COUNT(DISTINCT ml.session_id) as total_sessions FROM analytics_mashreqdemo.message_log ml JOIN analytics_mashreqdemo.interaction i ON ml.channel_id = i.channel_id {applied_filters}"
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