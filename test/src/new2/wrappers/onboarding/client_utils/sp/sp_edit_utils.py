import json
import logging
from datetime import datetime
import pytz
from lib.exception_handling import StandardException
from .sp_corp_cust_enquiry import corp_cust_enquiry
from .sp_dedup_verify import sp_dedup_verify
from .sp_document_inquiry_wrapper_function import document_inquiry_sp_wrapper_function
from .sp_validate_nid_wrapper_function import sp_validate_nid_wrapper_function
from ....config.application_config import TIME_STAMP
from retail_onboarding.models import SingleCIFSP, SPProductMapping
from onboarding_service.models import BranchConfig

logger = logging.getLogger(__name__)


def sp_edit_sp_identification(key_name: str,
                              tenant: str,
                              data: dict,
                              body: dict,
                              common_data: dict,
                              internal_reference: str,
                              updated_data_column: dict,
                              request_by_uuid: str,
                              request_by_username: str,
                              provider : str,
                              session_id: str):
    """
    The sp_edit_sp_identification function is used to edit the identification data of a single person. It takes in
    the following parameters: key_name: The name of the key that will be used to access this data from within other
    functions. tenant: The tenant for which this function is being run. This determines what database will be
    accessed and modified by this function. data: A dictionary containing all of the information about an
    application, including its internal reference number, external reference number, and common_data object (which
    contains all relevant information about an application). This parameter should not need to be changed or modified
    in any way when running

    :param key_name: str: Identify the type of application
    :param tenant: str: Get the tenant name
    :param data: dict: Get the internal_reference of the application
    :param body: dict: Pass the data to be updated
    :param common_data: dict: Store the common data of the application
    :param internal_reference: str: Get the data from the database
    :param updated_data_column: dict: Update the data column in the database
    :param request_by_uuid: str: Get the user id of the person who is making this request
    :param request_by_username: str: Identify the user who is making the request
    :param session_id: str: Get the session id from the request
    :return: A boolean value
    """
    try:
        reg_number = updated_data_column[key_name]['registration_number']['value']
        resp = corp_cust_enquiry(registration_number=reg_number,
                                 session_id=session_id,
                                 tenant=tenant,
                                 internal_reference=internal_reference,
                                 key_name=key_name,
                                 external_reference=data['external_reference'],
                                 updated_data=updated_data_column)

        SingleCIFSP.objects.filter(internal_reference=data["internal_reference"]). \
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
                   last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
                   )
        return True
    except StandardException as e:
        logger.exception(f"StandardException Exception Occurred (edit_sp_application) : {e}")
        raise


def sp_edit_sp_product_selection(key_name: str,
                                 tenant: str,
                                 data: dict,
                                 body: dict,
                                 common_data: dict,
                                 internal_reference: str,
                                 updated_data_column: dict,
                                 request_by_uuid: str,
                                 request_by_username: str,
                                 provider: str,
                                 session_id: str):
    """
    The sp_edit_sp_product_selection function is used to edit the product selection of a single CIF.
        It takes in the following parameters:
            key_name: The name of the key that will be used to access data from updated_data_column.
            tenant: The tenant for which this function is being called.
            data: A dictionary containing all information about a single CIF, including its internal reference number and
                common data (if any). This parameter should not be modified by this function.
            body: A dictionary containing all information about a single CIF, including its internal reference number and
                common

    :param key_name: str: Identify the key in the data dictionary
    :param tenant: str: Identify the tenant
    :param data: dict: Get the data from the database
    :param body: dict: Store the data that is to be updated in the database
    :param common_data: dict: Store the common data of a customer
    :param internal_reference: str: Identify the record in the database
    :param updated_data_column: dict: Update the data column of the singlecifsp table
    :param request_by_uuid: str: Store the uuid of the user who is performing this action
    :param request_by_username: str: Store the username of the user who is performing this action
    :param provider: str: Identify the provider of the request
    :param session_id: str: Identify the session id of the user
    :return: True if the product is edited successfully
    """
    logger.info(f"Reached sp_product_selection")
    product_key = updated_data_column[key_name]['acc']['value']['value']
    product = SPProductMapping.objects.get(tenant=tenant, product_key=product_key)
    SingleCIFSP.objects.filter(internal_reference=data["internal_reference"], tenant=tenant). \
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
               onboarding_channel=product.product_channel,
               product_id=product.product_key,
               product_name=product.product_name
               )
    return True


