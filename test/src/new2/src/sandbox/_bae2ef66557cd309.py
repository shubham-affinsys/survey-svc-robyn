def run():
    global slot_pf_topup_tenor
    slot_pf_topup_tenor = """{
        "client": "dib",
        "txn_template": "success_payment",
        "data": {
           "success_message":"Your application has been successfully processed",
           "logo":"https://dev.dib.bankbuddy.me/files/picsum_assets/salary.png",
           "logo_title":"Salary in advance",
           "logo_subtitle":"22/06/2022",
           "currency":"AED",
           "amount":"13,500",
           "reference_no":"DAP1646984974178",
           "bank_charges":"AED 309.75"
        }
    }"""
