import functools
import time
import pytz
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
from onboarding.helpers.v1.generic.find_queues import get_queues
from profile_toolkit.profile_operators.synchronous.profile import ProfileManager
from onboarding.helpers.v1.generic.profile_utils import *
from pydantic import TypeAdapter
import logging
from profile_toolkit.profile_operators.synchronous.profile import ProfileManager
from profile_toolkit.profile_attributes.serializers import DedupPayload
from profile_toolkit.profile_operators.serializers import (
    BaseProfile,
    ListProfilesFilters,
    ProfileMutator,
)
from profile_toolkit.profile_attributes.synchronous.profile_attributes import ProfileAttributes
from profile_toolkit.profile_attributes.serializers import UpdateSimpleAttributesMutator

from .sample_payload import get_sample_payload


logger = logging.getLogger(__name__)


# def timeit(func):
#     @functools.wraps(func)
#     def time_closure(*args, **kwargs):
#         start = time.perf_counter()
#         result = func(*args, **kwargs)
#         time_elapsed = "{:f}".format(time.perf_counter() - start)
#         logger.info(f"Time taken for {func.__name__} -> {time_elapsed}")
#         return result
#
#     return time_closure


# @timeit
# def get_profile_attributes(identity: dict):
#     tenant = identity['tenant']
#     profile_manager = ProfileManager(tenant)
#     logger.info(f"Identity ============================ {identity}")
#     query = {
#         "auth": {  # Optional
#             "user_id": identity['request_by_uuid'],  #To be taken from identity
#             "provider": identity['provider']  #To be taken from identity
#         },
#         "tenant": tenant
#     }
#     logger.info(f"================== Query : {query}")
#     data = TypeAdapter(ProfileMutator).validate_python(query)
#     logger.info(f"================== data : {data.model_dump()}")
#     profile_attribute_manager = ProfileAttributes(tenant)
#     new_profile = profile_manager.retrieve(data)
#     logger.info(f"Profile Details : {new_profile}")
#     profile_id = new_profile.get('profile_id', '')
#     logger.info(f"Profile Id Is : {profile_id}")
#     if profile_id:
#         res = profile_attribute_manager.retrieve_profile_attributes(profile_id)
#         logger.info(f"Profile Attributes : {res}")
#         branches = res['complex_attributes']['attr_fb0b2edca828478a8d1ac45da0469500']['branches']
#         for branch in branches:
#             if 'name' in branch:  # Check if 'name' key exists
#                 logger.info(f"BRANCH {branch['name']}")
#         return res
#     else:
#         return []


def timeit(func):
    @functools.wraps(func)
    def time_closure(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        time_elapsed = "{:f}".format(time.perf_counter() - start)
        logger.info(f"Time taken for {func.__name__} -> {time_elapsed}")
        return result

    return time_closure


@timeit
def get_profile_attributes(identity: dict):
    tenant = identity['tenant']
    profile_manager = ProfileManager(tenant)

    query = {
        "auth": {  # Optional
            "user_id": identity['request_by_uuid'],
            "provider": identity['provider']
        },
        "tenant": tenant
    }

    data = TypeAdapter(ProfileMutator).validate_python(query)

    profile_attribute_manager = ProfileAttributes(tenant)
    new_profile = profile_manager.retrieve(data)

    profile_id = new_profile.get('profile_id', '')

    if profile_id:
        res = profile_attribute_manager.retrieve_profile_attributes(profile_id)
        return res
    else:
        return []


def fetch_summary_data(path_param: str, headers: dict, identity: dict, query_params) -> dict:
    TIME_STAMP = "UTC"  # Replace with your desired timezone
    timezone = pytz.timezone(TIME_STAMP)

    # Get the current date and time in the specified timezone
    current_date = datetime.now(timezone)
    timestamp_filter = [{
        "id": "last_modified_time_filter",
        "name": "Last Modified Time",
        "field_type": "dropdown",
        "input_type": "dropdown",
        "options": [
            {
                "label": "Current Day",
                "from": current_date.replace(hour=0, minute=0, second=0, microsecond=0).isoformat(),
                "to": current_date.replace(hour=23, minute=59, second=59, microsecond=0).isoformat()
            },
            {
                "label": "Last Day",
                "from": (current_date - timedelta(days=1)).replace(hour=0, minute=0, second=0,
                                                                   microsecond=0).isoformat(),
                "to": (current_date - timedelta(days=1)).replace(hour=23, minute=59, second=59,
                                                                 microsecond=0).isoformat()
            },
            {
                "label": "Last Week",
                "from": (current_date - timedelta(days=current_date.weekday() + 7)).replace(hour=0, minute=0, second=0,
                                                                                            microsecond=0).isoformat(),
                "to": (current_date - timedelta(days=current_date.weekday() + 1)).replace(hour=23, minute=59, second=59,
                                                                                          microsecond=0).isoformat()
            },
            {
                "label": "Last Month",
                "from": (current_date - relativedelta(months=1)).replace(day=1, hour=0, minute=0, second=0,
                                                                         microsecond=0).isoformat(),
                "to": (current_date.replace(day=1, hour=0, minute=0, second=0, microsecond=0) - timedelta(
                    seconds=1)).isoformat()
            },
            {
                "label": "Last Quarter",
                "from": (current_date - relativedelta(months=((current_date.month - 1) % 3) + 3)).replace(day=1, hour=0,
                                                                                                          minute=0,
                                                                                                          second=0,
                                                                                                          microsecond=0).isoformat(),
                "to": (current_date.replace(day=1, hour=0, minute=0, second=0, microsecond=0) - timedelta(
                    seconds=1)).isoformat()
            },
            {
                "label": "Last Year",
                "from": (current_date - relativedelta(years=1)).replace(month=1, day=1, hour=0, minute=0, second=0,
                                                                        microsecond=0).isoformat(),
                "to": (current_date - relativedelta(years=1)).replace(month=12, day=31, hour=23, minute=59, second=59,
                                                                      microsecond=0).isoformat()
            }
        ]
    }]
    if '-' in path_param:
        path_param = path_param.replace('-', '_')
    return get_queues(path_param, tenant=identity['tenant'], timestamp_filter=timestamp_filter)
