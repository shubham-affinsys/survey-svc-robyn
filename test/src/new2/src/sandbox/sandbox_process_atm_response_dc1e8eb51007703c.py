def run():
    global slot_atm_response
    from cache import cache
    from datetime import timedelta
    
    cache.set("ATM_BRANCH_LOCATIONS",get_value_of(slot_atm_response,"Locations"),timeout=int(timedelta(hours=24,minutes=5).total_seconds()))
