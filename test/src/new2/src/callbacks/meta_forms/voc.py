from .router import BaseScreenRouter
from . import Router


def mapping_to_repr(mapping):
    if isinstance(mapping, list):
        return [{"id": i, "title": i} for i in mapping]

    return [{"id": key, "title": value} for key, value in mapping.items()]


# Constants and Configurations

QONE_RATING_MAPPING = {
    "1": "😍 Extremely Satisfied",
    "2": "😃 Satisfied",
    "3": "🙂 Neutral",
    "4": "😐 Unsatisfied",
    "5": "😞 Extremely Unsatisfied",
}

QONE_REASON_MAPPING = {
    "1": "Service Requests",
    "2": "Ease of Use",
    "3": "Functionality",
}
QONE_REASON_SUBREASON_MAPPING = {
    "1": [
        "Issuance of Liability Letter",
        "Issuance of NoLiability Letter",
        "Processing of PF settlement",
        "Processing of AF settlement",
        "Issuance of other letters",
        "Status of Service Request",
    ],
    "2": [
        "Time taken to complete request",
        "Effort to complete request",
        "Service options offered",
        "Design versus other banks",
    ],
    "3": [
        "Credit card payment",
        "Booking of Cash on Card",
        "Easy Payment Plan booking",
        "Block & replacement of card",
        "Account enquiry",
        "Card enquiry",
        "Finance enquiry",
    ],
}
QTWO_RATING_MAPPING = [
    {"id": "0", "title": "0 - Not likely at all"},
    {"id": "1", "title": "1"},
    {"id": "2", "title": "2"},
    {"id": "3", "title": "3"},
    {"id": "4", "title": "4"},
    {"id": "5", "title": "5"},
    {"id": "6", "title": "6"},
    {"id": "7", "title": "7 - Neutral"},
    {"id": "8", "title": "8"},
    {"id": "9", "title": "9"},
    {"id": "10", "title": "10 - Extremely likely"},
]
QTWO_REASON_MAPPING = [
    "Speed of Service",
    "Professional & Courteous Staff",
    "Process and Documentation",
    "Product Offerings",
    "Branches/Service Ctrs Ambiance",
    "Support and Assistance",
    "Ease of Access",
    "Information clarity",
    "DIB alt mobile app",
    "DIB alt online banking",
    "DIB alt on WhatsApp",
    "DIB alt ATM/CDM availability",
    "DIB alt Phone banking",
    "Sharia",
]


