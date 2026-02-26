import logging
from processconfig.utils import import_process_bulk
from processconfig.utils import delete_all_processes
from .queue_wise_config_mapping import *

logger = logging.getLogger(__name__)


def simplify_mode(id: str):
    parts: list = id.split("_")
    if len(parts) <= 2:
        return id
    return "_".join(parts[1:-1])


def simplify_name(id: str):
    parts: list = id.split("_")
    return " ".join([part.capitalize() for part in parts])


process_id_list_map = {
    "home_loan_amend": HOME_LOAN_AMEND,
    "home_loan_all": HOME_LOAN_ALL,
    "home_loan_verify": HOME_LOAN_VERIFY,
    "loan_contract_all": LOAN_CONTRACT_ALL,
    "loan_contract_drafted": LOAN_CONTRACT_DRAFTED,
    "loan_contract_approval": LOAN_CONTRACT_APPROVAL,
    "loan_contract_disbursal": LOAN_CONTRACT_DISBURSAL,
    "loan_contract_pending_signature": LOAN_CONTRACT_PENDING_SIGNATURE,
    "loan_contract_success": LOAN_CONTRACT_SUCCESS,
    "loan_contract_request": LOAN_CONTRACT_REQUEST,
}


def populate_process_config(tenant: str) -> bool:
    """
    This function populates the process config for the given tenant.
    It deletes all the existing process config and then creates a new one.
    """
    try:
        # Delete all the existing process config
        logger.info(f"Deleting all process config for {tenant}")
        del_result = delete_all_processes(tenant)
        logger.info(f"Deleting all process config for {tenant} with result {del_result}")
        if del_result['status'] != "success":
            raise Exception(f"Error deleting all process config for {tenant} due to {del_result['message']}")

        # Create a new process config
        process_config_list = []
        for process_id, mapping in process_id_list_map.items():
            process_config = {
                "process_id": process_id,
                "process_name": simplify_name(process_id),
                "tenant": tenant,
                "process_mode": simplify_mode(process_id),
                "process_list": mapping,
                "process_type": "mulitple"
            }
            process_config_list.append(process_config)
        # Import the process config

        result = import_process_bulk(data_list=process_config_list, tenant=tenant, category='onboarding')
        logger.info(f"Creating process config for {tenant} with result {result}")
        if result['status'] != "success":
            raise Exception(f"Error creating process config for {tenant} due to {result['message']}")
        return True
    except Exception as e:
        print(f"Error creating process config for {tenant} due to {e}")
        return False
