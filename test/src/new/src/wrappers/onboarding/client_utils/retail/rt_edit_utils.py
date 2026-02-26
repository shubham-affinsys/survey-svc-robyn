import json
import logging
from datetime import datetime

import pytz
from rest_framework import status
from retail_onboarding.models import SingleCIFRT, RetailProductMapping

from lib.exception_handling import StandardException
from ....services.misc.test_file_upload import fetch_pending_file_uploads , fetch_pending_file_uploads_new
from ...wrappers.create_customer_request_wrapper import create_customer_request_wrapper
from ...wrappers.kra_pin_check_wrapper import kra_pin_check_wrapper
from ...wrappers.iprs_api_wrapper import iprs_wrapper 
from ...wrappers.dedup_api_wrapper import dedup_wrapper
from ...wrappers.clarify_api_wrapper import clarify_api_wrapper
from ....services.misc.generate_external_reference import ExternalReference
from ....services.misc.get_branches_for_user import get_branches_list_for_user
from .....external_api.config.constants import SUCCESS, FAILED
from .....external_api.config.journey_config import HEAD_OFFICE_SOL
from .....external_api.dedup_check_api import dedup_check
from .....external_api.fetch_customer_details_api import fetch_customer_details_from_cif
from ....config.application_config import TIME_STAMP
from .....external_api.utils.get_full_name import get_full_name


logger = logging.getLogger(__name__)


def get_created_sol_id(request_by_uuid, provider, tenant, received_sol):
    user_assigned_to = get_branches_list_for_user(request_by_uuid=request_by_uuid,
                                                  tenant=tenant,
                                                  provider=provider)
    if HEAD_OFFICE_SOL in user_assigned_to:
        expected_sol = HEAD_OFFICE_SOL
    else:
        expected_sol = received_sol
    return expected_sol

def rt_edit_secondary_account_sol_details(key_name: str,
                                tenant: str,
                                data: dict,
                                body: dict,
                                provider: str,
                                common_data: dict,
                                internal_reference: str,
                                external_reference: str,
                                updated_data_column: dict,
                                request_by_uuid: str,
                                request_by_username: str,
                                session_id: str):
    obj = SingleCIFRT.objects.get(internal_reference=data["internal_reference"], tenant=tenant)
    try:
        additional_data = json.loads(obj.additional_data)
    except TypeError as e:
        logger.debug(f"Additional Data Found Empty : {e}")
        additional_data = {}
    SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
        external_reference=external_reference,
        data=json.dumps(updated_data_column),
        common_data=json.dumps(common_data),
        last_action="EDIT",
        last_action_performed_by=request_by_username,
        last_action_by_provider=provider,
        last_action_performed_by_uuid=request_by_uuid,
        last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
        last_modified_by_uuid=request_by_uuid,
        last_modified_by=request_by_username,
        last_modified_by_provider=provider,
        last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
    )
    return True

def rt_edit_account_sol_details(key_name: str,
                                tenant: str,
                                data: dict,
                                body: dict,
                                provider: str,
                                common_data: dict,
                                internal_reference: str,
                                external_reference: str,
                                updated_data_column: dict,
                                request_by_uuid: str,
                                request_by_username: str,
                                session_id: str):
    obj = SingleCIFRT.objects.get(internal_reference=data["internal_reference"], tenant=tenant)
    try:
        additional_data = json.loads(obj.additional_data)
    except TypeError as e:
        logger.debug(f"Additional Data Found Empty : {e}")
        additional_data = {}
    sol_id = updated_data_column["account_preferences"]["branch_selection"]["value"]["value"]
    logger.info(f"values: sol_id {sol_id}")

    SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
        external_reference=external_reference,
        data=json.dumps(updated_data_column),
        common_data=json.dumps(common_data),
        last_action="EDIT",
        last_action_performed_by=request_by_username,
        last_action_by_provider=provider,
        last_action_performed_by_uuid=request_by_uuid,
        last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
        last_modified_by_uuid=request_by_uuid,
        last_modified_by=request_by_username,
        last_modified_by_provider=provider,
        last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
        created_at_branch_code=sol_id,
        created_at_branch_type="BRANCH",
        application_branch_code=sol_id,
        application_branch_type="BRANCH",
        present_at_branch_code=sol_id,
        present_at_branch_type="BRANCH"
    )
    return True


