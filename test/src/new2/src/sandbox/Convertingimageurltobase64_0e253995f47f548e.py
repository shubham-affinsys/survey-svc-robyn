def run():
    global slot_affimage_min_base64
    global slot_proceed_form_status
    global slot_affimage_min_url
    global slot_affimage_min_base64
    print("converting slot_affimage_avg_url to base64")
    import base64
    
    slot_affimage_min_base64 = image_b64_convert(slot_affimage_min_url)
    print("\n\n\n\n\n\nreturned type... ", type(slot_affimage_min_base64))
    slot_proceed_form_status = "proceed"
    
