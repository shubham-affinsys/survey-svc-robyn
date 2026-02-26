import json
from reco.utils.cohort_utils import run_query


def run():
    query = json.loads(
        """{"service_query": null, "profile_query": "SELECT profile_id, profile_data->'company'->>'name' AS company_name, profile_data->'company'->'contact'->>'email' AS company_email, COALESCE(profile_data->'loans'->>'pre-approved', 'false')::BOOLEAN AS pre_approved FROM profile_mashreqdemo.profile_attributes WHERE COALESCE(profile_data->'loans'->>'pre-approved', 'false')::BOOLEAN = true;"}"""
    )
    response = run_query(
        service_sql=query["service_query"], profile_sql=query["profile_query"]
    )
    return response