# @Router.add_route("FORMS_ID_VOC")
class VOCRouter(BaseScreenRouter):
    QONE_RATING = "QONE_RATING"
    QONE_REASON = "QONE_REASON"
    QONE_SUBREASON = "QONE_SUBREASON"
    QONE_SUBREASONS_DISPLAY = "QONE_SUBREASONS_DISPLAY"
    QONE_ADDITIONAL_REMARKS = "QONE_ADDITIONAL_REMARKS"
    QTWO_RATING = "QTWO_RATING"
    QTWO_REASON = "QTWO_REASON"
    QTWO_REMARKS = "QTWO_REMARKS"

    def init_handler(self, request):
        self.slots["slot_qone_subreasons"] = []
        self.slots["slot_qone_subreasons_display"] = []
        self.slots["slot_qone_reason"] = {}
        self.slots["slot_qone_reason_display"] = []
        return {
            "screen": self.QONE_RATING,
            "data": {"qone_rating_mapping": mapping_to_repr(QONE_RATING_MAPPING)},
        }

    def qone_rating_handler(self, request, *args, **kwargs):
        qone_rating = request.decrypted_body.get("data", {}).get("qone_rating")
        self.slots["slot_qone_rating"] = qone_rating
        self.slots["slot_qone_rating_display"] = QONE_RATING_MAPPING.get(
            str(qone_rating)
        )

        qone_reason_question = ""

        if int(qone_rating) in [1, 2]:
            qone_reason_question = "What made you happy?"
        elif int(qone_rating) in [3]:
            qone_reason_question = "What can we improve?"

        elif int(qone_rating) in [4, 5]:
            qone_reason_question = "What made you unhappy?"

        return {
            "screen": self.QONE_REASON,
            "data": {
                "qone_reason_mapping": mapping_to_repr(QONE_REASON_MAPPING),
                "qone_reason_question": qone_reason_question,
            },
        }

    def qone_reason_handler(self, request, *args, **kwrags):
        qone_reason_from_api = request.decrypted_body.get("data", {}).get("qone_reason")
        qone_reason = self.slots.get("slot_qone_reason") or {}

        qone_reason[QONE_REASON_MAPPING.get(str(qone_reason_from_api))] = []

        self.slots["slot_qone_reason"] = qone_reason

        return {
            "screen": self.QONE_SUBREASON,
            "data": {
                "qone_reason": QONE_REASON_MAPPING.get(str(qone_reason_from_api)),
                "qone_subreason_mapping": mapping_to_repr(
                    QONE_REASON_SUBREASON_MAPPING.get(str(qone_reason_from_api))
                ),
            },
        }

    def format_qone_selected_subreasons(self, qone_subreasons):
        return "\n\n".join([f"• {i}" for i in qone_subreasons])

    def qone_subreason_handler(self, request, *args, **kwargs):
        qone_reason = request.decrypted_body.get("data", {}).get("qone_reason", [])
        slot_qone_reason = self.slots["slot_qone_reason"]
        qone_subreasons = request.decrypted_body.get("data", {}).get(
            "qone_subreasons", []
        )
        slot_qone_reason[qone_reason] = qone_subreasons
        self.slots["slot_qone_reason"] = slot_qone_reason
        subreasons_tb_displayed = []
        for v in slot_qone_reason.values():
            subreasons_tb_displayed.extend(v)
        return {
            "screen": self.QONE_SUBREASONS_DISPLAY,
            "data": {
                "qone_selected_subreasons": self.format_qone_selected_subreasons(
                    subreasons_tb_displayed
                )
            },
        }

    def qone_subreasons_display_handler(self, request, *args, **kwargs):
        if request.decrypted_body.get("data", {}).get("add_reason"):
            return {
                "screen": self.QONE_REASON,
                "data": {"qone_reason_mapping": mapping_to_repr(QONE_REASON_MAPPING)},
            }
        return {
            "screen": self.QTWO_RATING,
            "data": {"qtwo_rating_mapping": (QTWO_RATING_MAPPING)},
        }

    def qone_additional_remarks_handler(self, request, *args, **kwargs):
        self.slots["slot_qone_additional_remarks"] = qone_additional_remarks = (
            (request.decrypted_body.get("data", {}).get("qone_additional_remarks"))
            .strip()
            .strip("\n")
        )
        qone_subreasons = self.slots["slot_qone_subreasons"]
        if qone_additional_remarks not in qone_subreasons:
            qone_subreasons.append(qone_additional_remarks)
        self.slots["slot_qone_subreasons"] = qone_subreasons
        self.slots["slot_qone_subreasons_display"] = qone_subreasons
        return {
            "screen": self.QONE_SUBREASONS_DISPLAY,
            "data": {
                "qone_selected_subreasons": self.format_qone_selected_subreasons(
                    qone_subreasons
                )
            },
        }

    def qtwo_rating_handler(self, request, *args, **kwargs):
        qtwo_rating = request.decrypted_body.get("data", {}).get("qtwo_rating")

        self.slots["slot_qtwo_rating_display"] = qtwo_rating
        self.slots["slot_qtwo_rating"] = qtwo_rating

        if 0 <= int(qtwo_rating) <= 6:
            qtwo_reason_question = "What made you unhappy?"
        elif 7 <= int(qtwo_rating) <= 8:
            qtwo_reason_question = "What can we improve?"
        else:
            qtwo_reason_question = "What made you happy?"

        return {
            "screen": self.QTWO_REASON,
            "data": {
                "qtwo_rating": f"Selected rate is {qtwo_rating}",
                "qtwo_reason_question": qtwo_reason_question,
                "qtwo_reason_mapping": mapping_to_repr(QTWO_REASON_MAPPING),
            },
        }

    def qtwo_reason_handler(self, request, *args, **kwargs):
        qtwo_reasons = request.decrypted_body.get("data", {}).get("qtwo_reasons")
        self.slots["slot_qtwo_reasons"] = qtwo_reasons
        self.slots["slot_qtwo_reasons_display"] = qtwo_reasons

        return {"screen": self.QTWO_REMARKS, "data": {}}

    def qtwo_remarks_handler(self, request, *args, **kwargs):
        qtwo_remarks = request.decrypted_body.get("data", {}).get("qtwo_remarks_form")
        self.slots["slot_qtwo_remarks"] = qtwo_remarks
        self.slots["slot_qtwo_remarks_display"] = qtwo_remarks
        return self.end_form_response({}, request)
