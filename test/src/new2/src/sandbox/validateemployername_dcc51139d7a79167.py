def run():
    global slot_employer_name
    global slot_abort
    global slot_employer_name
    global slot_employer_name
    global slot_abort
    global channel_id
    global slot_employer_name
    global original_message
    import re
    from cache import cache
    
    slot_employer_name = original_message
    
    slot_abort = "no"
    def validate_employer_name(name):
        pattern = r'^(?!^\d+$)[a-zA-Z0-9 ]{3,50}$'
        return bool(re.match(pattern, name.strip()))
    
    if validate_employer_name(slot_employer_name):
        slot_employer_name = slot_employer_name.lower()
    else:
        slot_abort = "yes"
