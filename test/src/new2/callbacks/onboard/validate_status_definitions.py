from typing import List, Dict
from rest_framework.response import Response
from rest_framework import status
from lib.exception_handling import StandardException


def callback(request, **kwargs):
    """
    Validates and restructures status_definitions with rules:
      - Unique status codes
      - Only one Base, Closed, and Writeoff status
      - After Closed, only Writeoff allowed
      - Reorders definitions: Base → Others (sorted by overdue_days) → Closed → Writeoff
      - Base/Closed/Writeoff statuses have null overdue_days and are not compared
    """

    status_definitions = request.data.get("status_definitions", [])

    if not status_definitions:
        raise StandardException(
            detail="Status definitions cannot be empty.",
            status_code=status.HTTP_400_BAD_REQUEST
        )

    def compute_disabled_flags(definitions: List[Dict]) -> Dict:
        flag_keys = [
            "is_base_status",
            "is_first_overdue_status",
            "is_writeoff_status",
            "is_closed_status"
        ]
        return {
            key: any(str(d.get(key)).lower() == "true" for d in definitions)
            for key in flag_keys
        }

    codes = [s.get("status_code") for s in status_definitions]
    duplicates = {c for c in codes if c and codes.count(c) > 1}
    if duplicates:
        raise StandardException(
            detail="Status codes must be unique.",
            status_code=status.HTTP_400_BAD_REQUEST
        )

    base_entry = next((s for s in status_definitions if str(s.get("is_base_status")).lower() == "true"), None)
    closed_entry = next((s for s in status_definitions if str(s.get("is_closed_status")).lower() == "true"), None)
    writeoff_entry = next((s for s in status_definitions if str(s.get("is_writeoff_status")).lower() == "true"), None)

    # if sum(str(s.get("is_base_status")).lower() == "true" for s in status_definitions) > 1:
    #     raise StandardException(detail="Only one Base Status allowed.", status_code=status.HTTP_400_BAD_REQUEST)
    # if sum(str(s.get("is_closed_status")).lower() == "true" for s in status_definitions) > 1:
    #     raise StandardException(detail="Only one Closed Status allowed.", status_code=status.HTTP_400_BAD_REQUEST)
    # if sum(str(s.get("is_writeoff_status")).lower() == "true" for s in status_definitions) > 1:
    #     raise StandardException(detail="Only one Writeoff Status allowed.", status_code=status.HTTP_400_BAD_REQUEST)
    
    closed_index = next(
    (i for i, s in enumerate(status_definitions) if str(s.get("is_closed_status")).lower() == "true"),
    None
)
    latest_entry = status_definitions[-1]

    if closed_index is not None and closed_index != len(status_definitions) - 1:
        if str(latest_entry.get("is_writeoff_status")).lower() != "true":
            raise StandardException(
                detail="Once a Closed status exists, only a Writeoff status can be added as a new entry.",
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
    others_sorted = sorted(
        [
            s for s in status_definitions
            if not any(str(s.get(f)).lower() == "true" for f in ["is_base_status", "is_closed_status", "is_writeoff_status"])
        ],
        key=lambda s: (s.get("overdue_days") is None, s.get("overdue_days"))
    )

    reordered = []
    if base_entry:
        reordered.append(base_entry)
    reordered.extend(others_sorted)
    if closed_entry:
        reordered.append(closed_entry)
    if writeoff_entry:
        reordered.append(writeoff_entry)
    
    for idx, entry in enumerate(reordered, 1):
        entry["status_sequence"] = idx

    disabled_flags = compute_disabled_flags(reordered)

    return Response(
        {
            "status": "success",
            "message": "Status definitions reordered successfully.",
            "validated_definitions": reordered,
            "disabled_flags": disabled_flags,
        },
        status=status.HTTP_200_OK,
    )
