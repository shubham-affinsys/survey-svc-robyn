
LOAN_ROUTING = [
    {
        "current_queue": "LCDRAFTED",
        "action_code": "SUBMIT",
        "destination_attributes": {
            "to_queue_code": "LCAPPROVAL",
            "status": "Pending Approval"
        }
    },
    {
        "current_queue": "LCDRAFTED",
        "action_code": "SAVE",
        "destination_attributes": {
            "to_queue_code": "LCDRAFTED",
            "status": "Drafted",
        }
    },
    {
        "current_queue": "LCAPPROVAL",
        "action_code": "APPROVE",
        "destination_attributes": {
            "to_queue_code": "LCSIGN",
            "status": "Pending Signature"
        }
    },
    {
        "current_queue": "LCAPPROVAL",
        "action_code": "REJECT",
        "destination_attributes": {
            "to_queue_code": "LCREJECTED",
            "status": "Rejected"
        }
    },
    {
        "current_queue": "LCAPPROVAL",
        "action_code": "MOVEBACK",
        "destination_attributes": {
            "to_queue_code": "LCDRAFTED",
            "status": "Drafted"
        }
    },
    {
        "current_queue": "LCSIGN",
        "action_code": "APPROVE",
        "destination_attributes": {
            "to_queue_code": "LCREQUEST",
            "status": "Pending Disbursal Request"
        }
    },
    {
        "current_queue": "LCSIGN",
        "action_code": "REJECT",
        "destination_attributes": {
            "to_queue_code": "LCREJECTED",
            "status": "Rejected"
        }
    },
    {
        "current_queue": "LCREQUEST",
        "action_code": "SUBMIT",
        "destination_attributes": {
            "to_queue_code": "LCDISBURSAL",
            "status": "Pending Disbursal"
        }
    },
    {
        "current_queue": "LCREQUEST",
        "action_code": "REJECT",
        "destination_attributes": {
            "to_queue_code": "LCREJECTED",
            "status": "Rejected"
        }
    },
    {
        "current_queue": "LCDISBURSAL",
        "action_code": "APPROVE",
        "destination_attributes": {
            "to_queue_code": "LCSUCCESS",
            "status": "Success"
        }
    },
    {
        "current_queue": "LCDISBURSAL",
        "action_code": "REJECT",
        "destination_attributes": {
            "to_queue_code": "LCREJECTED",
            "status": "Rejected"
        }
    },
    {
        "current_queue": "LCDISBURSAL",
        "action_code": "MOVEBACK",
        "destination_attributes": {
            "to_queue_code": "LCREQUEST",
            "status": "Pending Disbursal Request"
        }
    }
]

def get_destination_attributes(current_queue: str, action_code: str) -> dict:
    for routing in LOAN_ROUTING:
        if routing["current_queue"] == current_queue and routing["action_code"] == action_code:
            return routing["destination_attributes"]
    return {}
