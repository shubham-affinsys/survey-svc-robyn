import asyncio
import threading
from concurrent.futures import ThreadPoolExecutor
from typing import Any
from cache import cache
from functools import lru_cache
import os
import logging

from core.api.message.handler import handle_message_standalone
from ...utils.forms import create_or_extend_session, log_form_interaction
from ...utils.bb_utility_methods import extract_flow_token,TENANT,get_env_or_default

logger = logging.getLogger(__name__)
logger.setLevel(os.environ.get("LOGLEVEL", "DEBUG"))


EXECTUOR = ThreadPoolExecutor(max_workers=1)


class TrackerStore:

    def __init__(self, channel_id: str) -> None:
        self.channel_id = channel_id

    def get(self, key, default=None):
        return cache.get(f"slot_{TENANT}_{self.channel_id}_{key}", default)

    def __getitem__(self, key):
        if key in self:
            return self.get(key)
        raise KeyError

    def __setitem__(self, key, value):
        cache.set(f"slot_{TENANT}_{self.channel_id}_{key}", value,timeout=None)

    def __delitem__(self, key):
        cache.delete(f"slot_{TENANT}_{self.channel_id}_{key}")

    def __contains__(self, key):
        return cache.has_key(f"slot_{TENANT}_{self.channel_id}_{key}")


class BaseScreenRouter:

    def __init__(self, channel_id: str) -> None:
        self.channel_id = channel_id
        self.slots = TrackerStore(self.channel_id)

    def __call__(self, request, *args: Any, **kwds: Any) -> Any:

        flow_token = extract_flow_token(request.decrypted_body.get("flow_token"))
        if self.slots.get("slot_active_form") != flow_token:
            logger.debug("inactive flow was accessed")
            return self.end_form_response(self.block_form_response(request), request)

        screen_handler = self.get_screen_handler(request)
        logger.debug(f"screen handler {screen_handler}")
        response = screen_handler(request, *args, **kwds)
        response.setdefault("version", request.decrypted_body.get("version"))
        return response

    def get_screen_handler(self, request):
        action = request.decrypted_body.get("action")
        screen = request.decrypted_body.get("screen")

        if action == "data_exchange":
            return getattr(self, f"{screen.lower()}_handler")

        if screen:
            return getattr(self, f"{screen.lower()}_{action.lower()}_handler")

        return getattr(self, f"{action.lower()}_handler")

    def perform_action(self, action):
        logger.debug(f"performing action for tenant{TENANT}")
        self.slots["slot_forms_action"] = action
        asyncio.run(
            handle_message_standalone(
                TENANT,
                self.channel_id,
                "whatsapprcm",
                text="query_timeout",
            )
        )

    def perform_action_async(self, action):
        logger.debug(f"performing action for tenant{TENANT}")
        self.slots["slot_forms_action"] = action
        EXECTUOR.submit(
            asyncio.run,
            handle_message_standalone(
                TENANT,
                self.channel_id,
                "whatsapprcm",
                text="query_timeout",
            ),
        )

    def block_form_response(self, request):
        return {}

    def end_form_response(self, data, request):
        return {
            "screen": "SUCCESS",
            "data": {
                "extension_message_response": {
                    "params": {
                        "flow_token": request.decrypted_body.get("flow_token"),
                        **data,
                    },
                }
            },
        }


class Router:

    _routes = {}
    _form_env_handler_mapping = {}

    @classmethod
    def add_route(cls, route):

        def _add_route(callable):
            cls._form_env_handler_mapping[route] = callable
            cls._routes[cls.get_flow_id_from_env(route)] = callable
            return callable

        return _add_route

    @classmethod
    def get_flow_id_from_env(cls, route):
        return get_env_or_default(route.upper()).split("||")[0]

    @classmethod
    def handler(cls, request, *args, **kwargs):

        if request.decrypted_body.get("action") == "ping":
            logger.debug("Handled ping request")
            return {"data": {"status": "active"}}

        logger.debug(f"Request Heders {request.headers}")

        flow_token = extract_flow_token(request.decrypted_body.get("flow_token"))
        channel_id, flow_id = flow_token.split("_")
        logger.debug(f"Handling route for {channel_id} --- {flow_id}")
        try:
            _handler = cls._routes[flow_id]
        except KeyError:
            for form_env,handler in cls._form_env_handler_mapping.items():
                cls._routes[cls.get_flow_id_from_env(form_env)] = handler
            
            _handler = cls._routes[flow_id]
        
        logger.debug(f"using form handler {_handler}")

        create_or_extend_session(request)
        if issubclass(_handler, BaseScreenRouter):
            _handler = _handler(channel_id)

        response = _handler(request, *args, **kwargs)
        log_form_interaction(channel_id, flow_id, request.decrypted_body, response)
        return response
