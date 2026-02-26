from core.utils import wrappers
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class Wrapper(wrappers.BaseWrapper):
    async def __call__(self, *args, **kwargs):

        try:
            slot_lc_number = self.slots.get("slot_lc_number")
            slot_profile = self.slots.get("slot_profile")

            if not slot_lc_number or not slot_profile:
                logger.error("Missing slot_lc_number or slot_profile")
                return

            # Fetch LC
            lc_entry = slot_profile.get("lc_details", {}).get(slot_lc_number, {})
            lc_data = lc_entry.get("lc_data", {})

            if not lc_data:
                logger.error(f"LC not found: {slot_lc_number}")
                return

            lc_type = lc_data.get("type", "").lower()
            currency = lc_data.get("currency", "USD")
            amount = float(lc_data.get("amount", 0))

            # Example dynamic charge logic (replace with real logic)
            charges = round(amount * 0.01, 2)
            total_payable = round(amount + charges, 2)

            formatted_amount = f"{currency} {amount:,.2f}"
            formatted_charges = f"{currency} {charges:,.2f}"
            formatted_total = f"{currency} {total_payable:,.2f}"

            quick_replies = []

            # =========================
            # SIGHT LC
            # =========================
            if lc_type == "sight":

                payment_due_date = lc_data.get("payment_due_date","Not Available")

                body = f"""
                    Payment is due immediately upon document acceptance.
                    
                    LC Amount: {formatted_amount}
                    Charges: {formatted_charges}
                    Total Payable: {formatted_total}

                    Payment Due Date: {payment_due_date}
                    
                    How would you like to proceed?
                    """.strip()

                quick_replies.append({
                    "title": "Authorize Payment",
                    "type": "authorize lc payment",
                    "payload": "authorize lc payment"
                })

                quick_replies.append({
                    "title": "Schedule Payment",
                    "type": "schedule lc payment",
                    "payload": "schedule lc payment"
                })

                quick_replies.append({
                    "title": "View Funding Options",
                    "type": "web_url",
                    "payload": "https://www.mashreq.com/en/uae/corporate/our-sectors/sectors/trading-companies/",
                    "open": "_blank"
                })

            # =========================
            # USANCE LC
            # =========================
            elif lc_type == "usance":

                expiry_date_str = lc_data.get("expiry_date")

                if expiry_date_str:
                    expiry_date = datetime.strptime(expiry_date_str, "%Y-%m-%d")
                    today = datetime.today()
                    days_remaining = max((expiry_date - today).days, 0)
                    formatted_due_date = expiry_date.strftime("%d %b %Y")
                else:
                    formatted_due_date = "Not Available"
                    days_remaining = 0

                body = f"""
                    Payment Due Date: {formatted_due_date}
                    Days Remaining: {days_remaining}
                    
                    LC Amount: {formatted_amount}
                    Charges: {formatted_charges}
                    Total Payable at Maturity: {formatted_total}
                    
                    Would you like to:
                    """.strip()

                # quick_replies.append({
                #     "title": "Accept Draft",
                #     "type": "payload",
                #     "payload": "Accept draft"
                # })

                # quick_replies.append({
                #     "title": "Request Financing",
                #     "type": "payload",
                #     "payload": "Request Financing"
                # })

                quick_replies.append({
                    "title": "Request Financing",
                    "type": "web_url",
                    "payload": "https://www.mashreq.com/en/uae/corporate/our-sectors/sectors/trading-companies/",
                    "open": "_blank"
                })

                quick_replies.append({
                    "title": "Set Payment Reminder",
                    "type": "payload",
                    "payload": "set payment reminder",
                })

            else:
                body = "Payment details are currently unavailable."
                quick_replies = []

            # Set Slots
            self.slots["slot_payment_due_date_body"] = body
            self.slots["slot_payment_due_date_quick_reply"] = quick_replies
            self.slots["slot_lc_amount"] = formatted_amount
            self.slots["slot_lc_charges"] = formatted_charges
            self.slots["slot_lc_total_payable"] = formatted_total

            logger.info(f"Dynamic payment body generated for LC {slot_lc_number}")

        except Exception as e:
            logger.error(f"Error in payment flow wrapper: {e}")