def rt_edit_contact_details(key_name: str,
                            tenant: str,
                            data: dict,
                            body: dict,
                            provider: str,
                            common_data: dict,
                            internal_reference: str,
                            external_reference: str,
                            updated_data_column: dict,
                            request_by_uuid: str,
                            request_by_username: str,
                            session_id: str):
    obj = SingleCIFRT.objects.get(internal_reference=data["internal_reference"], tenant=tenant)
    logger.info(f"object fetched{obj.__dict__}")
    customer_type = obj.customer_type
    queuecode = obj.queue_code
    logger.info(f"queue code is {queuecode}")
    print(f"customer type is {customer_type}")
    try:
        additional_data = json.loads(obj.additional_data)
    except TypeError as e:
        logger.debug(f"Additional Data Found Empty : {e}")
        additional_data = {}
    logger.info("Reached Contact Details")
    phone_number = updated_data_column["phone_number"]["value"]
    phone_number=phone_number.removeprefix("+")
    dedup_payload = {
        "phone_number": phone_number,
    }
    
    # fetch_pending_file_uploads_new(tenant=tenant,internal_reference=internal_reference)
    if "dedup_phone_number" in additional_data and additional_data["dedup_phone_number"] == phone_number:
        logger.info("Dedup API already called for this phone number")
        
        SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
            data=json.dumps(updated_data_column),
            common_data=json.dumps(common_data),
            last_action="EDIT",
            last_action_performed_by=request_by_username,
            last_action_by_provider=provider,
            last_action_performed_by_uuid=request_by_uuid,
            last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
            last_modified_by_uuid=request_by_uuid,
            last_modified_by=request_by_username,
            last_modified_by_provider=provider,
            last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
        )

    else:

        dedup_check_result = dedup_wrapper(data=dedup_payload,
                                        tenant=tenant,
                                        internal_reference=internal_reference,
                                        external_reference=external_reference,
                                        )
        additional_data["dedup_check_result"] = dedup_check_result
        logger.info(f"additional data : {additional_data}")
        if customer_type == 'ntb':
            if dedup_check_result["status"] == SUCCESS and dedup_check_result['is_cust'] is False:
                additional_data["dedup_phone_number"]=phone_number
                SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
                    data=json.dumps(updated_data_column),
                    common_data=json.dumps(common_data),
                    last_action="EDIT",
                    last_action_performed_by=request_by_username,
                    last_action_by_provider=provider,
                    last_action_performed_by_uuid=request_by_uuid,
                    last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                    last_modified_by_uuid=request_by_uuid,
                    last_modified_by=request_by_username,
                    last_modified_by_provider=provider,
                    last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                    additional_data=json.dumps(additional_data)

                )

            else:
                logger.info("Dedup API Failure")
                raise StandardException(code='ER-1114', detail=dedup_check_result['message'],
                                        status_code=status.HTTP_400_BAD_REQUEST)
        
        else:
            if dedup_check_result["status"] == SUCCESS and dedup_check_result['is_cust'] is True:
                additional_data["dedup_phone_number"]=phone_number
                SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
                    data=json.dumps(updated_data_column),
                    common_data=json.dumps(common_data),
                    last_action="EDIT",
                    last_action_performed_by=request_by_username,
                    last_action_by_provider=provider,
                    last_action_performed_by_uuid=request_by_uuid,
                    last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                    last_modified_by_uuid=request_by_uuid,
                    last_modified_by=request_by_username,
                    last_modified_by_provider=provider,
                    last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                    additional_data=json.dumps(additional_data)

                )

            else:
                if dedup_check_result["status"] ==FAILED:
                    logger.info("DEDUP API FAILURE")
                    raise StandardException(code='ER-1114', detail=dedup_check_result['message'],
                                            status_code=status.HTTP_400_BAD_REQUEST)
                else:
                    logger.info("Dedup API says this is a new customer")
                    raise StandardException(code='ER-1114', detail="No previous customer found with this phone number",
                                            status_code=status.HTTP_400_BAD_REQUEST)

    

    return True



