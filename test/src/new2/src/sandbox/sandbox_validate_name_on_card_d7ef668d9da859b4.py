def run():
    global slot_re_input
    global user_input
    global slot_FirstName
    global slot_MiddleName
    global slot_LastName
    global slot_name_on_card
    global slot_name_on_card
    global slot_re_input
    global slot_msg
    global slot_LastName
    global user_input
    global user_input
    global slot_MiddleName
    global user_input
    global slot_FirstName
    global user_input
    global user_input
    global ENV_EMBOSSED_NAME_MAX_LENGTH

    # ENV_EMBOSSED_NAME_MAX_LENGTH = 26
    def validate_embossed_name(fullname, user_input):
        _ENV_EMBOSSED_NAME_MAX_LENGTH = int(
            get_env_or_default("ENV_EMBOSSED_NAME_MAX_LENGTH", 26)
        )
        fullname = fullname.strip()
        user_input = user_input.strip()
        if bool(re.match("[a-zA-Z\s]+$", user_input)):
            fset = {x.upper() for x in fullname.split(" ")}
            uset = {x.upper() for x in user_input.split(" ")}
            found_match = fset.intersection(uset)
            if found_match:
                if len(user_input) > _ENV_EMBOSSED_NAME_MAX_LENGTH:
                    return {"status": "failed", "msg": "chars_exceeded"}
                else:
                    return {"status": "success", "user_name": user_input.upper()}
            else:
                return {"status": "failed", "msg": "user_name_not_matched"}
        else:
            return {"status": "failed", "msg": "regex_failed"}

    print("slot_FirstName ===> ", slot_FirstName)
    print("slot_MiddleName ===> ", slot_MiddleName)
    print("slot_LastName ===> ", slot_LastName)
    embossed_name_validation_result = validate_embossed_name(
        slot_FirstName + " " + slot_MiddleName + " " + slot_LastName, slot_name_on_card
    )

    slot_re_input = "no"

    if embossed_name_validation_result.get("status") == "success":
        slot_name_on_card = embossed_name_validation_result.get("user_name")
    else:
        msg_fail_mapping = {
            "chars_exceeded": "Maximum length allowed is 26 characters. Please enter a valid name",
            "user_name_not_matched": "Atleast one name must match with your registered name. Please input a valid name",
            "regex_failed": "No specical characaters and numbers allowed. Please enter a vaild name",
        }
        slot_re_input = "yes"
        slot_msg = msg_fail_mapping.get(embossed_name_validation_result.get("msg"))
