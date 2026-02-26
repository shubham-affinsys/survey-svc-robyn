def run():
    global slot_user_card_choice
    global slot_user_card_choice
    global slot_code
    global slot_upperlimit
    global slot_lowerlimit
    global slot_segment_type
    global slot_scheme_type
    global slot_productcode
    global slot_productcategory
    global slot_producttype
    global slot_skywards_number
    global slot_re_input
    global slot_mobile_app
    global slot_re_input
    global slot_user_card_choice
    global slot_user_card_choice
    global slot_user_card_choice
    global slot_mobile_app
    global slot_txn_log_to_producer
    global channel_id
    global slot_card_choice
    global slot_card_choice
    global slot_card_offer_length
    global slot_card_namef
    global slot_single_card_image
    global slot_final_image
    global slot_user_card_choice_data
    global slot_code
    global slot_upperlimit
    global slot_lowerlimit
    global slot_segment_type
    global slot_scheme_type
    global slot_productcode
    global slot_productcategory
    global slot_producttype
    global slot_1419_rfield2
    global slot_1419_rfield1
    global slot_user_card_choice
    global slot_user_card_choice
    global slot_card_choice_data
    global slot_user_card_choice_data
    global slot_is_ek_skywards_card
    global slot_is_ek_skywards_card
    global slot_user_card_choice
    global slot_user_card_choice_data
    global slot_user_card_choice_data
    global slot_user_card_choice_data
    global slot_user_card_choice_data
    global slot_user_card_choice_data
    global slot_user_card_choice_data
    global slot_user_card_choice_data
    global slot_user_card_choice_data
    global slot_user_card_choice_data
    global slot_user_card_choice_data
    global slot_user_card_choice
    global slot_user_card_choice
    slot_user_card_choice = slot_user_card_choice.lower()
    slot_user_card_choice = slot_user_card_choice.replace("emirate","emirates")
    
    CARD_DATA_MAPPING = {
            "EKP":{
                "product_code":"EKP",
                "family":"EK",
                "single_card_image":"CC_PA_AMOUNT_EKP.png",
                "final_image":"CC_PA_CONGRATS_EKP.png",
                "display_name": "Emirates Platinum"
            },
            "EKS":{
                "product_code":"EKS",
                "family":"EK",
                "single_card_image":"CC_PA_AMOUNT_EKS.png",
                "final_image":"CC_PA_CONGRATS_EKS.png",
                "display_name": "Emirates Signature"
            },
            "EKI":{
                "product_code":"EKI",
                "family":"EK",
                "single_card_image":"CC_PA_AMOUNT_EKI.png",
                "final_image":"CC_PA_CONGRATS_EKI.png",
                "display_name": "Emirates Infinite"
            },
            "DEP":{
                "product_code":"DEP",
                "family":"DE",
                "single_card_image":"CC_PA_AMOUNT_DEP.png",
                "final_image":"CC_PA_CONGRATS_DEP.png",
                "display_name": "Consumer Platinum",
            },
            "DER":{
                "product_code":"DER",
                "family":"DE",
                "single_card_image":"CC_PA_AMOUNT_DER.png",
                "final_image":"CC_PA_CONGRATS_DER.png",
                "display_name": "Consumer Reward",
            },        
            "SHI":{
                "product_code":"SHI",
                "family":"SH",
                "single_card_image":"CC_PA_AMOUNT_SHI.png",
                "final_image":"CC_PA_CONGRATS_SHI.png" ,
                "display_name": "Shams Infinite"
                
            },
            "SHP":{
                "product_code":"SHP",
                "family":"SH",
                "single_card_image":"CC_PA_AMOUNT_SHP.png",
                "final_image":"CC_PA_CONGRATS_SHP.png" ,
                "display_name": "Shams Platinum"
            },
            "SHS":{
                "product_code":"SHS",
                "family":"SH",
                "single_card_image":"CC_PA_AMOUNT_SHS.png",
                "final_image":"CC_PA_CONGRATS_SHS.png" ,
                "display_name": "Shams Signature"
            }
        }
    
    
    
    
    slot_code = ""
    slot_upperlimit = ""
    slot_lowerlimit = ""
    slot_segment_type = ""
    slot_scheme_type = ""
    slot_productcode = ""
    slot_productcategory = ""
    slot_producttype = ""
    slot_skywards_number = ""
    slot_re_input = "true"
    slot_mobile_app = "no"
    if slot_user_card_choice in [x.get("payload") for x in slot_card_choice] or str(slot_user_card_choice).lower() in [str(x.get("payload")).lower() for x in slot_card_choice]:
        slot_re_input = "false"
        
        if slot_card_offer_length ==1 and str(slot_user_card_choice).lower() == "Increase Limit".lower() or str(slot_user_card_choice).lower() == "mobile_app":
            slot_mobile_app = "yes"
            slot_txn_log_to_producer = log_stage("Final Response","User Aborted","User Navigated to Mobile App")
        
        else:
            for k,v in CARD_DATA_MAPPING.items():
                if v["display_name"] == slot_user_card_choice or str(v["display_name"]).lower() == str(slot_user_card_choice).lower():
                    
                    productdesc = k 
                    
                    slot_card_namef = v["display_name"]
                    slot_single_card_image = CARD_DATA_MAPPING[productdesc]["single_card_image"]
                    slot_final_image = CARD_DATA_MAPPING[productdesc]["final_image"]
                    slot_user_card_choice_data = slot_card_choice_data[productdesc]
                    print(slot_user_card_choice_data)
                    slot_code = slot_user_card_choice_data.get("code")
                    slot_upperlimit = slot_user_card_choice_data.get("upperlimit")
                    slot_lowerlimit = slot_user_card_choice_data.get("lowerlimit")
                    slot_segment_type = slot_user_card_choice_data.get("segment_type")
                    slot_scheme_type = slot_user_card_choice_data.get("scheme_type")
                    slot_productcode = slot_user_card_choice_data.get("productcode")
                    slot_productcategory = slot_user_card_choice_data.get("productcategory")
                    slot_producttype = slot_user_card_choice_data.get("producttype")
                    slot_1419_rfield2 = slot_user_card_choice_data.get("rfield2")
                    slot_1419_rfield1 = slot_user_card_choice_data.get("rfield1")
                    if productdesc in ["EKP","EKI","EKS"]:
                        slot_is_ek_skywards_card = "yes"
                    else:
                        slot_is_ek_skywards_card = "no"
    
