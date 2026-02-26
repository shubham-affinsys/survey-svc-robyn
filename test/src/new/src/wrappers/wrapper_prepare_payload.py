#wrapper_prepare_payload
from core.utils import wrappers
import logging
import time
logger = logging.getLogger(__name__)
from datetime import datetime, timezone
 

def fetch_handoff_agent(wrapper):
    response = wrapper.call_api(api_name="API_INT_session_agent_deatils")
    if response.status_code is not 200:
        return {}
    data = response.json().get("results")
    agent_id = data[0].get("agent_id")
    agent_name = data[0].get("agent")

    return {
        "entity_name":agent_name,
        "external_id":agent_id,
        "entity_type":"agent"
    }

def fetch_complaint(wrapper):
    pass
ENTITY_FETCHER_REGISTRY = {
    "handoff": fetch_handoff_agent,
    "complaint": fetch_complaint
}

def get_entity_data(wrapper,source):
    if source not in ENTITY_FETCHER_REGISTRY:
        logger.debug(f"Entity source not registered in ENTITY_FETCHER_REGISTRY: {source}")
        return {}
    entity_data = ENTITY_FETCHER_REGISTRY[source](wrapper)
    logger.debug(f"ENTITY DATA fetched: {entity_data}")
    return entity_data

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.debug("survey completed ------------->")
    slot_payload = self.slots['slot_payload']
    slot_responses = self.slots['slot_responses']

    slot_start_time = self.slots.get("slot_start_time")

    current_time = datetime.now(timezone.utc).isoformat()
    started_at = datetime.fromtimestamp(slot_start_time, tz=timezone.utc).isoformat()

    #set source
    if not self.slots.get("slot_survey_source"):
        self.slots["slot_survey_source"]="handoff"
    
    slot_payload_survey = {
        "user_name": self.slots.get('slot_agent_guest_name'),
        "survey_id": self.slots.get('slot_survey_data').get('id'),
        "response": slot_responses,
        "total_time_taken": time.time()-slot_start_time,
        "channel_name": self.slots['channel_code'],
        "channel_id": self.slots['channel_id'],
        "status": "completed",
        "started_at":started_at,
        "completed_at": datetime.now(timezone.utc).isoformat(),
        "questions_displayed": self.slots['question_sequence'],
        "questions_answered": self.slots['question_sequence'],
        "questions_skipped": self.slots['question_sequence']-self.slots['question_sequence'],
        "source": self.slots.get("slot_survey_source"),
        "session_id":self.slots.get("slot_session_id")
    }
    slot_payload_survey.update(get_entity_data(self,slot_payload_survey.get("source")))

    self.slots['slot_payload_survey'] = slot_payload_survey
    print(f"API save payload is {slot_payload_survey}")