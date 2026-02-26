#wrapper_fill_utter
from core.utils import wrappers
import logging
import time
from ..utils.suvey_utils import get_all_qid,create_question,get_next_question,get_hidden_question_ids
logger = logging.getLogger(__name__)
class QuestionWrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    q_id = self.slots['q_id']
    slot_abort = "no"
    slot_questions = self.slots['slot_questions']
    print(f"q_id is : {q_id}")

    question_sequence = self.slots.get('question_sequence',0)
    print(f"question_sequence: {question_sequence}")
    question_sequence+=1

    self.slots['question_sequence'] = question_sequence
    slot_txt, slot_options, slot_rule,slot_pattern,question_type = create_question(q_id, slot_questions)

    print(create_question(q_id, slot_questions))

    print(f"slot_pattern_q {slot_pattern}")
    
    # If question has options take option title and payload as a valid response
    # such that if user select or enters it should be valid

    valid_responses = []
    if slot_options:
        valid_responses = [value for op in slot_options for value in (op.get("payload"), op.get("title"))]
    
    if question_type=='rating':
        slot_options = [{
                    "type": "payload",
                    "title": "⭐",
                    "payload": i+1
                    }
                    for i in range(5)
                ]

    if slot_options is None:
        print("no options for question")
        slot_options=[]

    if slot_rule is None:
        print("no rule for question")
        slot_rule=[]
    
    self.slots['slot_txt']=slot_txt
    self.slots['slot_options']=slot_options
    self.slots['slot_rule']=slot_rule
    self.slots['valid_responses'] = valid_responses
    self.slots['slot_pattern'] = slot_pattern
    self.slots['question_type'] = question_type
    self.slots['question_time_start'] = time.time()
    print("+"*100)
    print(slot_txt)