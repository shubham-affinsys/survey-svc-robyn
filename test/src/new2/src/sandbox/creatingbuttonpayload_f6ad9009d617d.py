def run():
    global slot_eligibility_buttons
    global slot_max_advance
    global slot_max_advance
    slot_eligibility_buttons = [
    	{
    		"title": "Cancel",
    		"payload": "cancel",
    		"type": "payload",
    	},
    	{
    		"title": "AED "+ customize_amount(slot_max_advance),
    		"payload": slot_max_advance,
    		"type": "payload",
    	}
    ]
    
    #print(f"Value of slot_max_advance ====> {slot_max_advance}, type ====> {type({slot_max_advance})}")
