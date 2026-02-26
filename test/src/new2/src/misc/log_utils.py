import logging
from dataclasses import dataclass
import uuid

from django.conf import settings

from ..utils import TENANT

logger = logging.getLogger(__name__)


@dataclass
class APILog:
    tenant: str = None
    channel_id: str = None
    channel_code: str = None
    internal_reference: str = None
    api_name: str = None
    stage: str = None
    data: str = None
    exception: str = None
    request_id: str = None
    endpoint: str = None
    data_type: str = None


class APILogger:
    @classmethod
    def pre_fill(cls, api_log: APILog, request):
        """
        Pre-fill logic for the logger object before calling the wrapped function.
        """
        # Stub implementation - customize as needed
        api_log.tenant = TENANT
        api_log.channel_code = "whatsapprcm"
        api_log.internal_reference = str(uuid.uuid4())
        api_log.stage = "Request"
        api_log.data = str(request.data)

    @classmethod
    def post_fill(cls, api_log: APILog, response):
        """
        Post-fill logic for the logger object after calling the wrapped function.
        """
        # Stub implementation - customize as needed
        api_log.stage = "Response"
        api_log.data = cls.safe_render(response)

    @classmethod
    def safe_render(cls, response):
        import json
        try:
            return json.dumps(response.data)
        except:
            return str(response.data)

    @classmethod
    def log_api(cls, api_log: APILog = None):
        """
        Log the API response.
        """
        # Stub implementation - customize as needed
        logger.debug(f"Logging API: {str(api_log)}")
        settings.ANALYTICS_LOGGER.log_apis(
            api_log.tenant,
            api_log.channel_id,
            api_log.channel_code,
            internal_reference=api_log.internal_reference,
            name=api_log.api_name,
            stage=api_log.stage,
            data=api_log.data,
            exception=api_log.exception,
            request_id=api_log.request_id,
            endpoint=api_log.endpoint,
            data_type=api_log.data_type,
        )

    @classmethod
    def api_logger(cls, api_name, url=None, data_type="json"):
        """
        Classmethod that returns a wrapper function for API logging.
        Can be called as @APILogger.api_logger or @APILogger.api_logger(api_name='name', data_type='xml')
        api_name defaults to func.__name__, data_type defaults to 'json'.
        """

        def decorator(func):
            nonlocal api_name
            nonlocal data_type
            nonlocal url
            # Called with func, return wrapped
            if url is None:
                url = f"bot/callback/{TENANT}/{api_name}/"

            def wrapped(*args, **kwargs):
                nonlocal api_name
                nonlocal data_type
                nonlocal url

                # Create a logger object (using Python's logging as an example)
                api_log = APILog()

                api_log.api_name = api_name
                api_log.data_type = data_type
                api_log.endpoint = url

                # Call pre_fill before calling the function
                cls.pre_fill(api_log, args[0])

                # Add logger to kwargs
                kwargs["api_log"] = api_log

                # Call the function
                result = func(*args, **kwargs)

                from core.utils.tracker import TrackerStore
                TrackerStore.set_slot(TENANT, api_log.channel_id, api_status_code=result.status_code)
                # Log the Request object
                cls.log_api(api_log)
                # Call post_fill after calling the function
                cls.post_fill(api_log, result)
                # Log the API
                cls.log_api(api_log)
                TrackerStore.set_slot(TENANT, api_log.channel_id, api_status_code=None)
                # Call log_api and return the response
                return result

            return wrapped

        return decorator