def rt_edit_clarify_api_call(key_name: str,
                             tenant: str,
                             data: dict,
                             body: dict,
                             provider: str,
                             common_data: dict,
                             internal_reference: str,
                             external_reference: str,
                             updated_data_column: dict,
                             request_by_uuid: str,
                             request_by_username: str,
                             session_id: str):
    
    obj = SingleCIFRT.objects.get(internal_reference=data["internal_reference"], tenant=tenant)
    logger.info(f"object fetched{obj.__dict__}")
    customer_type = obj.customer_type
    print(f"customer type is {customer_type}")
    try:
        additional_data = json.loads(obj.additional_data)
    except TypeError as e:
        logger.debug(f"Additional Data Found Empty : {e}")
        additional_data = {}
    if customer_type == 'ntb':
        first_name = updated_data_column["personal_information"]["first_name"]["value"]
        middle_name = updated_data_column["personal_information"]["middle_name"]["value"]
        last_name = updated_data_column["personal_information"]["last_name"]["value"]
        nationality = updated_data_column["personal_information"]["nationality"]["value"]["label"]

        full_name = first_name+" "+middle_name+" "+last_name
        clarify_api_payload = {
            "nationality": nationality,
            "name": full_name,
        }
        clarify_check_result = clarify_api_wrapper(data=clarify_api_payload,
                                                tenant=tenant,
                                                internal_reference=internal_reference,
                                                external_reference=external_reference,
                                                )
        
        obj = SingleCIFRT.objects.get(internal_reference=data["internal_reference"], tenant=tenant)
        try:
            additional_data = json.loads(obj.additional_data)
        except TypeError as e:
            logger.debug(f"Additional Data Found Empty : {e}")
            additional_data = {}

        if clarify_check_result["status"] == SUCCESS:
            additional_data["clarify_check_result"] = clarify_check_result["details"]
            SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
                data=json.dumps(updated_data_column),
                common_data=json.dumps(common_data),
                last_action="EDIT",
                last_action_performed_by=request_by_username,
                last_action_by_provider=provider,
                last_action_performed_by_uuid=request_by_uuid,
                last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                last_modified_by_uuid=request_by_uuid,
                last_modified_by=request_by_username,
                last_modified_by_provider=provider,
                last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                additional_data=json.dumps(additional_data)
            )
        else:
            logger.info("Clarify API Failure")
            raise StandardException(code='ER-1114', detail=clarify_check_result['message'],
                                    status_code=status.HTTP_400_BAD_REQUEST)
    else:
        first_name = updated_data_column["secondary_personal_information"]["first_name"]["value"]
        middle_name = updated_data_column["secondary_personal_information"]["middle_name"]["value"]
        last_name = updated_data_column["secondary_personal_information"]["last_name"]["value"]
        nationality = updated_data_column["secondary_personal_information"]["nationality"]["value"]["label"]

        full_name = first_name+" "+middle_name+" "+last_name
        clarify_api_payload = {
            "nationality": nationality,
            "name": full_name,
        }
        clarify_check_result = clarify_api_wrapper(data=clarify_api_payload,
                                                tenant=tenant,
                                                internal_reference=internal_reference,
                                                external_reference=external_reference,
                                                )
        
        obj = SingleCIFRT.objects.get(internal_reference=data["internal_reference"], tenant=tenant)
        try:
            additional_data = json.loads(obj.additional_data)
        except TypeError as e:
            logger.debug(f"Additional Data Found Empty : {e}")
            additional_data = {}

        if clarify_check_result["status"] == SUCCESS:
            additional_data["clarify_check_result"] = clarify_check_result["details"]
            SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
                data=json.dumps(updated_data_column),
                common_data=json.dumps(common_data),
                last_action="EDIT",
                last_action_performed_by=request_by_username,
                last_action_by_provider=provider,
                last_action_performed_by_uuid=request_by_uuid,
                last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                last_modified_by_uuid=request_by_uuid,
                last_modified_by=request_by_username,
                last_modified_by_provider=provider,
                last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                additional_data=json.dumps(additional_data)
            )
        else:
            logger.info("Clarify API Failure")
            raise StandardException(code='ER-1114', detail=clarify_check_result['message'],
                                    status_code=status.HTTP_400_BAD_REQUEST)

    return True

