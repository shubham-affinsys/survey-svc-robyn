from .router import BaseScreenRouter
from ...utils.bb_utility_methods import (
    get_tomorrow_uae_date,
    validate_amount,
    customize_amount,
)
from . import Router
from zoneinfo import ZoneInfo

ATM_CDM_DISPUTE_AMOUNT_MIN_LIMIT = 0
ATM_CDM_DISPUTE_AMOUNT_MAX_LIMIT = 999999


def mapping_to_repr(mapping):
    if isinstance(mapping, list):
        return [{"id": i, "title": i} for i in mapping]

    return [{"id": key, "title": value} for key, value in mapping.items()]


def convert_date_format(date_str):
    # Split the input string by '/' to get day, month, and year
    day, month, year = date_str.split("/")
    # Return the date in YYYYMMDD format
    return f"{year}{month}{day}"



def validate_amount(input_amount: str,reason="") -> int:
    """
    Validates the input amount to ensure it's a whole number (integer).

    Args:
        input_amount (str): The input amount as a string.

    Returns:
        int: The validated whole number amount.a

    Raises:
        ValueError: If the amount is negative or not a whole number.
    """
    # Remove any commas from the input
    cleaned_amount = input_amount.replace(",", "")

    # Convert to a float first to ensure proper numeric conversion
    try:
        amount = float(cleaned_amount)
    except ValueError:
        raise ValueError("Please enter a valid amount")
    
    if reason == "Cheque Deposit":
        if not len(str(amount).split(".")[1]) <= 2:
            raise ValueError("Please enter a valid amount")
    # Check if the amount is a whole number
    else:
        if not amount.is_integer():
            raise ValueError("Please enter a valid amount")

    # Check if the amount is negative
    if not (
        ATM_CDM_DISPUTE_AMOUNT_MIN_LIMIT <= amount <= ATM_CDM_DISPUTE_AMOUNT_MAX_LIMIT
    ):
        raise ValueError("Please enter a valid amount")
    
    if reason == "Cheque Deposit":
        return amount
    
    return int(amount)


from datetime import datetime


def format_timestamp(timestamp_str: str) -> str:
    # UAE = pytz.timezone("Asia/Dubai")

    # Convert the string timestamp to an integer and divide by 1000 to convert from milliseconds to seconds
    # timestamp_in_seconds = int(timestamp_str) / 1000

    # Convert the timestamp to a datetime object
    date_time = datetime.strptime(timestamp_str,"%Y-%m-%d")

    # Format the datetime object to 'dd/mm/yyyy' format
    formatted_date = date_time.strftime("%d/%m/%Y")

    return formatted_date


def format_amount(amount):
    return "AED " + customize_amount(amount)


def get_err_msgs(request):
    data = request.decrypted_body.get("data", {})
    ret = {"machine_number_err": ""}

    for field in REASON_TO_AMT_FIELDS.get(data.get("reason")):
        ret[f"{field}_err"] = ""

    if data.get("reason") in LTGT_MAPPING:
        amt_1_label, amt_2_label = REASON_TO_AMT_FIELDS.get(data.get("reason"))
        ret[f"{amt_1_label}_err"] = ""
        ret[f"{amt_2_label}_err"] = ""

    if (request.decrypted_body.get("data").get("machine_number")) and len(
        request.decrypted_body.get("data")["machine_number"]
    ) > 5:
        return {"machine_number_err": "Machine number cannot be more than 5 characters"}

    amt_valid_flag = True
    for field in REASON_TO_AMT_FIELDS.get(data.get("reason")):
        try:
            validate_amount(data[field],data.get("reason"))
        except ValueError as e:
            print(f"{field} invalid", e)
            ret[f"{field}_err"] = str(e)
            amt_valid_flag = False
    print("------>", amt_valid_flag, ret)
    if not amt_valid_flag:
        return ret

    if data.get("reason") in LTGT_MAPPING:
        amt_1_label, amt_2_label = REASON_TO_AMT_FIELDS.get(data.get("reason"))
        amt_1, amt_2 = data.get(amt_1_label), data.get(amt_2_label)
        action, txt_1, txt_2 = LTGT_MAPPING.get(data.get("reason"))
        if not is_valid_gtlt(amt_1, amt_2, action):
            ret[f"{amt_1_label}_err"] = txt_1
            ret[f"{amt_2_label}_err"] = txt_2
    return ret


def is_valid_gtlt(amt_1, amt_2, action):
    if action == "gt" and int(float(amt_1)) <= int(float(amt_2)):
        return False
    if action == "lt" and int(float(amt_1)) >= int(float(amt_2)):
        return False
    return True


