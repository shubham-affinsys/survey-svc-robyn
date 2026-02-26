#wrapper_format_questions
from core.utils import wrappers
import time
import logging
logger = logging.getLogger(__name__)
from ..utils.suvey_utils import get_all_qid
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    slot_questions = self.slots['slot_questions']
    self.slots['slot_survey_data'] = self.slots['slot_questions']
    error = slot_questions.get("error",None)
    slot_questions=slot_questions.get('questions')
    self.slots['slot_questions'] = slot_questions

    self.slots['question_sequence'] = 0
    question_sequence=0

    if error:
        logger.error(f"error while fetching questions for survey {error}")
        self.slots['error']="could not fetch survey"
        self.log_stage("Final Response", "System Aborted", "Error while fetching survey data")
    
    else:
        print(f"slot_questions: {slot_questions}")
        if slot_questions == "null" or slot_questions == {}:
            logger.debug("Questions not found")
            slot_abort = "yes"
            logger.warning("No question found in survey")
            self.log_stage("Final Response", "System Aborted", "No questions found in survey data")
        
        not_answered = get_all_qid(slot_questions)
        self.slots['q_id']= not_answered[0]
        logger.debug(f"not answered questions {not_answered}")
        self.slots['not_answered'] = not_answered
        self.slots['slot_responses'] = []
        self.slots["slot_start_time"] = time.time()