def rt_edit_personal_details(key_name: str,
                             tenant: str,
                             data: dict,
                             body: dict,
                             provider: str,
                             common_data: dict,
                             internal_reference: str,
                             external_reference: str,
                             updated_data_column: dict,
                             request_by_uuid: str,
                             request_by_username: str,
                             session_id: str):
    logger.info("Reached Personal Details")
    first_name = updated_data_column["personal_information"]["first_name"]["value"]
    middle_name = ""
    last_name = ""
    id_type = updated_data_column["personal_information"]["primary_id_type"]["value"]["value"]
    logger.info(f"Id type is ----- {id_type}")
    if id_type == "passport":
        id_number = updated_data_column["personal_information"]["passport_id_number"]["value"]
    else:
        id_number = updated_data_column["personal_information"]["nid_number"]["value"]
    nid_serial_number = updated_data_column['personal_information']["nid_serial_number"]["value"]
    logger.info("Reached kra pin check")
    obj = SingleCIFRT.objects.get(internal_reference=data["internal_reference"], tenant=tenant)
    customer_type = obj.customer_type
    print(f"customer type is {customer_type}")
    try:
        additional_data = json.loads(obj.additional_data)
    except TypeError as e:
        logger.debug(f"Additional Data Found Empty : {e}")
        additional_data = {}
    
    sol_id = updated_data_column["personal_information"]["branch_selection"]["value"]["value"]
    logger.info(f"values: sol_id {sol_id}")


    kra_pin = updated_data_column["personal_information"]["kra_pin"]["value"]
    full_name = get_full_name(first_name,last_name)
    kra_payload = {
        "nationalId": id_number
    }
    # if "kra_details" in additional_data:
    #     kra_details = additional_data["kra_details"]
    #     logger.info(f"kra details found in additional data {kra_details} ")
    #     SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
    #                 data=json.dumps(updated_data_column),
    #                 common_data=json.dumps(common_data),
    #                 last_action="EDIT",
    #                 last_action_performed_by=request_by_username,
    #                 last_action_by_provider=provider,
    #                 last_action_performed_by_uuid=request_by_uuid,
    #                 last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
    #                 last_modified_by_uuid=request_by_uuid,
    #                 last_modified_by=request_by_username,
    #                 last_modified_by_provider=provider,
    #                 last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
    #                 additional_data=json.dumps(additional_data),
    #                 created_at_branch_code=sol_id,
    #                 created_at_branch_type="BRANCH",
    #                 application_branch_code=sol_id,
    #                 application_branch_type="BRANCH",
    #                 present_at_branch_code=sol_id,
    #                 present_at_branch_type="BRANCH",
    #                 first_name=first_name,
    #                 middle_name=middle_name,
    #                 last_name=last_name,

    #             )
    # else:
    kra_pin_check_result = kra_pin_check_wrapper(data=kra_payload,
                                                tenant=tenant,
                                                internal_reference=internal_reference,
                                                external_reference=external_reference,
                                                )
    if kra_pin_check_result["status"] == SUCCESS:
        returned_name = kra_pin_check_result.get("taxpayerName", "").strip()
        returned_pin = kra_pin_check_result.get("taxpayerPin", "")
        # name_check = returned_name.lower() == full_name.lower()
        # logger.info(f"comparing names for name check - entered name - {full_name.lower()}  and returned name - {returned_name.lower()}")
        # logger.info(f"the result of name check is ---- {name_check}")
        pin_check = returned_pin == kra_pin
        logger.info(f"comparing pins for pin check - entered pin - {kra_pin} and returned pin - {returned_pin}")
        logger.info(f"the result of pin check is ---- {pin_check}")
        #
        # kra_check = name_check and pin_check
        if pin_check:
            additional_data["kra_details"] = {
                "kra_check": True,
                "kra_pin": kra_pin,
                "full_name": full_name,
                "returned_pin": returned_pin,
                "returned_name": returned_name
            }
            SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
                data=json.dumps(updated_data_column),
                common_data=json.dumps(common_data),
                last_action="EDIT",
                last_action_performed_by=request_by_username,
                last_action_by_provider=provider,
                last_action_performed_by_uuid=request_by_uuid,
                last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                last_modified_by_uuid=request_by_uuid,
                last_modified_by=request_by_username,
                last_modified_by_provider=provider,
                last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                additional_data=json.dumps(additional_data),
                created_at_branch_code=sol_id,
                created_at_branch_type="BRANCH",
                application_branch_code=sol_id,
                application_branch_type="BRANCH",
                present_at_branch_code=sol_id,
                present_at_branch_type="BRANCH",
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                )
            
            logger.info(f"kra details ---------------{additional_data['kra_details']}")
        else:
            additional_data["kra_details"] = {
                "kra_check": False,
                "kra_pin": kra_pin,
                # "full_name": full_name,
                # "returned_pin": returned_pin,
                # "returned_name": returned_name
            }
            SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
                data=json.dumps(updated_data_column),
                common_data=json.dumps(common_data),
                last_action="EDIT",
                last_action_performed_by=request_by_username,
                last_action_by_provider=provider,
                last_action_performed_by_uuid=request_by_uuid,
                last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                last_modified_by_uuid=request_by_uuid,
                last_modified_by=request_by_username,
                last_modified_by_provider=provider,
                last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                additional_data=json.dumps(additional_data),
                created_at_branch_code=sol_id,
                created_at_branch_type="BRANCH",
                application_branch_code=sol_id,
                application_branch_type="BRANCH",
                present_at_branch_code=sol_id,
                present_at_branch_type="BRANCH",
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
            )
            logger.info(f"kra details ---------------{additional_data['kra_details']}")
            # raise StandardException(
            #     code='ER-1116',
            #     detail="INVALID NAME AND PIN",
            #     status_code=status.HTTP_400_BAD_REQUEST
            # )
    else:
        # logger.info("KRA API Failure")
        # raise StandardException(
        #     code='ER-1114',
        #     detail=kra_pin_check_result['message'],
        #     status_code=status.HTTP_400_BAD_REQUEST
        # )
        returned_name = kra_pin_check_result.get("taxpayerName", "").strip()
        returned_pin = kra_pin_check_result.get("taxpayerPin", "")
        additional_data["kra_details"] = {
            "kra_check": False,
            "kra_pin": kra_pin,
            "full_name": full_name,
            "returned_pin": returned_pin,
            "returned_name": returned_name
        }
        SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
            data=json.dumps(updated_data_column),
            common_data=json.dumps(common_data),
            last_action="EDIT",
            last_action_performed_by=request_by_username,
            last_action_by_provider=provider,
            last_action_performed_by_uuid=request_by_uuid,
            last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
            last_modified_by_uuid=request_by_uuid,
            last_modified_by=request_by_username,
            last_modified_by_provider=provider,
            last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
            additional_data=json.dumps(additional_data),
            created_at_branch_code=sol_id,
            created_at_branch_type="BRANCH",
            application_branch_code=sol_id,
            application_branch_type="BRANCH",
            present_at_branch_code=sol_id,
            present_at_branch_type="BRANCH",
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
        )
        logger.info(f"kra details ---------------{additional_data['kra_details']}")

    # IPRS CALL
    
    iprs_payload = {
        "id_type": id_type,
        "id_number": id_number,
    }
    # if "iprs_check" in additional_data:
    #     iprs_check = additional_data["iprs_check"]
    #     logger.info(f"iprs check details found in additional data ------{iprs_check}")
    #     SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
    #             data=json.dumps(updated_data_column),
    #             common_data=json.dumps(common_data),
    #             last_action="EDIT",
    #             last_action_performed_by=request_by_username,
    #             last_action_by_provider=provider,
    #             last_action_performed_by_uuid=request_by_uuid,
    #             last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
    #             last_modified_by_uuid=request_by_uuid,
    #             last_modified_by=request_by_username,
    #             last_modified_by_provider=provider,
    #             last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
    #             additional_data=json.dumps(additional_data),
    #             created_at_branch_code=sol_id,
    #             created_at_branch_type="BRANCH",
    #             application_branch_code=sol_id,
    #             application_branch_type="BRANCH",
    #             present_at_branch_code=sol_id,
    #             present_at_branch_type="BRANCH",
    #             first_name=first_name,
    #             middle_name=middle_name,
    #             last_name=last_name,

    #         )
    # else:
    if id_type == "passport":
        additional_data["iprs_check"] = False
        SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
            data=json.dumps(updated_data_column),
            common_data=json.dumps(common_data),
            last_action="EDIT",
            last_action_performed_by=request_by_username,
            last_action_by_provider=provider,
            last_action_performed_by_uuid=request_by_uuid,
            last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
            last_modified_by_uuid=request_by_uuid,
            last_modified_by=request_by_username,
            last_modified_by_provider=provider,
            last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
            additional_data=json.dumps(additional_data),
            created_at_branch_code=sol_id,
            created_at_branch_type="BRANCH",
            application_branch_code=sol_id,
            application_branch_type="BRANCH",
            present_at_branch_code=sol_id,
            present_at_branch_type="BRANCH",
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
        )
        logger.info(f"iprs details ---------------{additional_data['iprs_check']}")
    else:
        iprs_check_result = iprs_wrapper(data=iprs_payload,
                                        tenant=tenant,
                                        internal_reference=internal_reference,
                                        external_reference=external_reference
                                        )
        if iprs_check_result["status"] == SUCCESS:
            logger.info("IPRS API SUCCESS")
            returned_full_name = iprs_check_result.get("returned_full_name", "").lower()
            returned_serial_number = iprs_check_result.get("returned_serial_number", "")
            nid_serial_number_clean= nid_serial_number.strip()
            full_name_lower = full_name.lower()
            serial_number_check = returned_serial_number == nid_serial_number_clean
            iprs_name_check = returned_full_name == full_name_lower
            logger.info(f"Serial number check: entered - {nid_serial_number_clean}, returned - {returned_serial_number}, result - {serial_number_check}")
            logger.info(f"Name check: entered - {full_name_lower}, returned - {returned_full_name}, result - {iprs_name_check}")
            additional_data["iprs_check"] = serial_number_check and iprs_name_check
            SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
                data=json.dumps(updated_data_column),
                common_data=json.dumps(common_data),
                last_action="EDIT",
                last_action_performed_by=request_by_username,
                last_action_by_provider=provider,
                last_action_performed_by_uuid=request_by_uuid,
                last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                last_modified_by_uuid=request_by_uuid,
                last_modified_by=request_by_username,
                last_modified_by_provider=provider,
                last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                additional_data=json.dumps(additional_data),
                created_at_branch_code=sol_id,
                created_at_branch_type="BRANCH",
                application_branch_code=sol_id,
                application_branch_type="BRANCH",
                present_at_branch_code=sol_id,
                present_at_branch_type="BRANCH",
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
            )
            logger.info(f"iprs details ---------------{additional_data['iprs_check']}")
        else:
            logger.info("IPRS API Failure")
            additional_data["iprs_check"] = False
            SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
                data=json.dumps(updated_data_column),
                common_data=json.dumps(common_data),
                last_action="EDIT",
                last_action_performed_by=request_by_username,
                last_action_by_provider=provider,
                last_action_performed_by_uuid=request_by_uuid,
                last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                last_modified_by_uuid=request_by_uuid,
                last_modified_by=request_by_username,
                last_modified_by_provider=provider,
                last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                additional_data=json.dumps(additional_data),
                created_at_branch_code=sol_id,
                created_at_branch_type="BRANCH",
                application_branch_code=sol_id,
                application_branch_type="BRANCH",
                present_at_branch_code=sol_id,
                present_at_branch_type="BRANCH",
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
            )
            logger.info(f"iprs details ---------------{additional_data['iprs_check']}")
            # raise StandardException(code='ER-1114', detail=iprs_check_result['message'],
            #                         status_code=status.HTTP_400_BAD_REQUEST)
            
    return True


