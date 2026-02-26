def run():
    global slot_abort
    global slot_msg
    global slot_cr_date
    global slot_cr_amount
    global slot_logo
    global slot_cr_date_picsum
    global slot_acc_summary_response
    global slot_abort
    global slot_msg
    global slot_abort
    global slot_msg
    global slot_abort
    global slot_cr_date
    global slot_abort
    global slot_cr_amount
    global slot_cr_date
    global slot_ccy
    global slot_abort
    global slot_msg
    global slot_abort
    global slot_msg
    import json
    from datetime import datetime
    response_dict_stmt=xml_to_dict(slot_acc_summary_response)
    # print(json.dumps(response_dict_stmt, indent=4))
    slot_abort = "yes"
    slot_msg = ""
    slot_cr_date = ""
    slot_cr_amount = ""
    # slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/salary.png"
    slot_logo = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADAAAAAwCAYAAABXAvmHAAAACXBIWXMAABYlAAAWJQFJUiTwAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAHDSURBVHgB7ZjdTcMwEMcvUdSnqirv/TAbhA3CBLBBYYKWCSgTUDYok9AN6AZcqz70Mepz1fC3GomQOFF4OlfcT7Ls+CO6y50vPhMpiqIoiiJH4Orsg16vN82yLAmCILZdJMcaZbHdbt9dg04FRqPRJ6qY/GJ9OBxuU1DsjMqzIPyMfgvPsASTALC+QWXyxxheMYP88+KcyLFuUmg/wXQLEiT/oK/54x3KvDgeOBZkeZMh/DV5AGT6orMlUsh0VRwL6xbBfEyeUHDhSjCJGhb1B4NBQh6Aj1kbBaOGdXEYhh/kOSFdOBevQJMLMcqK/OCeak4DtQrYKLTZbB7JA4bDoYE8iWtM94A0qoA0UduJNkfodruVI/bxeOT9fs8kRGsFcJS1OYIp93c6HcKR43a3261IgL+4kKl9SRgmJIRuYmn+lQJvNf0p9sCShGgdhZDKzYwxrvw4ZeaUhGjMyMp9EJRJgKaMzOVCnNcxkukJCQMZpvRzzbMuj7ssYG/AnvP2cjweP0jdC9FZ8OLfv3I7V7lWgZ/3T6eT868rDCNY3JT3W8WF7AQ7kc7aMsnDKC8u4S1BmzfAKoYEkAoaiqIoyuXwDbsQfeZiFOgNAAAAAElFTkSuQmCC"
    
    if get_value_of(response_dict_stmt,"SalaryDetails"):
        slot_abort = "no"
        if get_value_of(response_dict_stmt,"SalaryDetail").get("TransactionCode") == "SLY":
            slot_abort = "no"
            # print("salary acc")
            temp = get_value_of(response_dict_stmt,"SalaryDetail")
            slot_cr_amount = customize_amount(temp["TransactionAmount"])
            slot_cr_date = str(datetime.strptime(str(temp["TransactionDate"]), "%Y%m%d").strftime("%d/%m/%Y"))
            slot_ccy = temp["Currency"]
        
        else:
            slot_abort: "no_sly"
        #slot_cr_amount = get_value_of(response_dict_stmt,"TransactionAmount")
        #slot_cr_date = get_value_of(response_dict_stmt,"TransactionDate") 
    
    elif get_value_of(response_dict_stmt,"FaultDetails").get("ErrorCode"):
        slot_msg = get_value_of(response_dict_stmt,"ErrorDescription")
        if slot_msg.lower() == "no record found":
            slot_abort = "no_sly"
    
    if slot_msg == "No record found":
        slot_abort = "no_sly"
    
    print(slot_msg)
    print(slot_abort)
    slot_cr_date_picsum = "Credit date: " + slot_cr_date
