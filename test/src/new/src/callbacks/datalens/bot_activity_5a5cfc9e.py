from rest_framework.response import Response

config = {
    "chart_title": "Bot Activity",
    "auto_refresh_timeout": 0,
    "time_offset": 24,
    "USE_TZ": True,
    "charts": [
        {
            "type": "group",
            "chartType": "big_number",
            "title": "Total Sessions ",
            "description": "Total Sessions ",
            "cols": 6,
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
            "id": "C-13",
            "api": "callback/mashreqdemo/total_sessions__7c1f61f8/",
        },
        {
            "type": "group",
            "chartType": "big_number",
            "title": "Total Users Coming to the bot",
            "description": "Total Users Coming to the bot",
            "cols": 6,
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
            "id": "C-12",
            "api": "callback/mashreqdemo/total_users_coming_to_the_bot_9456c0d1/",
        },
        {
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
            "id": "C-14",
            "api": "callback/mashreqdemo/user_messages_volume_over_time_0c19005b/",
        },
        {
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
            "id": "C-11",
            "api": "callback/mashreqdemo/user_messages_9e9162f7/",
        },
    ],
    "filters": [
        {
            "id": "F-6",
            "return_key": "User_Intent___in",
            "service": "datalens",
            "type": "select",
            "title": "User Intent",
            "request_method": "GET",
            "api": "callback/mashreqdemo/user_intent__b2b493df/",
        },
        {
            "id": "F-5",
            "return_key": "Timestamp__range",
            "service": "datalens",
            "type": "timestamp",
            "title": "Timestamp",
        },
    ],
}


def callback(request, *args, **kwargs):
    return Response(config)