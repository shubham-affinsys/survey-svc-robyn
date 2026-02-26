from datetime import datetime, timedelta,time
import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


def filter_data_by_time_range(range_key):
    
    now = datetime.now()

    # Today range
    today_start = datetime.combine(now.date(), time.min)  
    today_end = datetime.combine(now.date(), time.max)

    # End of yesterday
    yesterday = now.date() - timedelta(days=1)
    yesterday_end = datetime.combine(yesterday, time.max)

    time_ranges = {
        "today": [today_start, today_end],
        "last_week": [yesterday_end - timedelta(weeks=1), yesterday_end],
        "last_month": [yesterday_end - timedelta(days=30), yesterday_end],
        "last_quarter": [yesterday_end - timedelta(days=90), yesterday_end],
        "last_year": [yesterday_end - timedelta(days=365), yesterday_end],
    }

    if range_key not in time_ranges:
        raise ValueError(f"Unsupported range_key: {range_key}")

    return time_ranges[range_key]

def callback(request, **kwargs):
    try:
        range_key = request.query_params.get("range_key")
        if not range_key:
            return Resonse({"error":"range_key is required"},status=400)

        time_range=filter_data_by_time_range(range_key=range_key)
        return Response({"time_range":time_range},status=200)
    except Exception as e:
        logger.error(str(e))
        return Response({"error":f"Internal server error {e}"},status=500)