DISPUTE_REASONS = ["Discrepancy in Amounts", "Missing Deposit"]
DESPUTE_TYPES = [
    {
        "title": "Cash Withdrawal",
        "description": "",
        "payload": "cash_withdrawal",
        "type": "payload",
    },
    {
        "title": "Cash Deposit",
        "description": "",
        "payload": "cash_deposit",
        "type": "payload",
    },
    {
        "title": "Cheque Deposit",
        "description": "",
        "payload": "cheque_deposit",
        "type": "payload",
    },
    {
        "title": "Card Payment",
        "description": "",
        "payload": "card_payment",
        "type": "payload",
    },
    {
        "title": "Bill Payment",
        "description": "",
        "payload": "bill_payment",
        "type": "payload",
    },
]
ATM_TYPE = [
    {"title": "DIB ATM", "description": "", "payload": ">dib_>atm", "type": "payload"},
    {
        "title": "Other bank ATM-UAE",
        "description": "",
        "payload": "other_<bank_>atm-uae",
        "type": "payload",
    },
    {
        "title": "Other bank ATM-GCC",
        "description": "",
        "payload": "other_<bank_>atm-gcc",
        "type": "payload",
    },
]


REASON_TO_AMT_FIELDS = {
    "No Cash Received": ("dispute_amt",),
    "Extra Cash Dispensed": ("disp_amt_extra", "trans_amt_extra"),
    "Partial Cash Received": ("disp_amt_part", "trans_amt_part"),
    "Cash Found in ATM": ("amt_found",),
    "UAE No Cash Received": ("dispute_amt",),
    "UAE Partial Cash Received": ("disp_amt", "trans_amt"),
    "GCC No Cash Received": ("dispute_amt",),
    "GCC Partial Cash Received": ("disp_amt", "trans_amt"),
    "Cash Not Credited": ("amt_1", "amt_2"),
    "Cash Found in CDM": ("amt_found",),
    "Cheque Deposit": ("amt_2",),
    "Utility Bill Payment": ("amt_1", "amt_2"),
    "Credit Card Payment": ("amt_1", "amt_2"),
}

