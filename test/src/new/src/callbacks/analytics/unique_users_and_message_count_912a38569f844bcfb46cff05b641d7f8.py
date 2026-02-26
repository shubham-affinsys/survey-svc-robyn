from rest_framework.response import Response

from querygen.helpers.llm_caller import run_query

module = "Bot Interactions"
query = {
    "primary_table": "alias48c17a501d584eae8aeac3db837f4dee",
    "select": [
        {
            "table_name": "alias48c17a501d584eae8aeac3db837f4dee",
            "field": "channel_id",
            "distinct": True,
        },
        {
            "table_name": "alias48c17a501d584eae8aeac3db837f4dee",
            "field": "session_id",
            "annotation": "Count",
            "alias": "message_count",
        },
    ],
    "where": [
        {
            "field": "message_log_timestamp",
            "table_name": "alias48c17a501d584eae8aeac3db837f4dee",
            "value": "2025-05-12:2025-05-13",
            "operand": "between",
        }
    ],
    "group": [
        {"table_name": "alias48c17a501d584eae8aeac3db837f4dee", "field": "channel_id"}
    ],
    "having": [],
}
llm_chart = {
    "chart_name": "Unique Users and Message Count",
    "chart_type": "bar_chart",
    "property": {"x": "channel_id", "y": ["message_count"]},
    "selected_chart": "GRAPH",
    "chart_description": "unique user message count",
}


def callback(request, *args, **kwargs):
    data = dict(module=module, query=query, llm_chart=llm_chart)
    response = run_query(data=data, save=True, request=request)
    return Response(response)