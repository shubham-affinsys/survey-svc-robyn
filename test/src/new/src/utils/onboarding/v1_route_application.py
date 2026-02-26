# import json
# import logging
# import importlib
# from datetime import datetime
# import pytz
# from routing.utils import find_routing_entries
# from routing.utils import perform_routing
# from onboarding.helpers.v1.application_utils import (
#     edit_application_helper,
# )
# from onboarding.selectors.get_path import get_path
# from ...external_api.config.core_config import TIME_STAMP, SUCCESS
# from onboarding.helpers.v1.application_utils import get_latest_version_application
# from onboarding.helpers.v1.config.publish_to_eventlogger import publish_onboard_event
# from ..v1_get_onboard_payload_for_triggers import get_onboard_payload_application_route
# from ..build_subapplications.route_all_joint_subapps import process_subapps
# from ..build_subapplications.create_loan_contract_subapp import create_loan_contract_subapplication
# from .pick_routing_param import pick_routing_param
# from ...utils.publishers.application_event_publish import publish_application_event

# logger = logging.getLogger(__name__)

# def route_application(headers: dict, body: dict, identity: dict, query_params: dict):
#     tenant = identity['tenant']
#     internal_reference = body['internal_reference']
#     action_code= body['action_code']['value']['value']
#     logger.info(f"body received for route application staff ---- {body}")
#     application_dict = get_latest_version_application(internal_reference=internal_reference,
#                                                       tenant=tenant)
#     logger.warning(f"the latest application data ---- {application_dict}")
#     customer_type = application_dict['customer_type']
#     queue_code = application_dict['queue_code']
#     comments = body.get("comments", "")

#     if(application_dict.get('application_type', 'retail')=='joint' and action_code == 'ROUTE_SUBAPPS'):
#         process_subapps(headers=headers, body=body, identity=identity, application_dict=application_dict, action_code=action_code, query_params=query_params)
    
#     elif(application_dict.get('application_type', 'joint')=='loans' and action_code == 'APPROVE'):
#         try:
#             publish_application_event(
#                 payload=application_dict,
#                 event_type=action_code,
#                 tenant="bbmaster"
#             )
#         except Exception as e:
#                 logger.error(f"Error publishing application event: {e}", exc_info=True)
#         create_loan_contract_subapplication(headers=headers, body=body, identity=identity, query_params=query_params, application_dict=application_dict)

#         record_update = {
#             "internal_reference": internal_reference,
#             "external_reference": application_dict.get('external_reference', ''),
#             "tenant": tenant,
#             "version_no": application_dict.get('version_no', ''),
#             "last_action": "APPROVE",
#             "last_action_performed_by": identity['request_by_username'],
#             "last_action_by_provider": identity['provider'],
#             "last_action_performed_by_uuid": identity['request_by_uuid'],
#             "last_action_perform_timestamp": datetime.now(
#                         pytz.timezone(TIME_STAMP)
#                     ),
#             "queue_code": "QSUCCESS",
#             "queue_name": "Contract Created Successfully",
#             "last_modified_by_uuid": identity['request_by_uuid'],
#             "last_modified_by": identity['request_by_username'],
#             "last_modified_by_provider": identity['provider'],
#             "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
#         }
#         response = edit_application_helper(data=record_update, identity=identity, action="EDIT",
#                                            change_summary=f'Application {internal_reference} approved and routed to SUCCESS queue')
#         if response:
#             result = {"status": SUCCESS, "message": f"Contract Created for Application {internal_reference} Successfully!"}
#             return result


#     try:
#         additional_data = application_dict["additional_data"]
#     except Exception as e:
#         logger.warning(f"additional_data not found")
#         additional_data = {}

#     source_branch_code = 'SOURCEBRANCH'

