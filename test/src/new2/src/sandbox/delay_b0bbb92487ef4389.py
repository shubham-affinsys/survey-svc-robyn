def run():
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_btn
    global IMAGE_TIME_DELAY
    from datetime import datetime
    import time
    time.sleep(int(IMAGE_TIME_DELAY))
    slot_btn.append({'title': 'Cancel', 'payload': 'cancel', 'description':
        '', 'type': 'payload'})
    slot_interactive_list_title = 'Select Account'
    interactive_list_subtitle = ''
