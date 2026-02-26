import logging

logger = logging.getLogger(__name__)


def fetch_process_by_data(headers: dict, identity: dict, query_params, body) -> dict:
    return {
        "process_mode": "view",
        "process_id": "d3e5b294-4930-430e-ae11-07932c22a3a6",
        "process_name": "Manage Loan",
        "process_list": [
            {
                "id": "loan_summary",
                "title": "Loan Summary",
                "group": "loans",
                "disable": False
            },
            {
                "id": "Disbursements",
                "title": "Disbursements",
                "group": "loans",
                "disable": False
            },
            {
                "id": "collaterals",
                "title": "Collaterals",
                "group": "loans",
                "disable": False
            },
            {
                "id": "repayment_schedule",
                "title": "Repayment Schedule",
                "group": "loans",
                "disable": False
            },
            {
                "id": "manual_repayment",
                "title": "Manual Repayment",
                "group": "loans",
                "disable": False
            },
            {
                "id": "loan_closure",
                "title": "Loan Closure",
                "group": "loans",
                "disable": False
            },
            {
                "id": "rate_revision",
                "title": "Rate Revision",
                "group": "loans",
                "disable": False
            },
            {
                "id": "loan_reschedule",
                "title": "Loan Reschedule",
                "group": "loans",
                "disable": False
            },
            {
                "id": "loan_event",
                "title": "Loan Event",
                "group": "loans",
                "disable": False
            },
            {
                "id": "loan_accrual",
                "title": "Loan Accrual",
                "group": "loans",
                "disable": False
            },
            {
                "id": "risk_assess",
                "title": "Risk Assessment",
                "group": "loans",
                "disable": False
            },
            {
                "id": "guarantor",
                "title": "Guarantor",
                "group": "loans",
                "disable": False
            },
            {
                "id": "collections",
                "title": "Collections",
                "group": "loans",
                "disable": False
            },
        ],
        "process_type": "multiple"
    }

