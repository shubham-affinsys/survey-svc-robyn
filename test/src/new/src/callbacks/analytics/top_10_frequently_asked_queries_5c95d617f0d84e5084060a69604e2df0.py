from rest_framework.response import Response

from querygen.helpers.llm_caller import run_query

module = "Bot Interactions"
query = {
    "primary_table": "aliasb3b1a40e084643688f01b369171b5b27",
    "select": [
        {"table_name": "aliasb3b1a40e084643688f01b369171b5b27", "field": "message"},
        {
            "table_name": "aliasb3b1a40e084643688f01b369171b5b27",
            "field": "message",
            "annotation": "Count",
            "alias": "message_count",
        },
    ],
    "order": [
        {
            "table_name": "aliasb3b1a40e084643688f01b369171b5b27",
            "field": "message",
            "annotation": "Count",
            "type": "desc",
        }
    ],
    "group": [
        {"table_name": "aliasb3b1a40e084643688f01b369171b5b27", "field": "message"}
    ],
    "limit": 10,
    "where": [],
    "having": [],
}
llm_chart = {
    "chart_name": "Top 10 Frequently Asked Queries",
    "chart_type": "bar_chart",
    "property": {"x": "message", "y": ["message_count"]},
    "selected_chart": "TABLE",
    "chart_description": "Most frequently asked queries",
}


def callback(request, *args, **kwargs):
    data = dict(module=module, query=query, llm_chart=llm_chart)
    response = run_query(data=data, save=True, request=request)
    return Response(response)