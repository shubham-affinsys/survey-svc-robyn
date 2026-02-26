from rest_framework.response import Response

from querygen.helpers.llm_caller import run_query

module = "Bot Interactions"
query = {
    "primary_table": "alias63e84357298c41ad94c79e968880f0d5",
    "select": [
        {"table_name": "alias63e84357298c41ad94c79e968880f0d5", "field": "intent"},
        {
            "table_name": "alias63e84357298c41ad94c79e968880f0d5",
            "field": "intent",
            "annotation": "Count",
            "alias": "agent_interactions",
        },
    ],
    "where": [
        {
            "field": "intent",
            "table_name": "alias63e84357298c41ad94c79e968880f0d5",
            "value": "agent",
            "operand": "==",
        },
        {
            "field": "channel_name",
            "table_name": "alias63e84357298c41ad94c79e968880f0d5",
            "value": "webchat",
            "operand": "==",
        },
        {
            "field": "message_log_timestamp",
            "table_name": "alias63e84357298c41ad94c79e968880f0d5",
            "value": "2025-05-12:2025-05-13",
            "operand": "between",
        },
    ],
    "group": [
        {"table_name": "alias63e84357298c41ad94c79e968880f0d5", "field": "intent"}
    ],
    "having": [],
}
llm_chart = {
    "chart_name": "Agent Interactions on Webchat",
    "chart_type": "big_number",
    "property": {"count_column": "agent_interactions"},
    "selected_chart": "TABLE",
    "chart_description": "Provides the no. of agent interactions on the webchat",
}


def callback(request, *args, **kwargs):
    data = dict(module=module, query=query, llm_chart=llm_chart)
    response = run_query(data=data, save=True, request=request)
    return Response(response)