def run():
    global slot_current_flow
    global intent
    import re
    slot_current_flow = re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', intent[0]).title()
