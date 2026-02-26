from datalens.services.utils import run_chart_callback

selected_chart_type = "graph"
title = "User Messages Volume over time"
property = {
    "type": "group",
    "chartType": "line_chart",
    "title": "User Messages Volume over time",
    "description": "User Messages Volume over time",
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
        "x": "day",
        "y": ["message_count"],
        "alias": False,
        "color": ["#4A90E2"],
    },
}
nlq = "Give me a line chart of user messages in bot volume over time"
profile_nlq = ""
service_nlq = "Provide a line chart of user messages in bot volume over time."
service_query = "SELECT DATE_TRUNC('day', ml.timestamp) as day, COUNT(*) as message_count FROM analytics_mashreqdemo.message_log ml WHERE ml.source = 'user' {applied_filters} GROUP BY day ORDER BY day"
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