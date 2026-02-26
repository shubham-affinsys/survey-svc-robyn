import json
import logging
import requests
from lib.exception_handling import StandardException
from rest_framework import status
from ...utils.onboarding.error_messages import ERROR_MESSAGES
import os
from processconfig.utils import get_process_by_filters

logger = logging.getLogger(__name__)

NTB_PROVIDER_URL = os.getenv("NTB_PROVIDER_URL")
NTB_PROVIDER_API_TIMEOUT = int(os.getenv("NTB_PROVIDER_API_TIMEOUT"))




def get_user_preferences(headers, identity, query_params):
    try:
        #  Call NTB Provider API to get User preferences
        ntb_payload = {
            "mobile_number": headers.get("Bb-Mobile-Number")
        }
        tenant = identity.get("tenant")
        headers = {'Cookie': f'tenant={tenant}'}
        logger.info(f"Calling NTB Provider API with payload: {ntb_payload} and headers: {headers}")
        provider_response = requests.post(NTB_PROVIDER_URL, data=ntb_payload, headers=headers,
                                          timeout=NTB_PROVIDER_API_TIMEOUT)
        if provider_response.status_code == 200:
            res = json.loads(provider_response.text)
            user_preferences = res.get("user_preferences")
            logger.info(f"Response from NTB Provider : {res}")
        else:
            logger.info(f"Invalid Response from NTB Provider : {provider_response.text}")
            raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['N001'],
                                    status_code=status.HTTP_400_BAD_REQUEST)
        product_key = user_preferences.get("product_key")
        mode = "add"

        if not product_key:
            raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['N001'],
                                    status_code=status.HTTP_400_BAD_REQUEST)

        selectables = {
            "process_id": "process_id",
        }

        filters = {
            "product_key": product_key,
            "mode": mode
        }

        filter_paths = {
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

        resp = {
            "application_dashboard_config": {},
            "subapplication_dashboard_config": {},
            "resume_application": False,
            "internal_reference": "",  # Applicatble only for Resume flow
            "show_resume_popup": False,
            "resume_popup_message": "Do you want to Resume ?",
            # Show buttons Discard and start new application and Resume Application
            "show_popup": False,
            "popup_message": "Shall we proceed to Create application",
            "allow_subapplications": False,  # Redirect him to application/ subapplication dashboard,
            "product_data": user_preferences,
            "new_application_process": {
                "process_list": process_list,
                "process_type": "multiple",
                "process_mode": "add",
            },
            "resume_application_process": {
                "process_list": [
                    {
                        "disable": False,
                        "screen_id": "otp_verification",
                        "screen_name": "Contact Information",
                    },
                    {
                        "disable": False,
                        "screen_id": "submit",
                        "screen_name": "Submit Application",
                    },
                ],
                "process_type": "multiple",
            },
            "create_application_url_path": "/application/v1/create-application/",
            "retrieve_application_url": "/application/v1/retrieve-application-by-condition/",
            "edit_application_url": "/application/v1/:internal_reference/edit-application/",
            "submit_application_url": "/application/v1/:actor/submit-application/",
            "route_application_url": "/application/v1/route/application/",
            "create_subapplication_url_path": "/subapplication/v1/create-subapplication/",
            "retrieve_subapplication_url": "/subapplication/v1/retrieve-subapplication-by-condition/",
            "edit_subapplication_url": "/subapplication/v1/:subapplication_reference/edit-subapplication/",
            "submit_subapplication_url": "/subapplication/v1/:actor/submit-subapplication/",
            "route_subapplication_url": "/subapplication/v1/route/subapplication/",
            "fetch_subapplication_process_url": "/misc/v1/get-sub-process-target/",
            "fetch_process_url": "/misc/v1/get-process-target/",
        }
        return resp
    except Exception as e:
        logger.exception(f"Exception Found : {e}")
        raise StandardException(code='ER-1115', detail=ERROR_MESSAGES['C011'], status_code=status.HTTP_400_BAD_REQUEST)