def rt_edit_risk_assessment(key_name: str,
                            tenant: str,
                            data: dict,
                            body: dict,
                            provider: str,
                            common_data: dict,
                            internal_reference: str,
                            updated_data_column: dict,
                            request_by_uuid: str,
                            request_by_username: str,
                            session_id: str):
    logger.info("Reached Risk Assessment")
    return True


def rt_edit_world_check(key_name: str,
                        tenant: str,
                        data: dict,
                        body: dict,
                        provider: str,
                        common_data: dict,
                        internal_reference: str,
                        updated_data_column: dict,
                        request_by_uuid: str,
                        request_by_username: str,
                        session_id: str):
    logger.info("Reached World Check")
    return True


def rt_edit_account_selection(key_name: str,
                              tenant: str,
                              data: dict,
                              body: dict,
                              provider: str,
                              common_data: dict,
                              internal_reference: str,
                              updated_data_column: dict,
                              request_by_uuid: str,
                              request_by_username: str,
                              session_id: str):
    logger.info("Reached Account Selection")
    product_key = updated_data_column[key_name]['account_selection']['value']['value']
    product = RetailProductMapping.objects.filter(tenant=tenant, product_key=product_key).values().first()
    product_name = product['product_name']
    SingleCIFRT.objects.filter(internal_reference=data["internal_reference"], tenant=tenant). \
        update(data=json.dumps(updated_data_column),
               common_data=json.dumps(common_data),
               last_action="EDIT",
               last_action_performed_by=request_by_username,
               last_action_by_provider=provider,
               last_action_performed_by_uuid=request_by_uuid,
               last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
               last_modified_by_uuid=request_by_uuid,
               last_modified_by=request_by_username,
               last_modified_by_provider=provider,
               last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
               customer_type='etb',
               product_id=product_key,
               product_name=product_name
               )
    return True


