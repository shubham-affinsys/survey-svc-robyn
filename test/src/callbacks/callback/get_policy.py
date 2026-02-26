import logging
from rest_framework.response import Response
import requests
logger = logging.getLogger(__name__)


def split_artifact_name(value: str):
    head, version = value.rsplit("_", 1)
    version_num = int(version.lstrip("v"))

    source, category, name = head.split("_", 2)

    return source, category, name, version_num

def callback(request, **kwargs):
    try:
        reference_id = request.query_params.get("reference_id")
        
        response = requests.get(url ="http://bud-core-llm-svc-svc:6334/llm/upload/",headers=request.headers, params={"reference_id":reference_id,"no_pagination":True}, timeout=120)
        logger.info(f"LLM API response: {response.text}")
        data = response.json()

        for d in data:
            if d.get("reference_id") == reference_id:
                data=d
                break

        logger.info(f"Data from id :{data}")

        if not reference_id.startswith("repo_diff") :
            result = []
            for sec in data.get("data"):
                for key , val in sec.items():
                    result.append(val)
            data["data"] = result
        else:
            data["data"] = [
                            d for d in data.get("data")
                            if any(d.get(changes) for changes in ("added_content", "change_summary", "removed_content"))
                        ]


        logger.info(f"Final data:{data}")
        if response.ok:
            return Response(data,200)
        
        return Response({"results":"Policy Retrieve Failed"},500)
        
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)