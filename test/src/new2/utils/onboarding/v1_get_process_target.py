from processconfig.utils import get_process_by_filters
import logging

logger = logging.getLogger(__name__)




def get_process_target(headers, identity, query_params):
    product_key = query_params.get("product_key")
    mode = query_params.get("mode")

    selectables = {
        "process_id": "process_id",
    }

    filters = {
        "tenant": identity.get("tenant"),
        "product_key": f"%{product_key}%",
        "mode": mode
    }

    filter_paths = {
        "tenant": "tenant",
        "product_key": "conditions->>product_key",
        "mode": "conditions->>mode"
    }

    process_config = get_process_by_filters(
        selectables=selectables,
        filters=filters,
        filter_paths=filter_paths,
        tenant=identity.get("tenant")
    )
    if process_config:
        process_list = process_config["process_list"]
    else:
        logger.exception("Process Config Not Found")
        process_list = []
    return {
        "process_list": process_list,
        "process_type": "multiple"
    }
