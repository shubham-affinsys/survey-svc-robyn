import importlib
from .retrieve_subapps import retrieve_respective_subapps
import logging
from ..onboarding.pick_routing_param import pick_routing_param
from ..onboarding.route_parent_of_joint_subapp import route_parent
from onboarding.selectors.get_path import get_path
from routing.utils import find_routing_entries
from routing.utils import perform_routing
from lib.exception_handling import StandardException

logger = logging.getLogger(__name__)

def process_subapps(headers: dict, body: dict, identity: dict, application_dict: dict, action_code: str, query_params: dict):
    tenant = identity['tenant']
    try:
        selectables = {
            "internal_reference": "internal_reference",
            "external_reference": "external_reference",
            "product_name": "product_name",
            "version_no": "version_no",
            "application_type": "application_type",
            "additional_data": "additional_data",
            "product_key": "product_key",
            "last_modified": "last_action_perform_timestamp",
            "customer_name": "additional_keys->>customer_name",
            "created_by": "create_by",
            "parent_ref": "parent_reference",
            "common_data": "common_data",
            "queue_code": "queue_code",
            "additional_keys": "additional_keys",
            "application_status": "queue_name",
            "cif": "additional_keys->>cif",
            "account_number": "additional_keys->>account_num1"
        }
        subapplications = retrieve_respective_subapps(
            parent_ref= application_dict.get('internal_reference', ''),
            tenant=tenant,
            selectables=selectables
        )

        incomplete_subapps = [app for app in subapplications if app.get('application_status') == 'Pending']
        subapps_routed_to = []
        outputs = []  # Collect outputs for all subapps

        if incomplete_subapps:
            logger.error("Incomplete SUBAPPLICATIONS associated with PARENT APPLICATION found!")
            return {"message": "Incomplete SUBAPPLICATIONS associated with PARENT APPLICATION found!"}
        else:
            logger.info(f"===============ROUTING FOR SUBAPPLICATION STARTING===============")

            for subapplication in subapplications:
                try:
                    logger.info(f"Processing subapplication: {subapplication}")
                    additional_data = subapplication.get("additional_data",{})
                    application_type = subapplication.get('application_type', 'joint')
                    queue_code = subapplication.get('queue_code')
                    customer_type = subapplication.get('customer_type')

                    routing_data = pick_routing_param(data = subapplication, additional_data=additional_data)
                    source_branch_code = 'SOURCEBRANCH'
                    selectables = {
                        "tenant": "tenant",
                        "route_name": "route_name",
                        "source_attributes": "source_attributes",
                        "destination_attributes": "destination_attributes",
                        "route_condition_id": "route_condition_id",
                        "additional_attributes": "additional_attributes",
                        "action_code": "action_code",
                        "route_id": "route_id"
                    }
                    filters = {
                        "source_branch_code": f'{source_branch_code}',
                        "application_type": f'{application_type}',
                        "from_queue_code": f'{queue_code}',
                        "action_code": f'{action_code}'
                    }
                    filter_paths = {
                        "source_branch_code": 'source_attributes->>from_branch_code',
                        "application_type": 'source_attributes->>application_type',
                        "from_queue_code": 'source_attributes->>from_queue_code',
                        "action_code": "action_code"
                    }

                    logger.warning(f"the filters are {filters}")
                    logger.warning(f"the filter paths are {filter_paths}")
                    logger.warning(f"the selectables are {selectables}")
                    logger.warning(f"the tenant is {tenant}")
                    routing_entries = find_routing_entries(selectables=selectables,
                                                           tenant=tenant,
                                                           filter_paths=filter_paths,
                                                           filters=filters)
                    logger.info(f"ROUTING ENTRIES ARE ============ {routing_entries}")

                    if routing_entries:
                        for i in routing_entries:
                            try:
                                logger.warning(f"the entry is -- {i}")
                                response, destination_attributes, additional_attributes = perform_routing(route_id=i['route_id'],
                                                                                                        tenant=tenant,
                                                                                                        data=routing_data)
                                logger.warning(f"the response is -- {response}")
                                logger.warning(f"the destination_attributes  are -- {destination_attributes}")
                                logger.warning(f"the additional_attributes  are -- {additional_attributes}")
                                route_dump = i
                                if response:
                                    method_name = additional_attributes['callback_method']
                                    path = f"{get_path(tenant)}.triggers.onboarding.{method_name}"
                                    method_obj = importlib.import_module(path)
                                    importlib.reload(method_obj)
                                    output = method_obj.submit_application(
                                        headers=headers,
                                        routing_payload=body,
                                        route_dump=route_dump,
                                        application_dict=subapplication,
                                        destination_attributes=destination_attributes,
                                        additional_attributes=additional_attributes,
                                        identity=identity,
                                        query_params=query_params,
                                    )
                                    logger.info(f"OUTPUT FROM v1_route_application: --- {output}")
                                    outputs.append({
                                        "subapplication": subapplication.get("internal_reference"),
                                        "output": output
                                    })
                                else:
                                    logger.error("No response from perform_routing for route entry.")
                            except Exception as e:
                                logger.exception(f"Exception during routing entry processing: {e}")
                                raise StandardException(code='E-ROUTE-002', detail=f'Routing entry processing failed: {str(e)}')
                    else:
                        logger.error("No routing entries found for subapplication.")
                        raise StandardException(code='E-ROUTE-001', detail='No routing entries found for subapplication.')
                except Exception as e:
                    logger.exception(f"Exception during subapplication processing: {e}")
                    raise StandardException(code='E-ROUTE-003', detail=f'Subapplication processing failed: {str(e)}')
            # Return all outputs after processing all subapps
            logger.info(f"===============ROUTING FOR SUBAPPLICATIONS COMPLETED===============NOW ROUTING PARENT")
            parent_routed = route_parent(
                parent_ref=application_dict.get('internal_reference', ''),
                tenant=tenant,
                identity=identity
            )
            if not parent_routed:
                logger.error("Failed to route parent application.")
                raise StandardException(code='E-ROUTE-004', detail='Failed to route parent application.')
            return {"results": outputs}
    except StandardException:
        raise
    except Exception as e:
        logger.exception(f"Exception in process_subapps: {e}")
        raise StandardException(code='E-ROUTE-999', detail=f'Unhandled error in process_subapps: {str(e)}')
