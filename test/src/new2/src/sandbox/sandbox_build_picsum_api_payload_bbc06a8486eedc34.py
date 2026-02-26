def run():
    global slot_picsum_clr_conf_rows
    global slot_success_text
    global slot_reference_number
    kv_to_pc = lambda d: [{"name": k, "value": v, "bold": "True"} for k, v in d.items()]
    
    data_dict = {"Reference Number:": slot_reference_number}
    data_dict.update(
        {
            "Transaction Amount: ": " ".join(
                ["AED", customize_amount(data["PrincipalAmount"])]
            ),
            "Transaction Type: ": TRANSACTION_TYPE_MAPPING.get(str(data["TransType"])),
            #   "Transaction Date: ": data["Transaction Date"],
            "Outstanding amount:": " ".join(
                ["AED", customize_amount(data["OutstandingAmount"])]
            ),
            "Booking Tenure:": data["NoOfInstallment"],
            "Installment Due:": data["InstallmentDue"],
            "Charges:": " ".join(["AED", customize_amount(data.get("Charges","0"))]),
        }
    )
    
    slot_picsum_clr_conf_rows = kv_to_pc(data_dict)
    
    slot_success_text = "Your early settlement request has been successfully processed."
    