#     selectables = {
#         "tenant": "tenant",
#         "route_name": "route_name",
#         "source_attributes": "source_attributes",
#         "destination_attributes": "destination_attributes",
#         "route_condition_id": "route_condition_id",
#         "additional_attributes": "additional_attributes",
#         "action_code": "action_code",
#         "route_id": "route_id"
#     }
#     filters = {
#         "source_branch_code": f'{source_branch_code}',
#         "customer_type": f'{customer_type}',
#         "from_queue_code": f'{queue_code}',
#         "action_code": f'{action_code}'
#     }
#     filter_paths = {
#         "source_branch_code": 'source_attributes->>from_branch_code',
#         "customer_type": 'source_attributes->>customer_type',
#         "from_queue_code": 'source_attributes->>from_queue_code',
#         "action_code": "action_code"
#     }
#     logger.warning(f"the filters are {filters}")
#     logger.warning(f"the filter paths are {filter_paths}")
#     logger.warning(f"the selectables are {selectables}")
#     logger.warning(f"the tenant is {tenant}")
#     routing_entries = find_routing_entries(selectables=selectables,
#                                            tenant=tenant,
#                                            filter_paths=filter_paths,
#                                            filters=filters)
#     logger.warning(f"routing entries ---- {routing_entries}")
#     routing_data = pick_routing_param(additional_data=additional_data,
#                                       data=application_dict)
#     logger.warning(f"routing data ---- {routing_data}")

#     if routing_entries:
#         for i in routing_entries:
#             logger.warning(f"the entry is -- {i}")

#             response, destination_attributes, additional_attributes = perform_routing(route_id=i['route_id'],
#                                                                                       tenant=tenant,
#                                                                                       data=routing_data)
#             logger.warning(f"the response is -- {response}")
#             logger.warning(f"the destination_attributes  are -- {destination_attributes}")
#             logger.warning(f"the additional_attributes  are -- {additional_attributes}")

#             route_dump = i
#             if response:
#                 method_name = additional_attributes['callback_method']
#                 path = f"{get_path(tenant)}.triggers.onboarding.{method_name}"
#                 method_obj = importlib.import_module(path)
#                 importlib.reload(method_obj)
#                 output = method_obj.submit_application(
#                     headers=headers,
#                     routing_payload=body,
#                     route_dump=route_dump,
#                     application_dict=application_dict,
#                     destination_attributes=destination_attributes,
#                     additional_attributes=additional_attributes,
#                     identity=identity,
#                     query_params=query_params,
#                     comments=comments
#                 )
#                 logger.info(f"OUTPUT FROM v1_route_application: --- {output}")
#                 application_dict = get_latest_version_application(internal_reference=internal_reference, tenant=tenant)
#                 onboard_payload = get_onboard_payload_application_route(application_dict, identity)
#                 publish_onboard_event(onboard_payload, tenant)
#                 if destination_attributes.get('to_queue_code') == 'QSUCCESS' and application_dict.get('application_type', 'retail') == 'loans':
#                     logger.info(f"Application {internal_reference} routed to SUCCESS queue")
#                     logger.info(f"{'*'*10}CREATING SUBAPPLICATION FOR loan contract{'*'*10}")
#                     create_loan_contract_subapplication(
#                         headers=headers,
#                         body=body,
#                         identity=identity,
#                         query_params=query_params,
#                         application_dict=application_dict,
#                     )
#                 return output
#             else:
#                 pass
#     else:
#         raise

import pytz
from datetime import datetime
import random
from onboarding.helpers.v1.application_utils import get_latest_version_application, edit_application_helper
from onboarding.helpers.v1.config.constants import SUCCESS
from ...utils.onboarding.email_templates.application_rejection_email_template import \
    send_email_template_application_rejection

