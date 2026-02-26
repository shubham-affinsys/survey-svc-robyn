def run():
    global slot_picsum_clr_conf_rows
    global slot_epp_data
    global slot_selected_epp
    kv_to_pc = lambda d: [{"name": k, "value": v, "bold": "True"} for k, v in d.items()]
    
    data: dict = slot_epp_data[slot_selected_epp]
    print(f"data ----- {data}")
    
    
    slot_picsum_clr_conf_rows = kv_to_pc(
        {
            "Transaction Amount: ": " ".join([
                "AED", customize_amount(data["PrincipalAmount"])]
            ),
            "Transaction Type: ": TRANSACTION_TYPE_MAPPING.get(str(data["TransType"])),
            #   "Transaction Date: ": data["Transaction Date"],
            "Outstanding amount:": " ".join([
                "AED", customize_amount(data["OutstandingAmount"])]
            ),
            "Booking Tenure:": data["NoOfInstallment"],
            "Installment Due:": data["InstallmentDue"],
            "Charges:": " ".join(["AED", customize_amount(data.get("Charges","0"))])
        }
    )
    
