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
        headers = {
            "Content-Type":"application/json",
            "Cookie":"tenant=policydemo"
        }
        
        response = requests.get(url ="http://bud-core-llm-svc-svc:6334/llm/upload/?no_pagination=True",headers=headers, params={"no_pagination":True}, timeout=120)
        logger.info(f"LLM API response: {response.text}")
        data = response.json()
        
        policy_names = []
        for policy in data:
            source, category, name, version_num = split_artifact_name(policy.get("reference_id"))
            print("---------------------------")
            print(split_artifact_name(policy.get("reference_id")))
            if category != "diff" and name not in policy_names:
                policy_names.append(name)

        result=[{"name":name} for name in policy_names]
            
        if response.ok:
            return Response({"result":result},200)
            
        return response
        
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)