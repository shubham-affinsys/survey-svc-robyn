def run():
    global slot_use_hardocded
    global slot_use_hardocded
    slot_use_hardocded = "no"
    
    if get_env_or_default("ATM_USE_HARDCODED", False):
       slot_use_hardocded = "yes"
