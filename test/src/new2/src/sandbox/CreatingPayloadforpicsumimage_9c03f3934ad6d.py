def run():
    global slot_max_salary_image
    global slot_advance_expiry_date
    global slot_advance_max_charges
    global slot_max_advance
    #print("creating payload for image...")
    #print("slot_max_advance ==> ", customize_amount(slot_max_advance))
    #print("slot_advance_expiry_date ===> ", slot_advance_expiry_date)
    #print("slot_advance_max_charges ==> ", slot_advance_max_charges)
    max_salary_image = {
        "client": "dib",
        "txn_template": "offers_gifts",
        "data": {
        "title":"Current",
        "currency":"AED",
        "amount": f'{float(slot_max_advance):,.2f}',
        "maximum_eligible_amount": "Expiry Date: " + slot_advance_expiry_date,
        "processing_fees": "AED"+ " " + customize_amount(slot_advance_max_charges),
        "logo": MINIO_URL_INTERNAL + "/files/picsum_assets/offer.png"
        }
    }
    
    import json
    slot_max_salary_image = json.dumps(max_salary_image)
    #print("Paylod for picsum ====> ", slot_max_salary_image)
