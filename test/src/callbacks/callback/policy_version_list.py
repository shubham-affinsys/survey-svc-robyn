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
        policy_name = request.query_params.get("policy_name")
        version_skip = request.query_params.get("version_skip")
        if not policy_name:
            return Response({"error":"policy_name is reqired"},status = 400)

        headers = {
            "Content-Type":"application/json",
            "Cookie":"tenant=policydemo"
        }
        
        response = requests.get(url ="http://bud-core-llm-svc-svc:6334/llm/upload/",headers=headers, params={"no_pagination":True}, timeout=120)
        logger.info(f"LLM API response: {response.text}")
        data = response.json()
        
        result = []
        for policy in data:
            source, category, name, version_num = split_artifact_name(policy.get("reference_id"))

            if category == "policy" and name == policy_name:
                if str(version_num) != str(version_skip):
                    result.append(
                        {
                            "version":version_num,
                            "uid":policy.get("reference_id")
                        }
                    )
            
        if response.ok:
            return Response({"result":result},200)
            
        return Response({"error":"Could not fetch data"},500)
        
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)