def sp_edit_upload_certificate_full(key_name: str,
                                    tenant: str,
                                    data: dict,
                                    body: dict,
                                    common_data: dict,
                                    internal_reference: str,
                                    updated_data_column: dict,
                                    request_by_uuid: str,
                                    request_by_username: str,
                                    provider: str,
                                    session_id: str):
    """
    The sp_edit_upload_certificate_full function is used to edit the uploaded certificate of a single CIF.
    It takes in the following parameters:
        key_name: The name of the key that will be used to encrypt and decrypt data.
        tenant: The tenant for which this function is being called. This parameter is not currently being utilized, but it may be useful in future implementations.
        data: A dictionary containing all relevant information about a single CIF's uploaded certificate, including its internal reference number and other metadata about it (e.g., when it was created).
        body: A dictionary containing all relevant information about a single

    :param key_name: str: Identify the type of document being uploaded
    :param tenant: str: Identify the tenant
    :param data: dict: Pass the data from the singlecifsp model
    :param body: dict: Pass the data that is to be updated
    :param common_data: dict: Store the common data of a cif
    :param internal_reference: str: Identify the document in the database
    :param updated_data_column: dict: Update the data column in the singlecifsp table
    :param request_by_uuid: str: Store the uuid of the user who is requesting for this action to be performed
    :param request_by_username: str: Capture the username of the user who is performing this action
    :param provider: str: Identify the provider that is making the request
    :param session_id: str: Identify the session of the user
    :return: True if the data is updated successfully
    """
    resp = document_inquiry_sp_wrapper_function(tenant=tenant,
                                                key_name=key_name,
                                                data=data,
                                                body=body,
                                                common_data=common_data,
                                                updated_data_column=updated_data_column,
                                                request_by_uuid=request_by_uuid,
                                                request_by_username=request_by_username,
                                                internal_reference=internal_reference,
                                                session_id=session_id,
                                                )
    SingleCIFSP.objects.filter(internal_reference=data["internal_reference"]). \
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
               last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
              )
    logger.info(f"Response from document_inquiry_sp_wrapper_function is: {resp}")

    return True


def sp_edit_upload_passport(key_name: str,
                            tenant: str,
                            data: dict,
                            body: dict,
                            common_data: dict,
                            internal_reference: str,
                            updated_data_column: dict,
                            request_by_uuid: str,
                            request_by_username: str,
                            provider: str,
                            session_id: str):
    """
    The sp_edit_upload_passport function is used to edit the passport details of a single CIF.
        It takes in the following parameters:
            key_name: The name of the key that will be used to encrypt and decrypt data.
            tenant: The tenant for which this function is being called. This parameter determines which database will be accessed by this function.
            data: A dictionary containing all information about a single CIF, including its internal reference number, customer ID, etc..
                This dictionary also contains information about any documents uploaded by users (e.g., passports).

    :param key_name: str: Identify the type of document being uploaded
    :param tenant: str: Identify the tenant that is making the request
    :param data: dict: Pass the data that is to be updated
    :param body: dict: Pass the data to be updated in the database
    :param common_data: dict: Store the common data for all the cifs
    :param internal_reference: str: Identify the record in the database
    :param updated_data_column: dict: Update the data column in singlecifsp table
    :param request_by_uuid: str: Store the uuid of the user who performed this action
    :param request_by_username: str: Store the username of the user who is performing this action
    :param provider: str: Determine which provider is performing the action
    :param session_id: str: Identify the session id of the user who is performing this action
    :return: True
    """
    resp = document_inquiry_sp_wrapper_function(tenant=tenant,
                                                key_name=key_name,
                                                data=data,
                                                body=body,
                                                common_data=common_data,
                                                updated_data_column=updated_data_column,
                                                request_by_uuid=request_by_uuid,
                                                request_by_username=request_by_username,
                                                internal_reference=internal_reference,
                                                session_id=session_id,
                                                )
    SingleCIFSP.objects.filter(internal_reference=data["internal_reference"]). \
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
               last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
               )
    logger.info(f"Response from document_inquiry_sp_wrapper_function is: {resp}")
    return True


