def get_all_qid(slot_questions):
    if not isinstance(slot_questions, dict):
        return []
    return [id for id in slot_questions]

def create_question(q_id,slot_questions):
    current_question = slot_questions.get(q_id)
    txt = current_question.get("question_text")
    options = current_question.get("options",None)
    rule = current_question.get("rules",None)
    pattern = current_question.get("pattern",None)
    type = current_question.get("question_type",None)
    return txt, options, rule,pattern,type


import sys
from functools import reduce

def jsonLogic(tests, data=None):
    # Base case: return primitive values as-is
    if tests is None or not isinstance(tests, dict):
        return tests

    data = data or {}

    # Extract the operation and its arguments
    op, values = next(iter(tests.items()))

    # Supported operations
    operations = {
        "==": lambda a, b: a == b,
        "===": lambda a, b: a is b,
        "!=": lambda a, b: a != b,
        "!==": lambda a, b: a is not b,
        ">": lambda a, b: a > b,
        ">=": lambda a, b: a >= b,
        "<": lambda a, b, c=None: a < b if c is None else a < b < c,
        "<=": lambda a, b, c=None: a <= b if c is None else a <= b <= c,
        "!": lambda a: not a,
        "and": lambda *args: all(args),
        "or": lambda *args: any(args),
        "?": lambda a, b, c: b if a else c,
        "var": lambda a, not_found=None: reduce(
            lambda d, k: d.get(k, not_found) if isinstance(d, dict) else not_found,
            str(a).split("."),
            data,
        ),
    }

    if op not in operations:
        raise RuntimeError(f"Unrecognized operation '{op}'")

    # Ensure values are a list for unary operators or single arguments
    if not isinstance(values, (list, tuple)):
        values = [values]

    # Recursively evaluate arguments
    evaluated_values = [jsonLogic(val, data) for val in values]

    # Apply the operation with evaluated arguments
    return operations[op](*evaluated_values)



def get_next_question(operation, data):
    next_question = []
    for op in operation:
        if "if" in op:
            condition, actions = op["if"]
            if jsonLogic(condition, data):
                for action in actions:
                    if "update" in action and not action["update"]["body"]["hide"]:
                        entity = action["update"]["entity"][0]
                        next_question.append(entity.split(".")[-1])  
                break
    return next_question

def get_hidden_question_ids(rules):
    hidden_ids = []
    for rule in rules:
        if "if" in rule:
            _, actions = rule["if"] 
            for action in actions:
                if "update" in action:
                    update = action["update"]
                    body = update.get("body", {})
                    
                    # Check if hide is true
                    if body.get("hide") == True:
                        # Extract question id
                        for entity in update.get("entity", []):
                            # Remove "formsReducer prefix"
                            hidden_ids.append(entity.replace("formsReducer.", ""))
    
    return hidden_ids