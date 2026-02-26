import json
import logging
import requests
import re
import ast
from json import JSONDecodeError
from core.utils import wrappers

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

BYPASS_EVENT_HISTORY = False


class InitiateHandoff(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):
        self.slots["slot_agent_initiate_handoff_code"] = "no error"
        slot_rmn = self.slots.get("slot_agent_guest_rmn")
        slot_email = self.slots.get("slot_agent_guest_email")
        slot_agent_utter_handoff_content = ""

        event_history, event_history_len = self._fetch_event_history()
        prev_messages = self._parse_event_history(event_history, event_history_len)

        slot_agent_handoff_connection_request = self._build_handoff_request(
            prev_messages, slot_rmn, slot_email
        )
        self.slots["slot_agent_handoff_connection_request"] = slot_agent_handoff_connection_request

        logger.debug(f"Prev messages --> {prev_messages}")
        logger.debug(f"Event history --> {event_history}")

        if not event_history:
            logger.info("Event history is empty")

        res_status, slot_agent_utter_handoff_content = self._initiate_handoff_api()
        logger.debug(f"API status ---> {res_status}")

        self.slots["slot_agent_utter_handoff_content"] = slot_agent_utter_handoff_content

    def _fetch_event_history(self):
        if BYPASS_EVENT_HISTORY:
            return [], 0

        try:
            response = self.call_api(api_name="API_INT_CUSTOMER_SUPPORT_EVEN_HISTORY")
            api_status_code = response.status_code

            if api_status_code == 200:
                event_history = json.loads(response.text)
                event_history.sort(key=lambda x: x["id"])
                logger.debug("Fetched and sorted event history successfully")
                return event_history, len(event_history)

            logger.info(f"Event history API failed with status code {api_status_code}")
            self.slots["slot_agent_utter_handoff_content"] = "Event logger API is failing"
            return [], 0

        except requests.exceptions.ConnectionError:
            logger.exception("VPN Connectivity Lost")
        except requests.exceptions.Timeout:
            logger.exception("Request timed out")
        except JSONDecodeError:
            logger.exception("Event history JSON decode error")
        except Exception as e:
            logger.exception(f"Unexpected error while fetching event history: {e}")

        return [], 0

    def _parse_event_history(self, event_history, event_history_len):
        prev_messages = []
        event = 0

        load_message = lambda ev: ev.replace("'", '"') \
            .replace("None", "null") \
            .replace("True", "true") \
            .replace("False", "false")

        update_quick_replies = lambda replies: [
            {"title": r.get("title", ""), "payload": r.get("payload", "")}
            for r in replies
        ]

        while event < event_history_len:
            flag_set = False

            # User -> Bot flow
            if event + 1 <= event_history_len - 1:
                if event_history[event]["source"] == "user" and event_history[event + 1]["source"] == "bot":
                    user_event, bot_event = event_history[event], event_history[event + 1]
                    event += 2

                    try:
                        if event_history[event - 1]["intent"] == "genai":
                            bot_msg = json.loads(json.dumps(ast.literal_eval(bot_event.get("message"))))
                        else:
                            bot_msg = json.loads(load_message(bot_event.get("message")), strict=False)

                        user_msg = load_message(user_event.get("message"))
                        flag_set = True
                    except Exception as e:
                        logger.warning(f"Could not parse message JSON: {e}")

            # Handle Bot-only or LLM-only events
            if not flag_set:
                if event_history[event]["source"] == "bot":
                    bot_event = event_history[event]
                    event += 1
                    try:
                        bot_msg = json.loads(load_message(bot_event.get("message")), strict=False)
                        user_msg = ""
                    except JSONDecodeError:
                        logger.debug(f"Non-JSON bot message ignored: {bot_event.get('message')}")
                        continue

                elif event_history[event]["source"] == "llm":
                    self._parse_llm_event(event_history[event], prev_messages)
                    event += 1
                    continue

                else:
                    user_event = event_history[event]
                    prev_messages.append({
                        "text": load_message(user_event.get("message")),
                        "bot_response": self._empty_bot_response(),
                        "timestamp": user_event.get("timestamp"),
                    })
                    event += 1
                    continue

            # Append final parsed message
            bot_response = {
                "title": bot_msg["data"][0].get("title", ""),
                "subtitle": bot_msg["data"][0].get("subtitle", ""),
                "image_url": bot_msg["data"][0].get("image_url", ""),
                "quick_replies": update_quick_replies(bot_msg.get("quick_replies", [])),
                "data": bot_msg.get("data", []),
            }
            prev_messages.append({
                "text": user_msg,
                "bot_response": bot_response,
                "timestamp": bot_event.get("timestamp"),
            })

        return prev_messages

    def _parse_llm_event(self, llm_event, prev_messages):
        load_message = lambda ev: ev.replace("'", '"') \
            .replace("None", "null") \
            .replace("True", "true") \
            .replace("False", "false")

        try:
            data = load_message(llm_event.get("message"))
            match = re.search(r'"subtitle": "(.*?)",', data)
            subtitle = match.group(1) if match else ""
            bot_response = self._empty_bot_response(subtitle)
            prev_messages.append({
                "text": "",
                "bot_response": bot_response,
                "timestamp": llm_event.get("timestamp"),
            })
        except Exception as e:
            logger.debug(f"Error parsing LLM event: {e}")

    def _empty_bot_response(self, subtitle=""):
        return {
            "title": "",
            "subtitle": subtitle,
            "image_url": "",
            "quick_replies": [{"title": "", "payload": ""}],
            "data": [{
                "id": "card-0",
                "list": [],
                "title": "",
                "buttons": [],
                "flow_id": "",
                "file_url": "",
                "subtitle": subtitle,
                "frame_url": "",
                "image_url": "",
                "list_slot": "",
                "list_type": "unordered_disc",
                "video_url": None,
                "button_slot": None,
                "post_list_text": None,
                "digitalAssistantUrl": None,
                "postlisttext": "",
            }],
        }

    def _build_handoff_request(self, prev_messages, slot_rmn, slot_email):
        request_data = {
            "type": "handoff",
            "username": self.slots.get("slot_agent_guest_name"),
            "channel_id": self.slots.get("channel_id"),
            "bot_session_id": self.slots.get("slot_session_id"),
            "channel": self.slots.get("channel_code"),
            "skill": self.slots.get("skill") or "en",
            "message": "handoff",
            "tenant": self.slots.get("tenant"),
            "prev_messages": prev_messages,
        }
        if slot_rmn:
            request_data["phone_number"] = slot_rmn
        if slot_email:
            request_data["email"] = slot_email
        return request_data

    def _initiate_handoff_api(self):
        slot_agent_utter_handoff_content = ""
        try:
            response = self.call_api(api_name="API_INT_CUSTOMER_SUPPORT_INITIATE_AGENT_HANDOFF")
            api_status_code = response.status_code
            response_data = json.loads(response.text)

            if api_status_code == 201:
                return {"status": "success", "response_text": response_data}, slot_agent_utter_handoff_content

            elif api_status_code in (400, 202):
                error_code = response_data["errors"][0]["code"]
                error_detail = response_data["errors"][0]["detail"]
                self.slots["slot_agent_initiate_handoff_code"] = error_code
                return {"status": str(api_status_code), "error_code": error_code, "response_text": error_detail}, slot_agent_utter_handoff_content

            logger.info(f"Unexpected status code: {api_status_code}")
            slot_agent_utter_handoff_content = "Agent handoff has failed"
            return {"status": "error", "utter": "utter_handoff_debug"}, slot_agent_utter_handoff_content

        except requests.exceptions.ConnectionError:
            logger.exception("VPN Connectivity Lost")
        except requests.exceptions.Timeout:
            logger.exception("Request timed out")
        except Exception as e:
            logger.exception(f"Unhandled exception during handoff initiation: {e}")

        return {"status": "error", "utter": "utter_uncaught_exception"}, slot_agent_utter_handoff_content