import json
from reco.utils.cohort_utils import run_query


def run():
    query = json.loads(
        """{"service_query": null, "profile_query": "SELECT profile_id, profile_data->'company'->>'name' AS company_name, profile_data->'company'->'contact'->>'email' AS company_email, profile_data->'company'->>'type' AS industry_type, profile_data->'company'->>'segment' AS segment FROM profile_mashreqdemo.profile_attributes WHERE profile_data->'company'->>'type' ILIKE 'Agriculture' AND profile_data->'company'->>'segment' ILIKE 'Gold';"}"""
    )
    response = run_query(
        service_sql=query["service_query"], profile_sql=query["profile_query"]
    )
    return response