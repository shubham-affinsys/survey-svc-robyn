import logging
import json
from rest_framework import status
from rest_framework.response import Response
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
from datetime import datetime



def callback(request, **kwargs):
    logger.debug("Inside callback populate_derived_fields...")

    transform_type = request.data.get("transform_type")
    data = request.data.get("data")

    if not transform_type or not data:
        return Response({"error":"transform_type and data is required"},400)

    def transform_agents(agents):
        modified_agents=[]
        for agent in agents:
            modified_agents.append(
                {
                    "agent_pid":agent.get("value"),
                    "agent_name":agent.get("label")
                }
            )
        return modified_agents

    def transform_goals(goals):
        today = datetime.now()
        transformed = []

        for g in goals:
            start = datetime.fromisoformat(g["period_start"])
            end = datetime.fromisoformat(g["period_end"])
            days_remaining = max((end - today).days, 0)

            total_duration = (end - start).total_seconds()
            elapsed = (today - start).total_seconds()
            time_progress = min(max(int((elapsed / total_duration) * 100), 0), 100)


            new_entry = g.copy()
            new_entry.update({
                "days_remaining": days_remaining,
                "time_progress_percent": time_progress,
                "active": g.get("goal_stage") == "Active"
            })

            transformed.append(new_entry)

        return transformed

    result=[]

    if transform_type=="goals":
        result = transform_goals(data)

    if transform_type=="agents":
        result = transform_agents(data)

    return Response(data=result,status=200)