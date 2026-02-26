from datalens.services.utils import run_chart_callback

selected_chart_type = "table"
title = "user messages"
property = {
    "type": "group",
    "chartType": "table_chart",
    "title": "user messages",
    "description": "chart description",
    "cols": 12,
    "rows": 1,
    "service": "datalens",
    "config": {},
    "applyConfig": False,
    "Property": {
        "screenshot": False,
        "column": [],
        "color": {},
        "pdf": False,
        "csv": False,
        "xlsx": False,
    },
}
nlq = "list all user messages"
profile_nlq = ""
service_nlq = "List all user messages."
service_query = """SELECT * FROM analytics_bbmaster.message_log WHERE source = 'user' {applied_filters};"""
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