def rt_secondary_identification(key_name: str,
                                tenant: str,
                                data: dict,
                                body: dict,
                                provider: str,
                                common_data: dict,
                                internal_reference: str,
                                external_reference: str,
                                updated_data_column: dict,
                                request_by_uuid: str,
                                request_by_username: str,
                                session_id: str):
    logger.info(f"INSIDE RT_SECONDARY_IDENTIFICATION, updated_data-column ->  {updated_data_column}")
    customer_cif_details = updated_data_column["identification"]['customer_summary_table']['selected']
    if customer_cif_details is not None:
        fetch_customer_details_data = {
            "user_cif": customer_cif_details["custId"]
        }
        customer_details_return_object = fetch_customer_details_from_cif(data=fetch_customer_details_data,
                                                                         tenant=tenant,
                                                                         internal_reference=internal_reference,
                                                                         external_reference=external_reference,
                                                                         session_id=session_id)

        logger.info(f"customer_details_return_object: {customer_details_return_object}")
        logger.info(f"selected cif details: {customer_cif_details}")

        if customer_details_return_object["status"] == SUCCESS:
            cif = customer_cif_details["custId"]
            first_name = customer_cif_details["custFirstName"]
            last_name = customer_cif_details["custLastName"]
            email = customer_cif_details["email"]
            phone = customer_cif_details["phone"]
            sol_id = customer_cif_details["solId"]
            nationality = customer_details_return_object["details"]["data"]["DemographicDtls"]["Nationality"]
            additional_data = {"customer_details_return_object": customer_details_return_object,
                               "nationality": nationality,
                               "world_check_details": {
                                   "first_name": first_name,
                                   "middle_name": "",
                                   "last_name": last_name,
                                   "gender": customer_details_return_object["details"]["data"]['Gender'],
                                   "date_of_birth": customer_details_return_object["details"]["data"]['BirthDt'],
                                   "nationality": nationality,
                                   "preferred_address_country":
                                       customer_details_return_object["details"]["data"]['RetCustAddrInfo'][0][
                                           'Country']
                               }}

            created_sol = get_created_sol_id(request_by_uuid=request_by_uuid,
                                             provider=provider,
                                             tenant=tenant,
                                             received_sol=sol_id)
            external_reference = ExternalReference.generate_app_ref(sol_id=sol_id)

            SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
                data=json.dumps(updated_data_column),
                common_data=json.dumps(common_data),
                external_reference=external_reference,
                last_action="EDIT",
                last_action_performed_by=request_by_username,
                last_action_by_provider=provider,
                last_action_performed_by_uuid=request_by_uuid,
                last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                last_modified_by_uuid=request_by_uuid,
                last_modified_by=request_by_username,
                last_modified_by_provider=provider,
                last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
                customer_type='etb',
                additional_data=json.dumps(additional_data),
                cif=cif,
                first_name=first_name,
                last_name=last_name,
                primary_contact_number=phone,
                primary_email_address=email,
                created_at_branch_code=created_sol,
                created_at_branch_type="BRANCH",
                application_branch_code=sol_id,
                application_branch_type="BRANCH",
                present_at_branch_code=sol_id,
                present_at_branch_type="BRANCH"
            )
            return True
        else:
            logger.info("No Customer Details found for the CIF selected")
            raise StandardException(code='ER-1114', detail='No Customer Details found for the CIF selected',
                                    status_code=status.HTTP_400_BAD_REQUEST)
    else:
        logger.info("Please select CIF before Proceeding")
        raise StandardException(code='ER-1114', detail='Please select CIF before Proceeding',
                                status_code=status.HTTP_400_BAD_REQUEST)


