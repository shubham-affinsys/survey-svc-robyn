def user_input_state():
    should_ask_user_input = None
    
    def setter(ask_input = True):
        nonlocal should_ask_user_input
        should_ask_user_input = ask_input
    
    def getter():
        nonlocal should_ask_user_input
        return should_ask_user_input
    
    return getter, setter

get_user_input_state,ask_user_input = user_input_state()