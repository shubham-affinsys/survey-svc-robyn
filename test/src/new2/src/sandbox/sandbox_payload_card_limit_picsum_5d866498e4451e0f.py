def run():
    global slot_logo
    global slot_picsum_upperlimit
    global slot_single_card_image
    global slot_OutStandingLimit
    PRODUCT_CODE_IMAGE_MAPPING = {
        "DEP":"CP","DER":"CR","EKI":"EKI","EKP":"EKP","EKS":"EKS"
    }
    
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/" +slot_single_card_image
    slot_picsum_upperlimit = customize_amount(slot_OutStandingLimit)[:-3]
    
    
    
