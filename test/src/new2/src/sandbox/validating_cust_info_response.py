def run():
    global slot_email_found
    global slot_email
    global slot_CustomerType
    global slot_CustomerSegment
    global slot_FullName
    global slot_address
    global slot_temp_address_0300
    global slot_MobileNumber
    global slot_abort
    global slot_user_first_name
    global slot_user_last_name
    global slot_user_primary_lang
    global slot_country
    global slot_PassportNumber
    global slot_NationIdExpiryDate
    global slot_Passport_ExpireDate
    global slot_abort
    global slot_FullName
    global slot_user_first_name
    global slot_user_last_name
    global slot_CustomerType
    global slot_CustomerSegment
    global slot_DateOfBirth
    global slot_DateOfBirth
    global slot_email
    global slot_user_primary_lang
    global slot_country
    global slot_PassportNumber
    global slot_address
    global slot_PersonInformation
    global slot_NationIdExpiryDate
    global slot_Passport_ExpireDate
    global slot_abort
    global slot_get_customer_info_response_0300
    global slot_DateOfBirth
    global slot_DateOfBirth
    global slot_email
    global slot_email
    global slot_Passport_ExpireDatef
    global slot_NationIdExpiryDatef
    global slot_email
    global slot_get_customer_info_response_0300
    global slot_address
    global slot_PersonInformation
    global slot_Passport_ExpireDate
    global slot_NationIdExpiryDate
    global slot_txn_log_to_producer
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_email
    global slot_address
    global slot_Passport_ExpireDatef
    global slot_NationIdExpiryDatef
    global slot_PersonInformation
    response_dict = replace_nulls(xml_to_dict(slot_get_customer_info_response_0300))
    slot_email_found = "no"
    slot_email = ""
    slot_CustomerType =""
    slot_CustomerSegment = ""
    slot_FullName = ""
    slot_address = ""
    slot_temp_address_0300 = ""
    slot_MobileNumber = ""
    slot_abort = "yes"
    slot_user_first_name = ""
    slot_user_last_name = ""
    slot_user_primary_lang = ""
    slot_country = ""
    slot_PassportNumber =""
    slot_NationIdExpiryDate=""
    slot_Passport_ExpireDate=""
    if get_value_of(response_dict,"MessageResponseBody").get("CustomersDetails").get("CustomerInformation").get("PersonInformation"):
        slot_abort = "no"
        temp = get_value_of(response_dict, "PersonName") if type(get_value_of(response_dict, "PersonName")) == list else [get_value_of(response_dict, "PersonName")]
        slot_FullName = temp[0].get("FullName","")
        temp_fname = get_value_of(response_dict, "PersonName") if type(get_value_of(response_dict, "PersonName")) == list else [get_value_of(response_dict, "PersonName")]
        slot_user_first_name = temp_fname[0].get("FirstName","")
        temp_lname = get_value_of(response_dict, "PersonName") if type(get_value_of(response_dict, "PersonName")) == list else [get_value_of(response_dict, "PersonName")]
        slot_user_last_name = temp_lname[0].get("LastName","")
        temp2= get_value_of(response_dict, "PersonName") if type(get_value_of(response_dict, "PersonName")) == list else [get_value_of(response_dict, "PersonName")]
        slot_CustomerType = get_value_of(response_dict, "CustomerType")
        slot_CustomerSegment = get_value_of(response_dict, "CustomerSegment")
        slot_DateOfBirth = get_value_of(response_dict,"DateOfBirth")
        slot_DateOfBirth = slot_DateOfBirth if slot_DateOfBirth else ""
        slot_email = get_element_from_dict(response_dict, "ContactInformation").get("EMailIAddresses").get("EMailAddress")
        if type(slot_email) == str:
            slot_email = ""
        else:
            slot_email = slot_email.get("Address","")
            
        temp3= get_value_of(response_dict, "CustomerInformation") if type(get_value_of(response_dict, "CustomerInformation")) == list else [get_value_of(response_dict, "CustomerInformation")]
        slot_user_primary_lang = get_element_from_dict(remove_namespace(slot_get_customer_info_response_0300), "PrimaryLanguage")
        slot_country = get_value_of(response_dict, "Nationality")
        slot_PassportNumber = get_value_of(response_dict, "Passport").get("PassportNumber","")
        temp_addresses = temp3[0]["PostalAddress"]["AddressLine"]
        if temp_addresses:
            for k,v in temp_addresses.items():
                if v:
                    slot_address += " " + v
    
        slot_address = slot_address.strip()
        
        ## Fetching document datails
        slot_PersonInformation = get_value_of(response_dict,"PersonInformation")
        slot_NationIdExpiryDate = slot_PersonInformation.get("NationIdExpiryDate","")
        slot_Passport_ExpireDate = slot_PersonInformation.get("Passport",{}).get("ExpireDate","")
    
        from datetime import datetime
        slot_abort = "yes"
        # Try parsing Date Time
        try:
            slot_Passport_ExpireDatef = datetime.strptime(slot_Passport_ExpireDate,"%Y%m%d")
            slot_NationIdExpiryDatef = datetime.strptime(slot_NationIdExpiryDate,"%d-%b-%Y")
            
            # Documents Expired
            if slot_Passport_ExpireDatef< datetime.today() or slot_NationIdExpiryDatef< datetime.today():
                slot_txn_log_to_producer = log_stage("Final Response","System Aborted","KYC Expired")
            
            # Documents ARE VALID
            else:
                slot_abort = "no"
                    
        # Datetime in wrong format
        except Exception as e:
            slot_abort = "error"
            slot_msg = "Oops! cannot fetch details now. Please try after sometime."
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Customer Information API Invalid Response")
