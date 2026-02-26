def run():
    global slot_abort
    global slot_msg
    global slot_dob
    global slot_name
    global slot_emirates_id
    global slot_citizenship
    global slot_passport_num
    global slot_ipo_dob
    global slot_country
    global slot_city
    global slot_poBox
    global slot_minor
    global slot_gender
    global slot_nin_query_response
    global slot_count
    global slot_txn_log_to_producer
    global slot_abort
    global slot_abort
    global slot_dob
    global slot_dob
    global slot_name
    global slot_minor
    global slot_emirates_id
    global slot_emirates_id
    global slot_citizenship
    global slot_passport_num
    global slot_ipo_dob
    global slot_country
    global slot_city
    global slot_poBox
    global slot_gender
    global slot_passport_num
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_count
    global channel_id
    global slot_minor
    global slot_minor
    global slot_citizenship
    global slot_country
    global slot_city
    global slot_poBox
    global slot_gender
    global slot_passport_num
    global slot_passport_num
    global slot_abort
    global slot_msg
    global slot_count
    global slot_abort
    global slot_msg
    global channel_id
    global slot_emirates_id
    global slot_passport_num
    global slot_passport_num
    global slot_passport_num
    global slot_msg
    global slot_count
    global slot_abort
    global slot_txn_log_to_producer
    global slot_dob
    global channel_id
    import json
    response_dict_nin_query=xml_to_dict(slot_nin_query_response)
    print("response nin query",json.dumps(response_dict_nin_query, indent=4))
    slot_abort = "no"
    slot_msg = ""
    slot_dob = ""
    slot_name = ""
    slot_emirates_id = ""
    slot_citizenship = ""
    slot_passport_num = ""
    slot_ipo_dob = ""
    slot_country = ""
    slot_city = ""
    slot_poBox = ""
    slot_minor = ""
    slot_gender = ""
    
    def mask_string(s, mask_char='X'):
        # Check if the string is too short to be masked
        if len(s) <= 4:
            return s  # Not enough characters to mask
        # Leave first character and last 3 characters unchanged
        masked_string = s[0] + mask_char * (len(s) - 4) + s[-3:]
        return masked_string
    
    
    try:
        if get_value_of(response_dict_nin_query,"status") == "0000":
            temp=get_value_of(response_dict_nin_query,"ninInfo")
            print("nininfo",temp)
            slot_abort = "no"
            slot_dob = datetime.strptime(get_value_of(response_dict_nin_query,"birthDate"), '%Y%m%d').strftime('%d-%m-%Y')
            slot_dob = str("XX"+slot_dob[2:])
    
            # These 2 tag checks are added as part of ADX integration
            slot_name = temp["englishName"]
            slot_minor = temp.get("minor")
        
    
            if not slot_minor:
                slot_minor = ""
    
            slot_emirates_id = get_value_of(response_dict_nin_query,"emiratesId")
            slot_emirates_id = "XXXX" + slot_emirates_id[-4:]
            slot_citizenship = temp.get("citizenship",slot_citizenship)
            slot_passport_num = temp.get("passportNumber")
            slot_ipo_dob = datetime.strptime(temp.get("birthDate"), '%Y%m%d').strftime('%d/%m/%Y')
            slot_country = temp.get("country",slot_country)
            slot_city = temp.get("city",slot_city)
            slot_poBox = temp.get("pobox",slot_poBox)
            slot_gender = temp.get("gender",slot_gender)
    
            if str(slot_passport_num) == "None":
                slot_passport_num = ""
            print("passport num",slot_passport_num)
            print(type(slot_passport_num))
            slot_passport_num = mask_string(str(slot_passport_num))    
    
        elif get_value_of(response_dict_nin_query,"status") == "V-001":
            slot_abort = "yes"
            slot_msg = get_value_of(response_dict_nin_query,"description")
            # slot_txn_log_to_producer = log_stage("Fetch Transaction Data","System Aborted")
            # slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Validation Failure: NIN Could not be Validate")
            slot_count+=1
    
        else:
            slot_abort = "yes"
            slot_msg = get_value_of(response_dict_nin_query,"description")
            if slot_msg=="NIN Not Found":
                slot_count+=1
            else:
                slot_abort = "empty_status"
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted","NIN Query API Failed")
    
    
    except Exception as e:
        print(e)
        slot_abort = "yes"
        slot_msg = "NIN Could not be Validated"
        slot_txn_log_to_producer = log_stage("Final Response","User Aborted",None)
        slot_count+=1
    
    if slot_count>=3:
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Validation Failure: NIN Could not be Validate")
    
    print("nin slot abort",slot_abort)
    
