from typing import List, Dict
from rest_framework.response import Response
from rest_framework import status
from lib.exception_handling import StandardException


def callback(request, **kwargs):
    """
    Handles deletion of a status entry by status_code.

    Expected payload:
    {
        "status_code": "OVD1",
        "status_definitions": [...]
    }

    Behavior:
      • Removes the matching status_code entry
      • Recomputes disabled_flags for mutually exclusive statuses
      • Returns updated status_definitions and disabled_flags
    """

    status_definitions = request.data.get("status_definitions", [])
    status_code = request.data.get("status_code")

    if not status_definitions:
        raise StandardException(
            detail="Status definitions cannot be empty.",
            status_code=status.HTTP_400_BAD_REQUEST
        )

    if not status_code:
        raise StandardException(
            detail="Status code must be provided for deletion.",
            status_code=status.HTTP_400_BAD_REQUEST
        )

    updated_definitions = [
        s for s in status_definitions if s.get("status_code") != status_code
    ]

    if len(updated_definitions) == len(status_definitions):
        raise StandardException(
            detail=f"Status code '{status_code}' not found.",
            status_code=status.HTTP_404_NOT_FOUND
        )

    def compute_disabled_flags(definitions: List[Dict]) -> List[Dict]:
        flag_keys = [
        "is_base_status",
        "is_first_overdue_status",
        "is_writeoff_status",
        "is_closed_status"
    ]

        result = {}
        for key in flag_keys:
            result[key] = any(d.get(key) == "True" for d in definitions)

        return result

    disabled_flags = compute_disabled_flags(updated_definitions)

    return Response(
        {
            "status": "success",
            "message": f"Status '{status_code}' deleted successfully.",
            "updated_definitions": updated_definitions,
            "disabled_flags": disabled_flags,
        },
        status=status.HTTP_200_OK,
    )
