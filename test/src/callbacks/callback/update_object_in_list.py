import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


def callback(request, **kwargs):
    try:
        data = request.data
        old_list  = data.get("old_list")
        old_data  = data.get("old_data")
        new_data  = data.get("new_data")

        result = [
                new_data if item == old_data else item
                for item in old_list
            ]
        return Response({"results":result},200)

    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)