def sp_edit_upload_rwanda_id(key_name: str,
                             tenant: str,
                             data: dict,
                             body: dict,
                             common_data: dict,
                             internal_reference: str,
                             updated_data_column: dict,
                             request_by_uuid: str,
                             request_by_username: str,
                             provider: str,
                             session_id: str):
    """
    The sp_edit_upload_rwanda_id function is used to edit the national id number of a CIF.
        It calls the sp_validate_nid_wrapper function which validates that the new national id number is not already in use.
        If it passes validation, then it updates the data and common data columns of SingleCIFSP table with new values.

    :param key_name: str: Identify the column in which the data is to be updated
    :param tenant: str: Specify the tenant that is being used
    :param data: dict: Store the data from the request body
    :param body: dict: Pass the request body to the function
    :param common_data: dict: Store the data that is common to all the documents
    :param internal_reference: str: Get the data of a specific record
    :param updated_data_column: dict: Update the data column in singlecifsp table
    :param request_by_uuid: str: Identify the user who is performing the action
    :param request_by_username: str: Store the username of the user who is making this request
    :param provider: str: Identify the provider that is making the request
    :param session_id: str: Get the session id of the user who is logged in
    :return: A boolean value
    """
    logger.debug(f"Calling sp_validate_nid_wrapper_function")
    national_id_number = updated_data_column[key_name]['national_id_number']['value']
    resp = sp_validate_nid_wrapper_function(key_name=key_name,
                                            tenant=tenant,
                                            data=data,
                                            national_id_number=national_id_number,
                                            common_data=common_data,
                                            internal_reference=internal_reference,
                                            updated_data_column=updated_data_column,
                                            request_by_uuid=request_by_uuid,
                                            request_by_username=request_by_username,
                                            session_id=session_id)
    SingleCIFSP.objects.filter(internal_reference=data["internal_reference"]). \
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
               last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
               )
    logger.info(f"Response from document_inquiry_sp_wrapper_function is: {resp}")
    return True


def sp_edit_upload_patente(key_name: str,
                           tenant: str,
                           data: dict,
                           body: dict,
                           common_data: dict,
                           internal_reference: str,
                           updated_data_column: dict,
                           request_by_uuid: str,
                           request_by_username: str,
                           provider: str,
                           session_id: str):
    """
    The sp_edit_upload_patente function is used to edit the data of a SingleCIFSP object.
        The function takes in the following parameters:
            key_name: str, tenant: str, data: dict, body: dict, common_data :dict , internal_reference :str ,
            updated_data_column :dict , request by uuid :str and request by username :str .

    :param key_name: str: Identify the document type
    :param tenant: str: Get the database name from the tenant_config table
    :param data: dict: Pass the data from the singlecifsp model
    :param body: dict: Pass the data to be updated
    :param common_data: dict: Store the common data of the document
    :param internal_reference: str: Identify the document in the database
    :param updated_data_column: dict: Update the data column in the singlecifsp table
    :param request_by_uuid: str: Store the uuid of the user who is performing this action
    :param request_by_username: str: Store the username of the user who is performing the action
    :param provider: str: Identify the provider of the data
    :param session_id: str: Identify the session id of the user who is performing this action
    :return: True or false
    """
    resp = document_inquiry_sp_wrapper_function(tenant=tenant,
                                                key_name=key_name,
                                                data=data,
                                                body=body,
                                                common_data=common_data,
                                                updated_data_column=updated_data_column,
                                                request_by_uuid=request_by_uuid,
                                                request_by_username=request_by_username,
                                                internal_reference=internal_reference,
                                                session_id=session_id,
                                                )
    SingleCIFSP.objects.filter(internal_reference=data["internal_reference"]). \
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
               last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
               )
    logger.info(f"Response from document_inquiry_sp_wrapper_function is: {resp}")
    return True