REASON_SLOTS = {
    "No Cash Received": {
        "slot_confirmation_text": "To confirm and proceed with ATM Withdrawal Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for ATM Withdrawal dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "Extra Cash Dispensed": {
        "slot_confirmation_text": "To confirm and proceed with ATM Withdrawal Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for ATM Withdrawal dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "Partial Cash Received": {
        "slot_confirmation_text": "To confirm and proceed with ATM Withdrawal Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for ATM Withdrawal dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "Cash Found in ATM": {
        "slot_confirmation_text": "To confirm and proceed with ATM Withdrawal Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for ATM Withdrawal dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "UAE No Cash Received": {
        "slot_confirmation_text": "To confirm and proceed with ATM Withdrawal Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for ATM Withdrawal dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "UAE Partial Cash Received": {
        "slot_confirmation_text": "To confirm and proceed with ATM Withdrawal Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for ATM Withdrawal dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "GCC No Cash Received": {
        "slot_confirmation_text": "To confirm and proceed with ATM Withdrawal Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for ATM Withdrawal dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "GCC Partial Cash Received": {
        "slot_confirmation_text": "To confirm and proceed with ATM Withdrawal Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for ATM Withdrawal dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "Cash Not Credited": {
        "slot_confirmation_text": "To confirm and proceed with Cash Deposit Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for Cash Deposit dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "Cash Found in CDM": {
        "slot_confirmation_text": "To confirm and proceed with Cash Found dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for Cash Found dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "Cheque Deposit": {
        "slot_confirmation_text": "To confirm and proceed with Cheque Deposit Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for Cheque Deposit dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "Utility Bill Payment": {
        "slot_confirmation_text": "To confirm and proceed with Bill Payment Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for Bill Payment dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
    "Credit Card Payment": {
        "slot_confirmation_text": "To confirm and proceed with Credit Card Payment Dispute , an OTP will be sent to you shortly",
        "slot_otp_text": "is your OTP for Credit Card Payment dispute request via DIB alt on WhatsApp. Valid for 5 minutes only. Never share your OTP with anyone.",
    },
}


REASON_COMPONENT_MAPPING = {
    "No Cash Received": {
        "amt_1_visible": False,
        "amt_1_label": "",
        "amt_2_visible": True,
        "amt_2_label": "Dispute Amt. (AED)",
        "acc_card_visible": True,
    },
    "Extra Cash Dispensed": {
        "amt_1_visible": True,
        "amt_1_label": "Dispensed Amt. (AED)",
        "amt_2_visible": True,
        "amt_2_label": "Transaction Amt.-AED",
        "acc_card_visible": True,
    },
    "Partial Cash Received": {
        "amt_1_visible": True,
        "amt_1_label": "Dispensed Amt. (AED)",
        "amt_2_visible": True,
        "amt_2_label": "Transaction Amt.-AED",
        "acc_card_visible": True,
    },
    "Cash Found in ATM": {
        "amt_1_visible": True,
        "amt_1_label": "Amt. Found (AED)",
        "amt_2_visible": False,
        "amt_2_label": "",
        "acc_card_visible": False,
    },
    "UAE No Cash Received": {
        "acc_card_visible": True,
    },
    "UAE Partial Cash Received": {
        "acc_card_visible": True,
    },
    "GCC No Cash Received": {
        "acc_card_visible": True,
    },
    "GCC Partial Cash Received": {
        "acc_card_visible": True,
    },
    "Cash Not Credited": {
        "dropdown_2_visible": True,
        "dropdown_2_label": "Account/Card Number",
        "text_input_3_visible": True,
        "text_input_3_label": "Amt. Credited (AED)",
        "text_input_4_visible": True,
        "acc_card_visible": True,
        "text_input_4_label": "Amt. Deposited (AED)",
    },
    "Cash Found in CDM": {
        "text_input_4_visible": True,
        "text_input_4_label": "Amt. Found (AED)",
    },
    "Cheque Deposit": {
        "dropdown_2_visible": True,
        "dropdown_2_label": "Account/Card Number",
        "text_input_4_visible": True,
        "text_input_4_label": "Cheque Amt. (AED)",
    },
    "Utility Bill Payment": {
        "dropdown_2_visible": True,
        "dropdown_2_label": "Account/Card Number",
        "text_input_2_visible": True,
        "text_input_2_label": "Consumer Number",
        "text_input_3_visible": True,
        "text_input_3_label": "Amt. Credited (AED)",
        "text_input_4_visible": True,
        "text_input_4_label": "Amt. Deposited (AED)",
        "dropdown_3_visible": True,
    },
    "Credit Card Payment": {
        "dropdown_2_visible": True,
        "dropdown_2_label": "Credit Card Number ",
        "text_input_3_visible": True,
        "text_input_3_label": "Amt. Credited (AED)",
        "text_input_4_visible": True,
        "text_input_4_label": "Amt. Deposited (AED)",
    },
}

UTILITY_BILL_PAYMENTS = [
    "Air Arabia",
    "DEWA",
    "DU",
    "Etisalat",
    "FEWA",
    "RTA Salik Recharge",
    "SEWA",
    "Trakhees",
]
LTGT_MAPPING = {
    "Extra Cash Dispensed": (
        "gt",
        "Dispensed amount should be greater than Transaction amount",
        "Transaction amount should be less than Dispensed amount",
    ),
    "Partial Cash Received": (
        "lt",
        "Dispensed amount should be less than Transaction amount",
        "Transaction amount should be greater than Dispensed amount",
    ),
    "UAE Partial Cash Received": (
        "lt",
        "Dispensed amount should be less than Transaction amount",
        "Transaction amount should be greater than Dispensed amount",
    ),
    "GCC Partial Cash Received": (
        "lt",
        "Dispensed amount should be less than Transaction amount",
        "Transaction amount should be greater than Dispensed amount",
    ),
    "Cash Not Credited": (
        "lt",
        "Credited amount should be less than amount deposited",
        "",
    ),
    "Utility Bill Payment": (
        "lt",
        "Credited amount should be less than transaction amount",
        "",
    ),
    "Credit Card Payment": (
        "lt",
        "Credited amount should be less than transaction amount",
        "",
    ),
}

T3GTT4 = []
T3LTT4 = []
GT_ERROR_RESPONSES = {}


# def get_init_screen_components(
#     data,
#     slot_dispute_type,
#     slot_atm_type="",
# ):
#     ret = {}
#     if slot_dispute_type == "cash_withdrawal" and slot_atm_type == ">dib_>atm":
#         ret["text_input_1_visible"] = True
#         ret["text_input_1_label"] = "Machine Number"
#         ret["dropdown_1_visible"] = True
#         ret["dropdown_1_label"] = "Dispute Reason"
#         ret["dropdown_1_source"] = mapping_to_repr(DIB_ATM_DISPUTE_REASONS)

#     if slot_dispute_type == "cash_withdrawal" and (
#         slot_atm_type == "other_<bank_>atm-uae"
#     ):
#         ret["text_input_1_visible"] = True
#         ret["text_input_1_label"] = "Machine Number"
#         ret["dropdown_1_visible"] = True
#         ret["dropdown_1_label"] = "Dispute Reason"
#         ret["dropdown_1_source"] = mapping_to_repr(UAE_ATM_DISPUTE_REASONS)

#     if (
#         slot_dispute_type == "cash_withdrawal"
#         and slot_atm_type == "other_<bank_>atm-gcc"
#     ):
#         ret["text_input_1_visible"] = True
#         ret["text_input_1_label"] = "Machine Number"
#         ret["dropdown_1_visible"] = True
#         ret["dropdown_1_label"] = "Dispute Reason"
#         ret["dropdown_1_source"] = mapping_to_repr(GCC_ATM_DISPUTE_REASONS)

#     elif slot_dispute_type == "cash_deposit":
#         ret["text_input_1_visible"] = True
#         ret["text_input_1_label"] = "Machine Number"
#         ret["dropdown_1_visible"] = True
#         ret["dropdown_1_label"] = "Dispute Reason"
#         ret["dropdown_1_source"] = mapping_to_repr(CDM_DISPUTE_REASONS)

#     elif slot_dispute_type == "cheque_deposit":
#         ret["text_input_1_visible"] = True
#         ret["text_input_1_label"] = "Machine Number"
#         ret["dropdown_1_visible"] = True
#         ret["dropdown_1_label"] = "Dispute Reason"
#         ret["dropdown_1_source"] = mapping_to_repr(CHEQUE_DISPUTE_REASONS)

#     elif slot_dispute_type == "bill_payment":
#         ret["text_input_1_visible"] = True
#         ret["text_input_1_label"] = "Machine Number"
#         ret["dropdown_1_visible"] = True
#         ret["dropdown_1_label"] = "Dispute Reason"
#         ret["dropdown_1_source"] = mapping_to_repr(BILL_PAYMENT_DISPUTE_REASONS)

#     elif slot_dispute_type == "card_payment":
#         ret["text_input_1_visible"] = True
#         ret["text_input_1_label"] = "Machine Number"
#         ret["dropdown_1_visible"] = True
#         ret["dropdown_1_label"] = "Dispute Reason"
#         ret["dropdown_1_source"] = mapping_to_repr(CARD_PAYMENT_DISPUTE_REASONS)

#     if len(ret["dropdown_1_source"]) == 1:
#         ret["dropdown_1_value"] = ret["dropdown_1_source"][0]["id"]
#         get_reson_based(ret, slot_dispute_type, slot_atm_type, ret["dropdown_1_value"])
#     data.update(ret)

#     return data


#   "machine_id_required": (
#                     self.slots["slot_dispute_type"] == "cash_deposit"
#                 )
#                 or (self.slots["slot_atm_type"] == ">dib_>atm"),
#                 "deposit_amount_required": (
#                     self.slots["slot_dispute_type"] == "cash_deposit"
#                 ),
#                 "dispute_amount_display_name": (
#                     "Cheque Amount"
#                     if self.slots["slot_dispute_type"] == "cheque_deposit"
#                     else "Dispute Amount"
#                 ),
#                 "dispute_reasons": [{"id": i, "title": i} for i in DISPUTE_REASONS],
#                 "transaction_date_max_date": str(
#                     int(get_tomorrow_uae_date().timestamp())
#                 )
#                 + "000",


def get_reson_based(data, reason=""):
    ret = {}
    for field in REASON_TO_AMT_FIELDS.get(reason):
        ret[f"{field}_visible"] = True
        ret[f"{field}_err"] = ""
    if "acc_card_visible" in REASON_COMPONENT_MAPPING.get(reason):
        ret["acc_card_visible"] = True

    data.update(ret)
    return data

def mask_card(card_number):
    card_number = str(card_number)
    return card_number[:6] + "X" * 6 + card_number[-4:]

@Router.add_route("FORMS_ID_DISPUTE")
class ATMCDMDispute(BaseScreenRouter):
    DISPUTE_INFO = "DISPUTE_INFO"

    CASH_WITHDRAWAL = "CASH_WITHDRAWAL"
    GCC_CASH_WITHDRAWAL = "GCC_CASH_WITHDRAWAL"
    UAE_CASH_WITHDRAWAL = "UAE_CASH_WITHDRAWAL"
    CASH_DEPOSIT = "CASH_DEPOSIT"
    CHEQUE_DEPOSIT = "CHEQUE_DEPOSIT"
    CARD_PAYMENT = "CARD_PAYMENT"
    BILL_PAYMENT = "BILL_PAYMENT"

    MAPPING = {
        "cash_withdrawal;>dib_>atm": CASH_WITHDRAWAL,
        "cash_withdrawal;other_<bank_>atm-uae": UAE_CASH_WITHDRAWAL,
        "cash_withdrawal;other_<bank_>atm-gcc": GCC_CASH_WITHDRAWAL,
        "cash_deposit": CASH_DEPOSIT,
        "cheque_deposit": CHEQUE_DEPOSIT,
        "card_payment": CARD_PAYMENT,
        "bill_payment": BILL_PAYMENT,
    }
    CASH_WITHDRAWAL_REASONS = [
        "No Cash Received",
        "Partial Cash Received",
        "Extra Cash Dispensed",
        "Cash Found in ATM",
    ]
    UAE_CASH_WITHDRAWAL_REASONS = ["UAE No Cash Received", "UAE Partial Cash Received"]
    GCC_CASH_WITHDRAWAL_REASONS = ["GCC No Cash Received", "GCC Partial Cash Received"]
    CASH_DEPOSIT_REASONS = ["Cash Not Credited", "Cash Found in CDM"]
    CHEQUE_DEPOSIT_REASONS = ["Cheque Deposit"]
    BILL_PAYMENT_REASONS = ["Utility Bill Payment"]
    CARD_PAYMENT_REASONS = ["Credit Card Payment"]

    def valid_amount(self, data):
        return True

    def extract_amount(self, data):
        return int(data)

    # def dispute_info_handler(self, request, *args, **kwargs):
    #     data = request.decrypted_body.get("data")
    #     if data.get("refactor"):
    #         ret = self.get_defaults()
    #         get_init_screen_components(
    #             ret,
    #             self.slots["slot_dispute_type"],
    #             self.slots["slot_atm_type"],
    #         )
    #         get_reson_based(
    #             ret,
    #             self.slots["slot_dispute_type"],
    #             self.slots["slot_atm_type"],
    #             data.get("dropdown_1"),
    #         )
    #         ret["dropdown_1_value"] = data.get("dropdown_1")

    #         return {
    #             "screen": self.DISPUTE_INFO,
    #             "data": ret,
    #         }

    #     if error_messages := self.is_valid(data):
    #         return {
    #             "screen": self.DISPUTE_INFO,
    #             "data": error_messages,
    #         }

    #     for k, v in data.items():
    #         self.slots[f"slot_{k}"] = v

    #     return self.end_form_response(data, request)

    def get_acc_card(self):
        return (self.slots["slot_acc_list"] or []) + (
            self.slots["slot_card_list"]
        ) or []

    def is_valid(self, data):
        ret = {
            "text_input_1_error": "",
            "text_input_3_error": "",
            "text_input_3_error": "",
            "text_input_3_error": "",
            "text_input_3_error": "",
        }
        if data.get("text_input_1") and len(data.get("text_input_1")) > 5:
            ret.update(
                {"text_input_1_error": "Machine number cannot be more than 5 digits"}
            )
        if data.get("text_input_3"):
            if not self.valid_amount(data.get("text_input_3")):
                ret.update({"text_input_3_error": "Invalid amount"})

        if data.get("text_input_4"):
            if not self.valid_amount(data.get("text_input_4")):
                ret.update({"text_input_3_error": "Invalid amount"})

        if data.get("text_input_3") and data.get("text_input_4"):
            if data.get("dropdown_1") in T3GTT4:
                if self.extract_amount(data.get("text_input_3")) < self.extract_amount(
                    data.get("text_input_4")
                ):
                    ret.update(
                        {
                            "text_input_3_error": GT_ERROR_RESPONSES.get(
                                data.get("dropdown_1")
                            )
                        }
                    )
            else:
                if self.extract_amount(data.get("text_input_3")) > self.extract_amount(
                    data.get("text_input_4")
                ):
                    ret.update(
                        {
                            "text_input_3_error": GT_ERROR_RESPONSES.get(
                                data.get("dropdown_1")
                            )
                        }
                    )
        return ret

    def get_defaults(self):
        dispute_type = self.slots["slot_dispute_type"]
        dropdown_2_source = (self.slots["slot_card_list"]) or []
        if dispute_type != "card_payment":
            dropdown_2_source = (self.slots["slot_acc_list"] or []) + dropdown_2_source
        return {
            "text_1_visible": False,
            "text_input_1_visible": False,
            "text_input_1_label": "",
            "dropdown_1_visible": False,
            "dropdown_1_label": "",
            "dropdown_1_source": [],
            "dropdown_1_value": "",
            "dropdown_2_visible": False,
            "dropdown_2_label": "",
            "dropdown_2_source": dropdown_2_source,
            "text_input_2_visible": False,
            "text_input_2_label": "",
            "text_input_3_visible": False,
            "text_input_3_label": "",
            "text_input_4_visible": False,
            "text_input_4_label": "",
            "dropdown_3_visible": False,
            "dropdown_3_label": "",
            "dropdown_3_source": mapping_to_repr(UTILITY_BILL_PAYMENTS),
        }

    def get_init_screen(self):
        key = self.slots["slot_dispute_type"]
        if key == "cash_withdrawal":
            key += ";" + self.slots.get("slot_atm_type", "")

        return self.MAPPING.get(key)

    def format_acc(self, acc):
        for i in self.get_acc_card():
            if i.get("id") == acc:
                return str(i.get("title"))

    def build_picsum(self, request):
        action_func_mapping = {
            "amt_format": format_amount,
            "date_format": format_timestamp,
            "acc_card_format": self.format_acc,
        }
        picsum_rows = {}
        data = request.decrypted_body.get("data")
        screen = request.decrypted_body.get("screen")
        fields = REASON_TO_AMT_FIELDS[data.get("reason")]
        acc_card_selection_present = REASON_COMPONENT_MAPPING[data.get("reason")]

        for key, value in data.get("picsum_data").items():
            if "$" not in key:
                picsum_rows[key] = value
            else:
                action, data, av = key.split("$")
                if action == "amt_format" and av not in fields:
                    continue

                if action == "acc_card_format" and not acc_card_selection_present:
                    continue

                picsum_rows[data] = action_func_mapping[action](value)
        print("Picsum rows:", picsum_rows)
        self.slots["slot_picsum_rows"] = picsum_rows

    def set_code_add_info(self, request):
        data = request.decrypted_body.get("data")
        transaction_code_mapping = {
            "No Cash Received": "1424",
            "Partial Cash Received": "1207",
            "Extra Cash Dispensed": "1125",
            "Cash Found in ATM": "1018",
            "UAE No Cash Received": "1163",
            "UAE Partial Cash Received": "1206",
            "GCC No Cash Received": "1162",
            "GCC Partial Cash Received": "1205",
            "Cash Not Credited": "1020",
            "Cash Found in CDM": "1019",
            "Cheque Deposit": "1022",
            "Utility Bill Payment": "1230",
            "Credit Card Payment": "1028",
        }
        additioaal_info_mapping = {
            "No Cash Received": {
                "tvs_genericentityid": "machine_number",
                "tvs_murabahacrcard": "acc_card",
                "tvs_disputeamount": "^amtdispute_amt",
                "tvs_datetime": "transaction_date",
            },
            "Partial Cash Received": {
                "tvs_genericentityid": "machine_number",
                "tvs_murabahacrcard": "acc_card",
                "tvs_dispensedamount": "^amtdisp_amt_part",
                "tvs_originaltransactionamount": "^amttrans_amt_part",
                "tvs_datetime": "transaction_date",
            },
            "Extra Cash Dispensed": {
                "tvs_genericentityid": "machine_number",
                "tvs_murabahacrcard": "acc_card",
                "tvs_dispensedamount": "^amtdisp_amt_extra",
                "tvs_originaltransactionamount": "^amttrans_amt_extra",
                "tvs_datetime": "transaction_date",
            },
            "Cash Found in ATM": {
                "tvs_genericentityid": "machine_number",
                "tvs_murabahacrcard": "acc_card",
                "tvs_curr1": "^amtamt_found",
                "tvs_datetime": "transaction_date",
            },
            "UAE No Cash Received": {
                "tvs_genericentityid": "^static000",
                "tvs_murabahacrcard": "acc_card",
                "tvs_disputeamount": "^amtdispute_amt",
                "tvs_datetime": "transaction_date",
            },
            "UAE Partial Cash Received": {
                "tvs_genericentityid": "^static000",
                "tvs_murabahacrcard": "acc_card",
                "tvs_dispensedamount": "^amtdisp_amt",
                "tvs_originaltransactionamount": "^amttrans_amt",
                "tvs_datetime": "transaction_date",
            },
            "GCC No Cash Received": {
                "tvs_genericentityid": "^static000",
                "tvs_murabahacrcard": "acc_card",
                "tvs_disputeamount": "^amtdispute_amt",
                "tvs_datetime": "transaction_date",
            },
            "GCC Partial Cash Received": {
                "tvs_genericentityid": "^static000",
                "tvs_murabahacrcard": "acc_card",
                "tvs_dispensedamount": "^amtdisp_amt",
                "tvs_originaltransactionamount": "^amttrans_amt",
                "tvs_datetime": "transaction_date",
            },
            "Cash Not Credited": {
                "tvs_genericentityid": "machine_number",
                "tvs_murabahacrcard": "acc_card",
                "tvs_dispensedamount": "^amtamt_1",
                "tvs_amountdeposited": "^amtamt_2",
                "tvs_datetime": "transaction_date",
            },
            "Cash Found in CDM": {
                "tvs_genericentityid": "machine_number",
                "tvs_curr2": "^amtamt_found",
                "tvs_datetime": "transaction_date",
                "tvs_curr1": "^amtamt_found",
            },
            "Cheque Deposit": {
                "tvs_genericentityid": "machine_number",
                "tvs_murabahacrcard": "acc_card",
                "tvs_curr1": "^amtamt_2",
                "tvs_originaltransactionamount": "^amtamt_2",
                "tvs_datetime": "transaction_date",
            },
            "Utility Bill Payment": {
                "tvs_genericentityid": "machine_number",
                "tvs_generic2id": "payment_type",
                "tvs_visano": "consumer_number",
                "tvs_murabahacrcard": "acc_card",
                "tvs_dispensedamount": "^amtamt_1",
                "tvs_amountdeposited": "^amtamt_2",
                "tvs_mobileno": "$slot_rmn",
                "tvs_datetime": "transaction_date",
            },
            "Credit Card Payment": {
                "tvs_genericentityid": "machine_number",
                "tvs_murabahacrcard": "acc_card",
                "tvs_dispensedamount": "^amtamt_1",
                "tvs_amountdeposited": "^amtamt_2",
                "tvs_cif": "$slot_user_cif",
                "tvs_datetime": "transaction_date",
            },
        }
        data["transaction_date"] = format_timestamp(data["transaction_date"])
        slot_additionalInformation = []
        self.slots["slot_transaction_code"] = transaction_code_mapping[
            data.get("reason")
        ]

        for k, v in additioaal_info_mapping.get(data.get("reason")).items():
            if "acc_card" == v:

                key = "tvs_bankaccount"
                infoValue = data.get(v)
                if len(data.get(v)) != 15:
                    key = "tvs_customercardid"
                    infoValue = mask_card(infoValue)

                slot_additionalInformation.append(
                    {"infoName": key, "infoValue": infoValue}
                )
                continue

            if "$" not in v:
                if "transaction_date" == v:
                    slot_additionalInformation.append(
                        {
                            "infoName": k,
                            "infoValue": convert_date_format(
                                data.get(v).replace(",", "")
                            ),
                        }
                    )
                    continue

                if not v:
                    slot_additionalInformation.append({"infoName": k, "infoValue": ""})
                elif v.startswith("^amt"):
                    generic_field_amt = float(data.get(v.replace("^amt", "")).replace(",", ""))
                    if data.get("reason") != "Cheque Deposit":
                        generic_field_amt = int(generic_field_amt)
                    slot_additionalInformation.append(
                        {
                            "infoName": k,
                            "infoValue": str(generic_field_amt),
                        }
                    )
                elif v.startswith("^static"):
                    slot_additionalInformation.append(
                        {"infoName": k, "infoValue": v.replace("^static", "")}
                    )
                else:
                    slot_additionalInformation.append(
                        {"infoName": k, "infoValue": data.get(v).replace(",", "")}
                    )
            else:
                slot_additionalInformation.append(
                    {"infoName": k, "infoValue": self.slots[v.replace("$", "")]}
                )

        slot_additionalInformation.append(
            {
                "infoName": "tvs_rfidetails",
                "infoValue": f"ATM/CDM ID: {data.get('machine_number','000')}",
            }
        )
        slot_additionalInformation.append(
            {
                "infoName": "tvs_telephoneno",
                "infoValue": f"{self.channel_id}",
            }
        )
        self.slots["slot_additionalInformation"] = slot_additionalInformation

    def handle_submit(self, request):
        data = request.decrypted_body.get("data")
        self.build_picsum(request)
        self.set_code_add_info(request)
        for k, v in data.items():
            self.slots[f"slot_{k}"] = v

        for k, v in REASON_SLOTS[data["reason"]].items():
            self.slots[k] = v
        return self.end_form_response(data, request)

    def init_handler(self, request, *args, **kwargs):
        screen = self.get_init_screen()

        data = getattr(self, f"{screen.lower()}_init")(request, screen)
        return {
            "screen": screen,
            "data": data,
        }

    def generic_init(self, request, screen):
        """This function is used to init the screen. if reason list is more than one, all fields are not visible
        else they are visible
        """
        ret = {}
        print("Request and screen===>", screen)
        for reason in getattr(self, f"{screen.upper()}_REASONS"):
            for field in REASON_TO_AMT_FIELDS.get(reason):
                ret[f"{field}_visible"] = False
                ret[f"{field}_err"] = ""
        if len(getattr(self, f"{screen.upper()}_REASONS")) != 1:
            return ret
        for field in REASON_TO_AMT_FIELDS.get(
            getattr(self, f"{screen.upper()}_REASONS")[0]
        ):
            ret[f"{field}_visible"] = True
            ret[f"{field}_err"] = ""

        print("Ret===>", ret)
        return ret

    def cash_withdrawal_init(self, request, screen):
        ret = self.generic_init(request, screen)
        ret.update(
            {
                "acc_card_visible": False,
            }
        )
        ret["transaction_date_max_date"] = str(get_tomorrow_uae_date())
        return ret

    def gcc_cash_withdrawal_init(self, request, screen):
        ret = self.generic_init(request, screen)
        ret.update(
            {
                "acc_card_visible": True,
            }
        )
        ret["acc_card_source"] = self.get_acc_card()
        ret["transaction_date_max_date"] = str(get_tomorrow_uae_date())
        return ret

    def uae_cash_withdrawal_init(self, request, screen):
        return self.gcc_cash_withdrawal_init(request, screen)

    def cash_deposit_init(self, request, screen):
        ret = self.generic_init(request, screen)
        ret.update(
            {
                "acc_card_visible": False,
            }
        )
        ret["transaction_date_max_date"] = str(get_tomorrow_uae_date())
        return ret

    def cheque_deposit_init(self, request, screen):
        return self.gcc_cash_withdrawal_init(request, screen)

    def card_payment_init(self, request, screen):
        return self.gcc_cash_withdrawal_init(request, screen)

    def bill_payment_init(self, request, screen):
        return self.gcc_cash_withdrawal_init(request, screen)

    def cash_withdrawal_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        if data.get("refactor"):
            reason = data.get("reason")
            ret = self.generic_init(request, request.decrypted_body.get("screen"))
            if not reason:
                return {"screen": request.decrypted_body.get("screen"), "data": ret}
            get_reson_based(ret, reason)
            if ret.get("acc_card_visible"):
                ret["acc_card_source"] = self.get_acc_card()
            return {"screen": request.decrypted_body.get("screen"), "data": ret}

        err = get_err_msgs(request)
        if self.validate_dict_with_value(err):
            return {"screen": request.decrypted_body.get("screen"), "data": err}
        return self.handle_submit(request)

    def validate_dict_with_value(self, dict):
        for k, v in dict.items():
            if v:
                return True
        return False

    def gcc_cash_withdrawal_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        if data.get("refactor"):
            reason = data.get("reason")
            ret = self.generic_init(request, request.decrypted_body.get("screen"))
            if not reason:
                return {"screen": request.decrypted_body.get("screen"), "data": ret}
            print("debug", ret)
            get_reson_based(ret, reason)
            print("debug", ret)
            if ret.get("acc_card_visible"):
                ret["acc_card_source"] = self.get_acc_card()
            return {"screen": request.decrypted_body.get("screen"), "data": ret}
        err = get_err_msgs(request)
        if self.validate_dict_with_value(err):
            return {"screen": request.decrypted_body.get("screen"), "data": err}
        return self.handle_submit(request)

    def uae_cash_withdrawal_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        if data.get("refactor"):
            reason = data.get("reason")
            ret = self.generic_init(request, request.decrypted_body.get("screen"))
            if not reason:
                return {"screen": request.decrypted_body.get("screen"), "data": ret}
            get_reson_based(ret, reason)
            if ret.get("acc_card_visible"):
                ret["acc_card_source"] = self.get_acc_card()
            return {"screen": request.decrypted_body.get("screen"), "data": ret}
        err = get_err_msgs(request)
        if self.validate_dict_with_value(err):
            return {"screen": request.decrypted_body.get("screen"), "data": err}
        return self.handle_submit(request)

    def cash_deposit_handler(self, request, *args, **kwargs):
        data = request.decrypted_body.get("data")
        if data.get("refactor"):
            reason = data.get("reason")
            ret = self.generic_init(request, request.decrypted_body.get("screen"))
            if not reason:
                return {"screen": request.decrypted_body.get("screen"), "data": ret}
            get_reson_based(ret, reason)
            if ret.get("acc_card_visible"):
                ret["acc_card_source"] = self.get_acc_card()
            return {"screen": request.decrypted_body.get("screen"), "data": ret}
        err = get_err_msgs(request)
        if self.validate_dict_with_value(err):
            return {"screen": request.decrypted_body.get("screen"), "data": err}
        return self.handle_submit(request)

    def cheque_deposit_handler(self, request, *args, **kwargs):

        err = get_err_msgs(request)
        if self.validate_dict_with_value(err):
            return {"screen": request.decrypted_body.get("screen"), "data": err}
        return self.handle_submit(request)

    def card_payment_handler(self, request, *args, **kwargs):

        err = get_err_msgs(request)
        if self.validate_dict_with_value(err):
            return {"screen": request.decrypted_body.get("screen"), "data": err}
        return self.handle_submit(request)

    def bill_payment_handler(self, request, *args, **kwargs):

        err = get_err_msgs(request)
        if self.validate_dict_with_value(err):
            return {"screen": request.decrypted_body.get("screen"), "data": err}
        return self.handle_submit(request)
