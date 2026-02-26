#wrapper_map_next_question
from core.utils import wrappers
import logging
import time
from ..utils.suvey_utils import get_hidden_question_ids,get_next_question
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    slot_survey_completed = "false"

    q_id = self.slots['q_id']
    options = self.slots['slot_options']
    rule = self.slots['slot_rule']
    valid_responses = self.slots['valid_responses']
    slot_responses = self.slots['slot_responses']
    user_response = self.slots['slot_user_response']
    not_answered = self.slots['not_answered']
    question_sequence = self.slots['question_sequence']
    question_status = "answered"

    question_text=self.slots['slot_txt']
    question_categories=["nps","ces","csat","rating"]

    matched_category = next((cat for cat in question_categories if (q_id.lower()).endswith(cat)), None)
    question_category=matched_category

    try:
        user_response = int(user_response)
    except ValueError:
        pass

    print(f"before not_answered : {not_answered}")
    # Validate user response cancel and invalid response inside validtaor
    if user_response == "cancel":
        print("Thanks for your feedback")
        
    if valid_responses:
        if len(valid_responses) > 0:
            if self.slots.get('question_type') != 'multiSelect':
                print("Multi select question")
                
            if user_response not in valid_responses:
                print("Enter a valid response")
                

    # Map user response to text option
    response_text = ""
    if options:
        for option in options:
            if user_response in (option.get("payload"), option.get("title")):
                user_response = option.get("payload")
                
    time_taken =time.time()-self.slots.get('question_time_start')
    # Store the response
    slot_responses.append({
        "question_text":question_text,
        "question_id": q_id,
        "user_response": user_response,
        "question_type":self.slots.get('question_type') ,
        "status": "answered",
        "time_to_answer": time_taken,
        "sequence": question_sequence
    })
    self.slots['question_time_start'] = 0

    self.slots['slot_total_time_taken'] = time_taken + self.slots.get('slot_total_time_taken',0)

    # Remove the current question from not_answered
    if q_id in not_answered:
        del not_answered[not_answered.index(q_id)]


    # Handle rules and determine the next question
    if rule is None:
        if len(not_answered) > 0:
            q_id = not_answered[0]
    else:
        hidden_ques = get_hidden_question_ids(rule)
        for ques in hidden_ques:
            if ques in not_answered:
                del not_answered[not_answered.index(ques)]

        next_question = get_next_question(rule, {"input": user_response})

        if len(next_question) == 0 and len(not_answered) > 0:
            q_id = not_answered[0]
        elif len(next_question) > 0:
            q_id = next_question[0]
        print(f"next question is {q_id}")

    if len(not_answered) <= 0:
        slot_survey_completed="true"
        print("Survey completed..")
    
    print(f"is survey completed : {slot_survey_completed}")
    self.slots['slot_pattern'] = None
    self.slots['slot_responses'] = slot_responses
    self.slots['q_id'] = q_id
    self.slots['slot_survey_completed'] = slot_survey_completed
    self.slots['not_answered'] = not_answered