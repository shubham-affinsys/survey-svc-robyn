from datalens.services.utils import run_chart_callback

selected_chart_type = "graph"
title = "channel"
property = {
    "type": "group",
    "chartType": "pie_chart",
    "title": "channel",
    "description": "user channel",
    "cols": 12,
    "rows": 1,
    "service": "datalens",
    "config": {"Results__in": "channel IN <Results__in-value>"},
    "applyConfig": True,
    "Property": {
        "screenshot": False,
        "x": "channel",
        "y": ["count"],
        "color": ["#4A90E2"],
    },
}
nlq = "show a pie chart of user channels"
profile_nlq = ""
service_nlq = "Show a pie chart of user channels."
service_query = """SELECT channel, COUNT(*) as count FROM analytics_bbmaster.message_log WHERE source = 'user' {applied_filters} GROUP BY channel;"""
profile_query = """"""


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