def rt_secondary_account_information(key_name: str,
                                     tenant: str,
                                     data: dict,
                                     body: dict,
                                     provider: str,
                                     common_data: dict,
                                     internal_reference: str,
                                     external_reference: str,
                                     updated_data_column: dict,
                                     request_by_uuid: str,
                                     request_by_username: str,
                                     session_id: str):
    logger.info("Inside Secondary Account Information Screen")
    scheme_code = updated_data_column["account_information"]["scheme_code"]["value"]["value"]
    product_details = RetailProductMapping.objects.filter(scheme_code=scheme_code).first()
    product_id = product_details.product_key
    product_name = product_details.product_name
    logger.info(f"Product Name: {product_name}")
    logger.info(f"Product ID: {product_id}")
    SingleCIFRT.objects.filter(tenant=tenant, internal_reference=internal_reference).update(
        data=json.dumps(updated_data_column),
        common_data=json.dumps(common_data),
        last_action="EDIT",
        last_action_performed_by=request_by_username,
        last_action_by_provider=provider,
        last_action_performed_by_uuid=request_by_uuid,
        last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
        last_modified_by_uuid=request_by_uuid,
        last_modified_by=request_by_username,
        last_modified_by_provider=provider,
        last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
        customer_type='etb',
        product_id=product_id,
        product_name=product_name
    )
    return True

