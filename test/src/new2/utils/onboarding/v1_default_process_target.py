import logging
from processconfig.utils import retrieve_process

logger = logging.getLogger(__name__)

def default_process_target(headers: dict, identity: dict, body: dict, query_params: dict):
    tenant = identity['tenant']
    target = body.get('target')
    mode = body.get('mode')

    if len(target.split("_")) == 2:
            target = target.split("_")[1]
    
    process_id = f"{target}_{mode}_queue"

    process = retrieve_process(tenant=tenant,
                              process_id=process_id)
    return {"process_list": process.get("process_list", []), "process_type": "multiple" }