def sp_edit_upload_certificate_mini(key_name: str,
                                    tenant: str,
                                    data: dict,
                                    body: dict,
                                    common_data: dict,
                                    internal_reference: str,
                                    updated_data_column: dict,
                                    request_by_uuid: str,
                                    request_by_username: str,
                                    provider: str,
                                    session_id: str):
    """
    The sp_edit_upload_certificate_mini function is used to edit the uploaded certificate of a single CIF.
    It takes in the following parameters:
        key_name: The name of the key that will be used to encrypt and decrypt data.
        tenant: The tenant for which this function is being called. This parameter is not currently being utilized, but it
                has been included for future use cases where multiple tenants may exist on one instance of this application.
                For now, it defaults to &quot;default&quot;.

    :param key_name: str: Identify the type of document being uploaded
    :param tenant: str: Specify the tenant name
    :param data: dict: Pass the data from the singlecifsp model
    :param body: dict: Pass the data to be updated in the database
    :param common_data: dict: Store the common data of the cif
    :param internal_reference: str: Identify the record to be updated
    :param updated_data_column: dict: Update the data column in the singlecifsp table
    :param request_by_uuid: str: Store the uuid of the user who is performing this action
    :param request_by_username: str: Get the username of the user who is performing this action
    :param provider: str: Determine the provider that is making the request
    :param session_id: str: Identify the session of a user
    :return: A boolean value
    """
    resp = document_inquiry_sp_wrapper_function(tenant=tenant,
                                                key_name=key_name,
                                                data=data,
                                                body=body,
                                                common_data=common_data,
                                                updated_data_column=updated_data_column,
                                                request_by_uuid=request_by_uuid,
                                                request_by_username=request_by_username,
                                                internal_reference=internal_reference,
                                                session_id=session_id,
                                                )
    SingleCIFSP.objects.filter(internal_reference=data["internal_reference"]). \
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
               last_modified_timestamp=datetime.now(pytz.timezone(TIME_STAMP))
               )
    logger.info(f"Response from document_inquiry_sp_wrapper_function is: {resp}")
    return True


def sp_edit_contact_info(key_name: str,
                         tenant: str,
                         data: dict,
                         body: dict,
                         common_data: dict,
                         internal_reference: str,
                         updated_data_column: dict,
                         request_by_uuid: str,
                         request_by_username: str,
                         provider: str,
                         session_id: str):
    """
    The sp_edit_contact_info function is used to edit the contact information of a customer.
        It takes in the following parameters:
            key_name: The name of the key that will be used to access data from updated_data_column.
            tenant: The tenant for which this function is being called. This parameter should not be changed by users, as it
                    will cause errors in other parts of the system if it does not match what was originally passed into this
                    function when it was called by another part of SingleCIF's codebase. This parameter can only take on one
                    value, and that value

    :param key_name: str: Identify the customer
    :param tenant: str: Identify the tenant
    :param data: dict: Pass the data from the database
    :param body: dict: Pass the data from the request body
    :param common_data: dict: Store the common data of the customer
    :param internal_reference: str: Identify the customer that is being updated
    :param updated_data_column: dict: Pass the updated data to be saved in the database
    :param request_by_uuid: str: Identify the user who is performing this action
    :param request_by_username: str: Store the username of the user who is performing this action
    :param provider: str: Identify the provider of the request
    :param session_id: str: Track the request
    :return: A boolean value
    """
    logger.debug(f"Reached SP Contact Info Screen")
    try:
        # client_api_res = sp_validate_customer_by_mobile_number(key_name=key_name,
        #                                                        tenant=tenant,
        #                                                        data=data,
        #                                                        body=body,
        #                                                        common_data=common_data,
        #                                                        internal_reference=internal_reference,
        #                                                        updated_data_column=updated_data_column,
        #                                                        request_by_uuid=request_by_uuid,
        #                                                        request_by_username=request_by_username,
        #                                                        provider=provider,
        #                                                        session_id=session_id)
        SingleCIFSP.objects.filter(internal_reference=data["internal_reference"], tenant=tenant). \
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
                   primary_contact_number=updated_data_column[key_name]['primary_number']['value'],
                   primary_email_address=updated_data_column[key_name]['email_address']['value'],
                   )
        return True
    except StandardException as e:
        raise