def rt_secondary_personal_information(key_name: str,
                                     tenant: str,
                                     data: dict,
                                     body: dict,
                                     provider: str,
                                     common_data: dict,
                                     internal_reference: str,
                                     external_reference: str,
                                     updated_data_column: dict,
                                     request_by_uuid: str,
                                     request_by_username: str,
                                     session_id: str):
    logger.info("Inside Secondary personal Information Screen")
    obj = SingleCIFRT.objects.get(internal_reference=data["internal_reference"], tenant=tenant)
    logger.info(f"object fetched{obj.__dict__}")
    customer_type = obj.customer_type
    # if updated_data_column["secondary_personal_information"]["product_type_staff"]["value"]["value"] == "":
    #         product=updated_data_column["secondary_personal_information"]["product_type_agent"]["value"]["value"]
    # else:
    #     product=updated_data_column["secondary_personal_information"]["product_type_staff"]["value"]["value"]

    #     logger.info(f"product is ------{product}")
    # product = RetailProductMapping.objects.filter(tenant=tenant, product_key=product).values().first()
    product_name = ""
    if updated_data_column["secondary_personal_information"]["product_type_staff"]["value"]["label"] == "":
        product_name=updated_data_column["secondary_personal_information"]["product_type_agent"]["value"]["label"]
    else:
        product_name=updated_data_column["secondary_personal_information"]["product_type_staff"]["value"]["label"]
    logger.info(f"product_name-->{product_name}")
    print(f"customer type is {customer_type}")
    try:
        additional_data = json.loads(obj.additional_data)
    except TypeError as e:
        logger.debug(f"Additional Data Found Empty : {e}")
        additional_data = {}
    additional_data["kra_details"] = {
                    "kra_check": True,
                    "kra_pin": "",
                    "full_name": "",
                    "returned_pin": "",
                    "returned_name": ""
                }
    first_name = updated_data_column["secondary_personal_information"]["first_name"]["value"]
    middle_name = updated_data_column["secondary_personal_information"]["middle_name"]["value"]
    last_name = updated_data_column["secondary_personal_information"]["last_name"]["value"]
    full_name = f"{first_name} {middle_name} {last_name}"
    sol_id = updated_data_column["secondary_personal_information"]["branch_selection"]["value"]["value"]
    logger.info(f"values: sol_id {sol_id}")

    additional_data["iprs_check"] = True
    SingleCIFRT.objects.filter(tenant=tenant, internal_reference=data["internal_reference"]).update(
        data=json.dumps(updated_data_column),
        common_data=json.dumps(common_data),
        last_action="EDIT",
        last_action_performed_by=request_by_username,
        last_action_by_provider=provider,
        last_action_performed_by_uuid=request_by_uuid,
        last_action_perform_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
        last_modified_by_uuid=request_by_uuid,
        last_modified_by=request_by_username,
        last_modified_by_provider=provider,
        last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP)),
        additional_data=json.dumps(additional_data),
        product_name = product_name,
        created_at_branch_code=sol_id,
        created_at_branch_type="BRANCH",
        application_branch_code=sol_id,
        application_branch_type="BRANCH",
        present_at_branch_code=sol_id,
        present_at_branch_type="BRANCH",
        first_name=first_name,
        middle_name=middle_name,
        last_name=last_name,
        
    )
    return True
