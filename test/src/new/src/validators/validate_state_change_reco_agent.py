# validator
import json
import time
from django.conf import settings
from core.utils import validators
from collections import defaultdict
from core.utils.llm import get_conversation_history
from core.utils.nlu import NLUWrapper
from django.core.exceptions import ValidationError
import logging

logger = logging.getLogger(__name__)


class Validator(validators.BaseValidator):
    ##########################################################################################
    State_Intent_to_Action_Mappings = {
        "recompute": "recompute",
        "cancel": "cancel",
        "explain": "explain",
        ("accept_1", "accept"): "accept_2",
        "accept": "accept_1",
    }
    Descriptions = {
        "accept": "The user intends to accept the offered loan",
        "explain": "The user requests an explanation of the offered loan",
        "recompute": "The user requests a recomputation of the offered loan",
        "cancel": "The user intends to cancel the offered loan",
    }
    State_to_Intent_Mappings = {
        "accept_2": [],
        "accept_1": ["recompute", "explain", "accept", "cancel"],
        "initial_compute": ["recompute", "explain", "accept", "cancel"],
        "explain": ["recompute", "accept", "cancel"],
        "recompute": ["recompute", "accept", "explain", "cancel"],
        "cancel": [],
    }

    Action_to_Agent_Mappings = {
        
    }
    
    
    #############################################################################################

    def get_intent_description(self, intent):
        return self.Descriptions[intent]

    def get_possible_intents(self, state):
        return self.State_to_Intent_Mappings[state]

    def get_intent(self, state):
        intents = {}
        next_possible_intents = self.get_possible_intents(state)
        for intent in next_possible_intents:
            intents[intent] = {
                "name": intent,
                "description": self.get_intent_description(intent),
            }

        message = self.value
        channel_id = self.slots["channel_id"]
        channel_code = self.slots["channel_code"]
        tenant = self.slots["tenant"]
        conversation_history = get_conversation_history(
            tenant, channel_code, channel_id
        )
        entities = NLUWrapper._get_ner_slots(message, tenant, channel_id, channel_code)

        url = settings.INTENT_SERVICE_CONFIG["llm"]
        # a = time.time()
        payload = {
            "tenant": tenant,
            "query": message,
            "entity": entities,
            "conversation_history": conversation_history,
            "intents": intents,
        }
        response = NLUWrapper.call_entities_api(message, url, payload)
        result = json.loads(response.text)
        result["conversation_history"] = conversation_history
        self.slots["slot_llm_conversation_summary"] = result
        intent = list(result["intent"].keys())[0]
        return intent

    async def get_action(
        self,
    ):
        state = self.slots.get("slot_state", "init")

        intent = self.get_intent(state)

        if (state, intent) in self.State_Intent_to_Action_Mappings:
            action = self.State_Intent_to_Action_Mappings[(state, intent)]

        else:
            action = self.State_Intent_to_Action_Mappings[intent]

        self.slots["slot_action"] = action

    async def __call__(self, *args, **kwargs):
        action = await self.get_action()
        if action and action != "cancel":
            agent = self.Action_to_Agent_Mappings[action](self.channel, **{})
            await agent()