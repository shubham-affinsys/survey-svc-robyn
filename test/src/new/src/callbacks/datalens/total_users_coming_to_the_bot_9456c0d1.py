from datalens.services.utils import run_chart_callback

selected_chart_type = "graph"
title = "Total Users Coming to the bot"
property = {
    "type": "group",
    "chartType": "big_number",
    "title": "Total Users Coming to the bot",
    "description": "Total Users Coming to the bot",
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
        "trend_line": False,
        "alias": False,
        "color": {"0": ""},
    },
}
nlq = "Total Users coming to the bot"
profile_nlq = ""
service_nlq = "Find the total number of users coming to the bot."
service_query = "SELECT COUNT(DISTINCT ml.channel_id) as total_users FROM analytics_mashreqdemo.message_log ml WHERE ml.source = 'user' {applied_filters}"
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