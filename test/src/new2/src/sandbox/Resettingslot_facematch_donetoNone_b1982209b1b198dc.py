def run():
    global slot_facematch_review
    global slot_facematch_done
    slot_facematch_review = "Success" if slot_facematch_done == "yes" else "Fail"
