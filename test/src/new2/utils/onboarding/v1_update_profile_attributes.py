from .v1_get_profile_payload import get_profile_payload
from profile_toolkit.profile_attributes.synchronous.profile_attributes import ProfileAttributes
from lib.exception_handling import StandardException
from rest_framework import status
from profile_toolkit.profile_attributes.serializers import UpdateSimpleAttributesMutator
from pydantic import TypeAdapter

import logging

logger = logging.getLogger(__name__)

def update_profile_attributes(identity: dict, internal_reference: str):
    try:
        payload = get_profile_payload(internal_reference, identity)

        profile_attribute = ProfileAttributes(identity['tenant'])
        if(payload):
            if(payload.get("Success")):
                attributes_info = payload.get("data")
                profile_id = payload.get("profile_id")
                attribute_data = {
                    'profile_id': profile_id,
                    'data': attributes_info
                }
                validated_data = TypeAdapter(UpdateSimpleAttributesMutator).validate_python(attribute_data)
                profile_attribute.update_simple_attributes(validated_data)
            else:
                logger.error(f"Failed to fetch payload data for internal_reference: {internal_reference}")
                raise StandardException(code='ER-1115', status_code=status.HTTP_400_BAD_REQUEST)
        else:
            logger.error(f"Failed to fetch payload data for internal_reference: {internal_reference}")
            raise StandardException(code='ER-1115', status_code=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        logger.exception(f"Failed to Update Profile Attributes : {e}")
        raise StandardException(code='ER-1115', status_code=status.HTTP_400_BAD_REQUEST)
