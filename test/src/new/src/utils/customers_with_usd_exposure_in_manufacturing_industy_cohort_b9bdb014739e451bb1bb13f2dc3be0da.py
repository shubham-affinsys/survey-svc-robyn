import json
from reco.utils.cohort_utils import run_query


def run():
    query = json.loads(
        """{"service_query": null, "profile_query": "SELECT profile_id, profile_data->'company'->>'name' AS company_name, profile_data->'company'->'contact'->>'email' AS company_email, profile_data->'company'->>'segment' AS segment, (profile_data->'financial_information'->'revenue_and_turnover'->>'total_revenue')::FLOAT AS total_revenue, (profile_data->'financial_information'->'banking_activity'->>'debt_to_equity_ratio')::FLOAT AS debt_to_equity_ratio, (profile_data->'financial_information'->'banking_activity'->>'liquidity_ratio')::FLOAT AS liquidity_ratio, profile_data->'risk_and_compliance'->>'credit_risk_rating' AS credit_risk_rating, profile_data->'transactional_data'->>'counterparty_concentration' AS counterparty_concentration FROM profile_mashreqdemo.profile_attributes WHERE profile_data->'company'->>'segment' ILIKE 'Large Corporate / Institutional' AND (profile_data->'financial_information'->'revenue_and_turnover'->>'total_revenue')::FLOAT > 500000000 AND (profile_data->'financial_information'->'banking_activity'->>'debt_to_equity_ratio')::FLOAT BETWEEN 1.0 AND 3.0 AND (profile_data->'financial_information'->'banking_activity'->>'liquidity_ratio')::FLOAT BETWEEN 0.8 AND 1.5 AND profile_data->'risk_and_compliance'->>'credit_risk_rating' ILIKE 'High' AND profile_data->'transactional_data'->>'counterparty_concentration' ILIKE 'High';"}"""
    )
    response = run_query(
        service_sql=query["service_query"], profile_sql=query["profile_query"]
    )
    return response