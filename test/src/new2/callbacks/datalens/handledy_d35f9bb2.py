from datalens.services.utils import run_chart_callback

selected_chart_type = "table"
title = "handledYN"
property = {
    "type": "group",
    "chartType": "table_chart",
    "title": "handledYN",
    "description": "Y",
    "cols": 12,
    "rows": 1,
    "service": "datalens",
    "config": {"Results__in": "handled IN <Results__in-value>"},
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
nlq = "create a donut chart for handled column"
profile_nlq = ""
service_nlq = "Create a donut chart for the 'handled' column."
service_query = """SELECT handled, COUNT(*) as count FROM analytics_bbmaster.message_log {applied_filters} GROUP BY handled;"""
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