from .email_templates.account_opening_successfull_email_template_corporate import send_email_template_account_successful_corporate
from .email_templates.account_opening_successfull_email_template_personal_loan import send_email_template_account_successful_personal_loan
from .email_templates.account_opening_successfull_car_finance import send_email_template_account_successful_car_finance
from .email_templates.offer_sent_cf_email import send_email_template_offer_successful_car_finance
from .email_templates.account_opening_successfull_bundled import send_email_template_account_successful_bundled
from .email_templates.account_opening_successfull_joint import send_email_template_account_successful_joint
from .email_templates.account_opening_successfull_email_template_loan import send_email_template_account_successful_loan
from .email_templates.account_opening_successfull_email_template_sme_loan import send_email_template_account_successful_sme_loan
from .email_templates.account_opening_successfull_email_template_retail import send_email_template_account_successful_retail
from .email_templates.account_opening_successfull_email_template_mortgage_loan import send_email_template_account_successful_mortgage_loan
from .email_templates.account_opening_successfull_mudaraba_deposit import send_email_template_account_successful_mudaraba_deposit
from .email_templates.account_opening_successfull_current_account import send_email_template_account_successful_current_account
from rest_framework import status
from lib.exception_handling import StandardException

import logging

logger = logging.getLogger(__name__)
TIME_STAMP = 'UTC'


