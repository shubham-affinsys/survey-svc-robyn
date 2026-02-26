import logging
from rest_framework.response import Response
import requests
logger = logging.getLogger(__name__)
from datetime import datetime

def split_artifact_name(value: str):
    head, version = value.rsplit("_", 1)
    version_num = int(version.lstrip("v"))

    source, category, name = head.split("_", 2)

    return source, category, name, version_num

def callback(request, **kwargs):
    try:
        policy_source = request.query_params.get("source")   # repo or generated
        policy_category = request.query_params.get("category") # policy or regulation
        requested_policy_name = request.query_params.get("name")
        if requested_policy_name:
            source, category, requested_policy_name, version_num = split_artifact_name(requested_policy_name)
        
        headers = {
            "Content-Type":"application/json",
            "Cookie":"tenant=policydemo"
        }
        
        response = requests.get(url ="http://bud-core-llm-svc-svc:6334/llm/upload/",headers=headers, params={"no_pagination":True}, timeout=120)
        logger.info(f"LLM API response: {response.text}")
        data = response.json()
        
        result=[]
        for policy in data:
            policy_name = policy.get("reference_id")
            
            source, category, name, version_num = split_artifact_name(policy_name)
            print("--------------------------")
            print(split_artifact_name(policy_name))

            name_with_version = f"{name}_v{version_num}"
                        
            if policy_source and source != policy_source:
                continue

            if policy_category!="regulation" and category=="regulation":
                continue

            if policy_category and category != policy_category:
                continue

            if requested_policy_name and requested_policy_name != name:
                print(f"requested_policy_name: {requested_policy_name}, name:{name}")
                continue

            result.append(
                {
                    "name": name,
                    "type":category,
                    "version": version_num,
                    "uid": policy_name,
                    "created_by": policy.get("user_name"),
                    "created_at": datetime.fromisoformat(policy.get("last_updated_at").replace("Z", "+00:00")).strftime("%Y-%m-%d %H:%M") if policy.get("last_updated_at") else None,
                    "del_id": policy.get("id"),
                    "name_with_version": name_with_version,
                }
            )

            
        if response.ok:
            return Response({"result":result},200)
        
        return Response({"results":"Policy Retrieve Failed"},500)
        
    except Exception as e:
        logger.error(f"Exception occurred: {e}")
        return Response(data={"error": f"Internal Server Error {e}"}, status=500)