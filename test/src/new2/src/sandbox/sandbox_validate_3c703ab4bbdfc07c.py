def run():
    global slot_reinput
    global slot_ref_number
    global slot_reinput
    global slot_reinput
    global slot_ref_number
    global slot_ref_number
    def check_integer_in_range(input_value):
        try:
            # Attempt to convert the input to an integer
            value = int(input_value)
            # Check if the integer is between 4 and 20 (including 4 and 20)
            if 4 <= len(str(input_value)) <= 20:
                return True
            else:
                return False
        except ValueError:
            # If conversion to integer fails, return False
            return False
    
    
    slot_reinput = "yes"
    if check_integer_in_range(slot_ref_number):
        slot_reinput = "no"
        
    if "cancel" in str(slot_ref_number).lower():
        slot_reinput = "no"
        slot_ref_number = "cancel"