def route_application(headers: dict, body: dict, identity: dict, query_params: dict):
    try:
        tenant = identity['tenant']
        action = body.get('action_code', {}).get("value", {}).get("value", "")
        internal_reference = body['internal_reference']
        latest_application_object = get_latest_version_application(internal_reference=internal_reference,
                                                                   tenant=tenant)
        logger.info(f"latest_application_object : {latest_application_object}")
        version_no = latest_application_object['version_no']
        comments = body.get('comments', {}).get("value", "")
        cr_queue_code = latest_application_object.get("queue_code")

        if cr_queue_code == "QOFFER":
            if action == 'APPROVE':
                try:
                    record_update = {
                        "tenant": tenant,
                        "internal_reference": internal_reference,
                        "version_no": version_no,
                        "customer_type": "ntb",
                        "queue_code": "QAPPROVE",
                        "queue_name": "Approval pending",
                        "last_action": action,
                        "last_action_performed_by": identity['request_by_username'],
                        "last_action_by_provider": identity['provider'],
                        "last_action_performed_by_uuid": identity['request_by_uuid'],
                        "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "last_modified_by_uuid": identity['request_by_uuid'],
                        "last_modified_by": identity['request_by_username'],
                        "last_modified_by_provider": identity['provider'],
                        "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    }
                    update_response = edit_application_helper(data=record_update,
                                                        identity=identity,
                                                        action="EDIT",
                                                        comments="Offer has been signed and uploaded",
                                                        change_summary=comments
                                                        )
                    return {'status': 'success', 'message': 'Application Sent for Approval Successfully'}
                except Exception as e:
                    raise StandardException(str(e), status.HTTP_500_INTERNAL_SERVER_ERROR)
            elif action == 'REJECT':
                record_update = {
                    "tenant": tenant,
                    "internal_reference": internal_reference,
                    "version_no": version_no,
                    "customer_type": "ntb",
                    "queue_code": "QREJECT",
                    "queue_name": "Rejected",
                    "last_action": action,
                    "last_action_performed_by": identity['request_by_username'],
                    "last_action_by_provider": identity['provider'],
                    "last_action_performed_by_uuid": identity['request_by_uuid'],
                    "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "last_modified_by_uuid": identity['request_by_uuid'],
                    "last_modified_by": identity['request_by_username'],
                    "last_modified_by_provider": identity['provider'],
                    "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "rejected_by_uuid": identity['request_by_uuid'],
                    "rejected_by": identity['request_by_username'],
                    "rejected_by_provider": identity['provider'],
                    "rejected_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
                }
                update_response = edit_application_helper(data=record_update,
                                                        identity=identity,
                                                        action="EDIT",
                                                        comments=comments,
                                                        change_summary=comments
                                                        )
                
                send_email_template_application_rejection(latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", "").get("value", ""))

                logger.warning(f"Update Response : {update_response}")
                return {"status": SUCCESS, "message": f"Application {internal_reference} Rejected Successfully!"}

        elif cr_queue_code == 'QCREDIT':
            if action == 'APPROVE':
                try:
                    account_number = random.randint(10 ** 11, 10 ** 12 - 1)
                    cif = random.randint(10 ** 11, 10 ** 12 - 1)
                    record_update = {
                        "tenant": tenant,
                        "internal_reference": internal_reference,
                        "version_no": version_no,
                        "customer_type": "ntb",
                        "queue_code": "QOFFER",
                        "queue_name": "Approval Pending",
                        "last_action": action,
                        "last_action_performed_by": identity['request_by_username'],
                        "last_action_by_provider": identity['provider'],
                        "last_action_performed_by_uuid": identity['request_by_uuid'],
                        "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "last_modified_by_uuid": identity['request_by_uuid'],
                        "last_modified_by": identity['request_by_username'],
                        "last_modified_by_provider": identity['provider'],
                        "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    }
                    update_response = edit_application_helper(data=record_update,
                                                        identity=identity,
                                                        action="EDIT",
                                                        comments=comments,
                                                        change_summary=comments
                                                        )

                    logger.warning(f"Update Response : {update_response}")
                    send_email_template_offer_successful_car_finance(
                        latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", "").get("value", "")
                    )                                                                                                                                       
                    
                    return {'status': 'success', 'message': 'Offer rolled out to customer Successfully'}
                except Exception as e:
                    raise StandardException(str(e), status.HTTP_500_INTERNAL_SERVER_ERROR)
            elif action == 'REJECT':
                record_update = {
                    "tenant": tenant,
                    "internal_reference": internal_reference,
                    "version_no": version_no,
                    "customer_type": "ntb",
                    "queue_code": "QREJECT",
                    "queue_name": "Rejected",
                    "last_action": action,
                    "last_action_performed_by": identity['request_by_username'],
                    "last_action_by_provider": identity['provider'],
                    "last_action_performed_by_uuid": identity['request_by_uuid'],
                    "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "last_modified_by_uuid": identity['request_by_uuid'],
                    "last_modified_by": identity['request_by_username'],
                    "last_modified_by_provider": identity['provider'],
                    "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "rejected_by_uuid": identity['request_by_uuid'],
                    "rejected_by": identity['request_by_username'],
                    "rejected_by_provider": identity['provider'],
                    "rejected_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
                }
                update_response = edit_application_helper(data=record_update,
                                                        identity=identity,
                                                        action="EDIT",
                                                        comments=comments,
                                                        change_summary=comments
                                                        )
                
                send_email_template_application_rejection(latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))

                logger.warning(f"Update Response : {update_response}")
                return {"status": SUCCESS, "message": f"Application {internal_reference} Rejected Successfully!"}
        
        elif cr_queue_code == 'QCOMPLIANCE':
            if action == 'APPROVE':
                try:
                    account_number = random.randint(10 ** 11, 10 ** 12 - 1)
                    cif = random.randint(10 ** 11, 10 ** 12 - 1)
                    record_update = {
                        "tenant": tenant,
                        "internal_reference": internal_reference,
                        "version_no": version_no,
                        "additional_keys": {
                            "account_num1": account_number,
                            "cif": cif
                        },
                        "customer_type": "ntb",
                        "queue_code": "QREVIEW",
                        "queue_name": "Account Created",
                        "last_action": action,
                        "last_action_performed_by": identity['request_by_username'],
                        "last_action_by_provider": identity['provider'],
                        "last_action_performed_by_uuid": identity['request_by_uuid'],
                        "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "last_modified_by_uuid": identity['request_by_uuid'],
                        "last_modified_by": identity['request_by_username'],
                        "last_modified_by_provider": identity['provider'],
                        "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "submit_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "submit_by_uuid": identity['request_by_uuid'],
                        "submit_by": identity['request_by_username'],
                        "submit_by_provider": identity['provider']
                    }
                    update_response = edit_application_helper(data=record_update,
                                                            identity=identity,
                                                            action="EDIT",
                                                            comments=comments,
                                                            change_summary=comments
                                                            )
                    send_email_template_account_successful_car_finance(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""),account_number=account_number)

                    logger.warning(f"Update Response : {update_response}")
                    return {"status": SUCCESS, "message": f"Financing Account Created Successfully with account Number {account_number}" }
                except Exception as e:
                    raise StandardException(str(e), status.HTTP_500_INTERNAL_SERVER_ERROR)
            elif action == 'REJECT':
                record_update = {
                    "tenant": tenant,
                    "internal_reference": internal_reference,
                    "version_no": version_no,
                    "customer_type": "ntb",
                    "queue_code": "QREJECT",
                    "queue_name": "Rejected",
                    "last_action": action,
                    "last_action_performed_by": identity['request_by_username'],
                    "last_action_by_provider": identity['provider'],
                    "last_action_performed_by_uuid": identity['request_by_uuid'],
                    "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "last_modified_by_uuid": identity['request_by_uuid'],
                    "last_modified_by": identity['request_by_username'],
                    "last_modified_by_provider": identity['provider'],
                    "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "rejected_by_uuid": identity['request_by_uuid'],
                    "rejected_by": identity['request_by_username'],
                    "rejected_by_provider": identity['provider'],
                    "rejected_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
                }
                update_response = edit_application_helper(data=record_update,
                                                        identity=identity,
                                                        action="EDIT",
                                                        comments=comments,
                                                        change_summary=comments
                                                        )
                
                send_email_template_application_rejection(latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))

                logger.warning(f"Update Response : {update_response}")
                return {"status": SUCCESS, "message": f"Application {internal_reference} Rejected Successfully!"}
                    

        elif cr_queue_code == 'QVERIFY': 
            if action == 'APPROVE':
                try:
                    account_number = random.randint(10 ** 11, 10 ** 12 - 1)
                    cif = random.randint(10 ** 11, 10 ** 12 - 1)
                    if latest_application_object.get('product_name') == "Murabaha Financing":
                        record_update = {
                            "tenant": tenant,
                            "internal_reference": internal_reference,
                            "version_no": version_no,
                            "customer_type": "ntb",
                            "queue_code": "QCREDIT",
                            "queue_name": "Credit Decision Pending",
                            "last_action": action,
                            "last_action_performed_by": identity['request_by_username'],
                            "last_action_by_provider": identity['provider'],
                            "last_action_performed_by_uuid": identity['request_by_uuid'],
                            "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                            "last_modified_by_uuid": identity['request_by_uuid'],
                            "last_modified_by": identity['request_by_username'],
                            "last_modified_by_provider": identity['provider'],
                            "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                            "submit_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                            "submit_by_uuid": identity['request_by_uuid'],
                            "submit_by": identity['request_by_username'],
                            "submit_by_provider": identity['provider']
                        }
                        update_response = edit_application_helper(data=record_update,
                                                                identity=identity,
                                                                action="EDIT",
                                                                comments=comments,
                                                                change_summary=comments
                                                                )
                        return {"status": SUCCESS, "message": "Submitted to Credit Decisioning Queue"}
                    
                    acc_num2 = ""
                    if latest_application_object.get('product_name') == "Corporate Account":
                        acc_num2 = random.randint(10 ** 11, 10 ** 12 - 1)

                    record_update = {
                        "tenant": tenant,
                        "internal_reference": internal_reference,
                        "version_no": version_no,
                        "additional_keys": {
                            "account_num1": account_number,
                            "account_num2": acc_num2,
                            "cif": cif
                        },
                        "customer_type": "ntb",
                        "queue_code": "QREVIEW",
                        "queue_name": "Account Created",
                        "last_action": action,
                        "last_action_performed_by": identity['request_by_username'],
                        "last_action_by_provider": identity['provider'],
                        "last_action_performed_by_uuid": identity['request_by_uuid'],
                        "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "last_modified_by_uuid": identity['request_by_uuid'],
                        "last_modified_by": identity['request_by_username'],
                        "last_modified_by_provider": identity['provider'],
                        "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "submit_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "submit_by_uuid": identity['request_by_uuid'],
                        "submit_by": identity['request_by_username'],
                        "submit_by_provider": identity['provider']
                    }
                    update_response = edit_application_helper(data=record_update,
                                                            identity=identity,
                                                            action="EDIT",
                                                            comments=comments,
                                                            change_summary=comments
                                                            )
                    logger.warning(f"PRODUCT NAME : {latest_application_object.get('product_name')}")
                    if latest_application_object.get('product_name') == 'Corporate Account':
                        send_email_template_account_successful_corporate(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))
                        message = f"Account Created Successfully! with account Number {account_number} and Subsidary account Number {acc_num2}"
                    elif latest_application_object.get('product_name') == 'Savings Account':
                        send_email_template_account_successful_retail(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))
                        message = f"Account Created Successfully! with account Number {account_number}"
                    elif latest_application_object.get('product_name') == 'Commercial Vehicle Financing':
                        send_email_template_account_successful_loan(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))
                        message = f"Loan approved successfully  Reference No : {internal_reference}"
                    elif latest_application_object.get('product_name') == 'Mortgage loan':
                        send_email_template_account_successful_mortgage_loan(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))
                        message = f"Loan approved successfully  Reference No : {internal_reference}"
                    elif latest_application_object.get('product_name') == 'Personal Loan':
                        send_email_template_account_successful_personal_loan(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))
                        message = f"Loan approved successfully  Reference No : {internal_reference}"
                    elif latest_application_object.get('product_name') == "Startup SME Loan":
                        send_email_template_account_successful_sme_loan(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))
                        message = f"Loan approved successfully  Reference No : {internal_reference}"
                    elif latest_application_object.get('product_name') == "Working Capital Loan":
                        send_email_template_account_successful_sme_loan(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))
                        message = f"Loan approved successfully  Reference No : {internal_reference}"
                    elif latest_application_object.get('product_name') == "Mudaraba Deposit":
                        send_email_template_account_successful_mudaraba_deposit(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""),account_number=account_number)
                        message = f"Deposit Account Created Successfully with account Number {account_number}"
                    elif latest_application_object.get('product_name') == "Joint Account":
                        send_email_template_account_successful_joint(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""),account_number=account_number)
                        message = f"Joint Account Created Successfully with account Number {account_number}"
                    elif latest_application_object.get('product_name') == "Bundled Accounts":
                        send_email_template_account_successful_bundled(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""),account_number=account_number)
                        message = f"Bundled Account Created Successfully with account Number {account_number}"
                    elif latest_application_object.get('product_name') == "Murabaha Financing":
                        send_email_template_account_successful_car_finance(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""),account_number=account_number)
                        message = f"Financing Account Created Successfully with account Number {account_number}"
                    elif latest_application_object.get('product_name') == "Current Account":
                        send_email_template_account_successful_current_account(email_address=latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""),account_number=account_number)
                        message = f"Current Account Created Successfully with account Number {account_number}"
                    else:
                        logger.warning(f"Update Response : {update_response}")
                        message = f"Account Created Successfully! with account Number {account_number}"
                    return {"status": SUCCESS, "message": message}
                except Exception as e:
                    raise StandardException(code='ER-1114', detail="Something Went Wrong, Please try again later",
                                            status_code=status.HTTP_400_BAD_REQUEST)
            elif action == 'REJECT':
                record_update = {
                    "tenant": tenant,
                    "internal_reference": internal_reference,
                    "version_no": version_no,
                    "customer_type": "ntb",
                    "queue_code": "QREJECT",
                    "queue_name": "Rejected",
                    "last_action": action,
                    "last_action_performed_by": identity['request_by_username'],
                    "last_action_by_provider": identity['provider'],
                    "last_action_performed_by_uuid": identity['request_by_uuid'],
                    "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "last_modified_by_uuid": identity['request_by_uuid'],
                    "last_modified_by": identity['request_by_username'],
                    "last_modified_by_provider": identity['provider'],
                    "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "rejected_by_uuid": identity['request_by_uuid'],
                    "rejected_by": identity['request_by_username'],
                    "rejected_by_provider": identity['provider'],
                    "rejected_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
                }
                update_response = edit_application_helper(data=record_update,
                                                        identity=identity,
                                                        action="EDIT",
                                                        comments=comments,
                                                        change_summary=comments
                                                        )
                
                send_email_template_application_rejection(latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))

                logger.warning(f"Update Response : {update_response}")
                return {"status": SUCCESS, "message": f"Application {internal_reference} Rejected Successfully!"}
            else:
                logger.exception(f"Unknown Exception")
                raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
        elif cr_queue_code == 'QREVIEW':
            if action == 'APPROVE':
                try:
                    record_update = {
                        "tenant": tenant,
                        "internal_reference": internal_reference,
                        "version_no": version_no,
                        "customer_type": "ntb",
                        "queue_code": "QSUCCESS",
                        "queue_name": "Completed",
                        "last_action": 'EDIT',
                        "last_action_performed_by": identity['request_by_username'],
                        "last_action_by_provider": identity['provider'],
                        "last_action_performed_by_uuid": identity['request_by_uuid'],
                        "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "last_modified_by_uuid": identity['request_by_uuid'],
                        "last_modified_by": identity['request_by_username'],
                        "last_modified_by_provider": identity['provider'],
                        "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "submit_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                        "submit_by_uuid": identity['request_by_uuid'],
                        "submit_by": identity['request_by_username'],
                        "submit_by_provider": identity['provider']
                    }
                    update_response = edit_application_helper(data=record_update,
                                                            identity=identity,
                                                            action="EDIT",
                                                            comments=comments,
                                                            change_summary=comments
                                                            )
                    return {"status": SUCCESS, "message": f"Application {internal_reference}  Approved Successfully!"}
                except Exception as e:
                    raise StandardException(code='ER-1114', detail="Something Went Wrong, Please try again later",
                                            status_code=status.HTTP_400_BAD_REQUEST)
            elif action == 'REJECT':
                record_update = {
                    "tenant": tenant,
                    "internal_reference": internal_reference,
                    "version_no": version_no,
                    "customer_type": "ntb",
                    "queue_code": "QREJECT",
                    "queue_name": "Account Freezed",
                    "last_action": action,
                    "last_action_performed_by": identity['request_by_username'],
                    "last_action_by_provider": identity['provider'],
                    "last_action_performed_by_uuid": identity['request_by_uuid'],
                    "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "last_modified_by_uuid": identity['request_by_uuid'],
                    "last_modified_by": identity['request_by_username'],
                    "last_modified_by_provider": identity['provider'],
                    "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "rejected_by_uuid": identity['request_by_uuid'],
                    "rejected_by": identity['request_by_username'],
                    "rejected_by_provider": identity['provider'],
                    "rejected_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
                }
                update_response = edit_application_helper(data=record_update,
                                                        identity=identity,
                                                        action="EDIT",
                                                        comments=comments,
                                                        change_summary=comments
                                                        )
                
                send_email_template_application_rejection(latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))

                logger.warning(f"Update Response : {update_response}")
                return {"status": SUCCESS, "message": f"Application {internal_reference} Freezed Successfully!"}
            elif action == 'NEED_INFO':
                record_update = {
                    "tenant": tenant,
                    "internal_reference": internal_reference,
                    "version_no": version_no,
                    "customer_type": "ntb",
                    "queue_code": "QEXCEPTION",
                    "queue_name": "Needs Clarification",
                    "last_action": action,
                    "last_action_performed_by": identity['request_by_username'],
                    "last_action_by_provider": identity['provider'],
                    "last_action_performed_by_uuid": identity['request_by_uuid'],
                    "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "last_modified_by_uuid": identity['request_by_uuid'],
                    "last_modified_by": identity['request_by_username'],
                    "last_modified_by_provider": identity['provider'],
                    "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
                }
                update_response = edit_application_helper(data=record_update,
                                                        identity=identity,
                                                        action="EDIT",
                                                        comments=comments,
                                                        change_summary=comments
                                                        )
                logger.warning(f"Update Response : {update_response}")
                return {"status": SUCCESS, "message": f"Application {internal_reference} sent for Clarification Successfully!"}
            else:
                logger.exception(f"Unknown Exception")
                raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
        elif cr_queue_code == 'QEXCEPTION':
            logger.info(f"Application is in Needs Clarification Queue")
            if action == "SUBMIT":
                record_update = {
                    "tenant": tenant,
                    "internal_reference": internal_reference,
                    "version_no": version_no,
                    "customer_type": "ntb",
                    "queue_code": "QREVIEW",
                    "queue_name": "Clarification Verified",
                    "last_action": action,
                    "last_action_performed_by": identity['request_by_username'],
                    "last_action_by_provider": identity['provider'],
                    "last_action_performed_by_uuid": identity['request_by_uuid'],
                    "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "last_modified_by_uuid": identity['request_by_uuid'],
                    "last_modified_by": identity['request_by_username'],
                    "last_modified_by_provider": identity['provider'],
                    "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
                }
                update_response = edit_application_helper(data=record_update,
                                                        identity=identity,
                                                        action="EDIT",
                                                        comments=comments,
                                                        change_summary=comments
                                                        )
                logger.warning(f"Update Response : {update_response}")
                return {"status": SUCCESS, "message": f"Application {internal_reference} Submitted Successfully!"}
            elif action == "REJECT":
                record_update = {
                    "tenant": tenant,
                    "internal_reference": internal_reference,
                    "version_no": version_no,
                    "customer_type": "ntb",
                    "queue_code": "QREJECT",
                    "queue_name": "Rejected",
                    "last_action": action,
                    "last_action_performed_by": identity['request_by_username'],
                    "last_action_by_provider": identity['provider'],
                    "last_action_performed_by_uuid": identity['request_by_uuid'],
                    "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "last_modified_by_uuid": identity['request_by_uuid'],
                    "last_modified_by": identity['request_by_username'],
                    "last_modified_by_provider": identity['provider'],
                    "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
                    "rejected_by_uuid": identity['request_by_uuid'],
                    "rejected_by": identity['request_by_username'],
                    "rejected_by_provider": identity['provider'],
                    "rejected_timestamp": datetime.now(pytz.timezone(TIME_STAMP))
                }
                update_response = edit_application_helper(data=record_update,
                                                        identity=identity,
                                                        action="EDIT",
                                                        comments=comments,
                                                        change_summary=comments
                                                        )
                
                send_email_template_application_rejection(latest_application_object.get('data', {}).get('otp_verification', {}).get("email_id", {}).get("value", ""))

                logger.warning(f"Update Response : {update_response}")
                return {"status": SUCCESS, "message": f"Application {internal_reference} Rejected Successfully!"}
            else:
                logger.exception(f"UNHANDLED ACTION CODE FOUND")
                raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
        else:
            logger.exception(f"Unknown Exception")
            raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        raise StandardException(code='ER-1114', detail="Something Went Wrong, Please try again later",
                                status_code=status.HTTP_400_BAD_REQUEST)

