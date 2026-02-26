import json
from reco.utils.cohort_utils import run_query


def run():
    query = json.loads(
        """{"service_query": null, "profile_query": "SELECT profile_id, profile_data->'company'->>'name' AS company_name, profile_data->'company'->'contact'->>'email' AS company_email, (profile_data->'financial_information'->'revenue_and_turnover'->>'total_revenue')::FLOAT AS total_revenue, COALESCE((profile_data->'financial_information'->'banking_activity'->0->>'debt_to_equity_ratio')::FLOAT, 0) AS debt_to_equity_ratio, COALESCE((profile_data->'financial_information'->'banking_activity'->0->>'liquidity_ratio')::FLOAT, 0) AS liquidity_ratio, COALESCE((profile_data->'transaction_insights'->>'avg_monthly_transaction_value')::FLOAT, 0) AS avg_monthly_transaction_value FROM profile_mashreqdev.profile_attributes WHERE (profile_data->'financial_information'->'revenue_and_turnover'->>'total_revenue')::FLOAT BETWEEN 50000000 AND 1000000000000 AND COALESCE((profile_data->'financial_information'->'banking_activity'->0->>'debt_to_equity_ratio')::FLOAT, 0) BETWEEN 0.2 AND 3.0 AND COALESCE((profile_data->'financial_information'->'banking_activity'->0->>'liquidity_ratio')::FLOAT, 0) BETWEEN 0.8 AND 3.5 AND COALESCE((profile_data->'transaction_insights'->>'avg_monthly_transaction_value')::FLOAT, 0) BETWEEN 0.0 AND 1000000000000;"}"""
    )
    response = run_query(
        service_sql=query["service_query"], profile_sql=query["profile_query"]
    )
    return response