def sp_edit_banking_preferences(key_name: str,
                                tenant: str,
                                data: dict,
                                body: dict,
                                common_data: dict,
                                internal_reference: str,
                                updated_data_column: dict,
                                request_by_uuid: str,
                                request_by_username: str,
                                provider: str,
                                session_id: str):
    """
    The sp_edit_banking_preferences function is used to edit the banking preferences of a single CIF.
        It takes in the following parameters:
            key_name: The name of the key that was edited.
            tenant: The tenant for which this function is being called.
            data: A dictionary containing all information about a single CIF, including its internal reference number and
                common data (if any). This dictionary also contains all previous values for each field in case they need to be
                restored if an error occurs during editing. This parameter will be passed into this function by default when it's
                called from within

    :param key_name: str: Identify the key name of the data column in singlecifsp table
    :param tenant: str: Identify the tenant that is making the request
    :param data: dict: Store the data from the singlecifsp table
    :param body: dict: Store the data that is passed in the body of the request
    :param common_data: dict: Store the common data of all the services
    :param internal_reference: str: Identify the record in the database
    :param updated_data_column: dict: Update the data column in the singlecifsp table
    :param request_by_uuid: str: Store the uuid of the user who is performing this action
    :param request_by_username: str: Identify the user who is performing the action
    :param provider: str: Check if the request is coming from a provider or not
    :param session_id: str: Identify the session of the user
    :return: True
    """
    logger.info(f"Reached Banking Preference")
    branch_code = updated_data_column[key_name]['primary_service_center']['value']['value']
    branch_type = BranchConfig.objects.get(branch_code=branch_code).branch_type
    SingleCIFSP.objects.filter(internal_reference=data["internal_reference"]). \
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
               created_at_branch_code=branch_code,
               created_at_branch_type=branch_type,
               application_branch_code=branch_code,
               application_branch_type=branch_type,
               present_at_branch_code=branch_code,
               present_at_branch_type=branch_type
               )
    return True


def sp_edit_business_information(key_name: str,
                                 tenant: str,
                                 data: dict,
                                 body: dict,
                                 common_data: dict,
                                 internal_reference: str,
                                 updated_data_column: dict,
                                 request_by_uuid: str,
                                 request_by_username: str,
                                 provider: str,
                                 session_id: str):
    """
    The sp_edit_business_information function is used to edit the business information of a single CIF.
        It takes in the following parameters:
            key_name: The name of the key that will be used to access data from updated_data_column.
            tenant: The tenant for which this function is being called. This parameter is not currently utilized, but may be in future versions of this codebase.
            data: A dictionary containing all relevant information about a single CIF, including its internal reference number and common data (if any).
                This parameter should contain all relevant information about a single CIF as it exists before

    :param key_name: str: Identify the key name of the data column in singlecifsp table
    :param tenant: str: Identify the tenant that is making the request
    :param data: dict: Store the data that is being passed to the function
    :param body: dict: Pass in the request body
    :param common_data: dict: Store the common data for all the business types
    :param internal_reference: str: Get the data from the database
    :param updated_data_column: dict: Store the updated data
    :param request_by_uuid: str: Get the user_uuid of the user who is making this request
    :param request_by_username: str: Store the username of the user who is performing this action
    :param provider: str: Identify the provider that is making the request
    :param session_id: str: Identify the user who is making the request
    :return: True
    """
    logger.info(f"Reached business_information")
    business_name = updated_data_column[key_name]['corporate_name']['value']
    business_representative_name = updated_data_column[key_name]['company_representative_name']['value']
    SingleCIFSP.objects.filter(internal_reference=data["internal_reference"]). \
        update(data=json.dumps(updated_data_column),
               common_data=json.dumps(common_data),
               business_name=business_name,
               business_representative_name=business_representative_name,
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


def sp_edit_dedup(key_name: str,
                  tenant: str,
                  data: dict,
                  body: dict,
                  common_data: dict,
                  internal_reference: str,
                  updated_data_column: dict,
                  request_by_uuid: str,
                  request_by_username: str,
                  provider: str,
                  session_id: str):
    """
    The sp_edit_dedup function is used to verify that the data being edited does not violate any deduplication rules.
        This function will return True if no violations are found, and raise an exception otherwise.

    :param key_name: str: Identify the table that is being updated
    :param tenant: str: Identify the tenant for which the dedup is being performed
    :param data: dict: Pass in the data that is being updated
    :param body: dict: Pass the data to be updated
    :param common_data: dict: Store the data that is common to all the records in a dedup group
    :param internal_reference: str: Identify the record in the database
    :param updated_data_column: dict: Pass in the column name and value to be updated
    :param request_by_uuid: str: Identify the user who is making the request
    :param request_by_username: str: Store the username of the user who made this request
    :param provider: str: Identify the provider that is being used to make the request
    :param session_id: str: Track the user's session
    :return: True if the deduplication check passes
    """
    try:
        resp = sp_dedup_verify(key_name=key_name,
                               tenant=tenant,
                               data=data,
                               body=body,
                               common_data=common_data,
                               internal_reference=internal_reference,
                               updated_data_column=updated_data_column,
                               request_by_uuid=request_by_uuid,
                               request_by_username=request_by_username,
                               provider=provider,
                               session_id=session_id)
        return True
    except StandardException as e:
        raise
