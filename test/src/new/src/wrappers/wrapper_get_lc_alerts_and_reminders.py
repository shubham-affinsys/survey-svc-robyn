#wrapper
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)
class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):

        get_profile()
    
        payment_due_days = 3
        slot_lc_expiry_reminder = ""
        slot_upcoming_lc_events = "NO upcoming events."
    
        is_shipment_present = "True"
        
        quick_replies = []
        
    
        if is_shipment_present:
            
            slot_upcoming_lc_events = f"Shipment latest date approaching\nPayment due in {payment_due_days} days\nLC expiry approaching"
            slot_lc_expiry_reminder = "Would you like reminders via: "
        
            quick_replies = [
                {
                "title" : "Email",
                "type" : "payload",
                "payload" : "Email"
                },{
                "title" : "WhatsApp",
                "type" : "payload",
                "payload" : "WhatsApp"
                },{
                "title" : "Both",
                "type" : "payload",
                "payload" : "Both"
                },
            ]

        self.slots["slot_upcoming_lc_events"] = slot_upcoming_lc_events
        self.slots["slot_lc_expiry_reminder"] = slot_lc_expiry_reminder
        self.slots["slot_lc_expiry_reminder_options"] = quick_replies
        self.slots["slot_is_shipment_present"] = is_shipment_present
        



    def get_profile():
        pass