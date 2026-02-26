import json
from reco.utils.cohort_utils import run_query


def run():
    query = json.loads(
        """{"service_query": null, "profile_query": "SELECT profile_id, profile_data->'company'->>'name' AS company_name, profile_data->'company'->'contact'->>'email' AS company_email, profile_data->'loans'->>'pre-approved' AS pre_approved_status FROM profile_mashreqdemo.profile_attributes WHERE (profile_data->'loans'->>'pre-approved')::BOOLEAN = TRUE;"}"""
    )
    response = run_query(
        service_sql=query["service_query"], profile_sql=query["profile_query"]
    )
    return response