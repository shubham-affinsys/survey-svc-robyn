import logging
logger = logging.getLogger(__name__)



def company_story(profile: dict, reco: dict) -> str:
    c = profile["company"]
 
    def format_directors(directors):
        return "".join(
            f"- {d['role']}: {d['name']} ({d['email']}, {d['phone']})\n"
            for d in directors
        )
 
    def format_ubo(ubo):
        return "".join(
            f"- {u['name']}, a {u['nationality']} national, holds {u['ownership_percent']}% ownership.\n"
            for u in ubo
        )
 
    def format_accounts(accounts):
        return "".join(
            f"- {acc['type']} account ({acc['currency']}) with avg monthly balance of {acc['avg_monthly_balance']} "
            f"(ID: {acc['account_id']})\n"
            for acc in accounts
        )
 
    def format_product_holdings(products):
        parts = []
        parts.extend(
            f"- {dep['type']} deposit of {dep['amount']} {dep['currency']}, maturing on {dep['maturity_date']}\n"
            for dep in products.get("deposits", [])
        )
        parts.extend(
            f"- {loan['type']} loan of {loan['amount']} {loan['currency']} (Outstanding: {loan['outstanding_balance']})\n"
            for loan in products.get("lending", [])
        )
        parts.extend(
            f"- Treasury: {tp['type']} worth {tp['amount']} ({tp.get('currency_pair', '')}) expiring {tp['expiry_date']}\n"
            for tp in products.get("treasury_products", [])
        )
        parts.extend(
            f"- Digital Banking: {db['type']}\n"
            for db in products.get("digital_banking", [])
        )
        if not products.get("trade_finance"):
            parts.append("- Trade Finance: None at present.\n")
        return "".join(parts)
 
    def format_associated_companies(assoc_companies):
        return "".join(
            f"- {assoc['name']} ({assoc['country']}) – {assoc['association']}\n"
            for assoc in assoc_companies
        )
 
    def format_financial_indicators(banking_activity):
        return "".join(
            f"- EBITDA Margin: {item['ebitda_margin_percent']}%\n"
            f"- Debt-to-Equity Ratio: {item['debt_to_equity_ratio']}\n"
            f"- Liquidity Ratio: {item['liquidity_ratio']}\n"
            f"- Payment Delinquency: {item['recent_payment_delinquency']}\n"
            for item in banking_activity
        )
 
    def format_counterparties(counterparties):
        return "".join(f"- {cp}\n" for cp in counterparties)
 
    def format_trade_activity(trade_activity):
        return "".join(
            f"- {trade['country']}: {trade['annual_value']}\n"
            for trade in trade_activity
        )
 
    def format_recommendations(reco):
        return "".join(
            f"- {product.get('product_name', 'N/A')}: {product.get('nba', 'N/A')}\n"
            for product in reco.get("products", [])
        )
 
    def format_transactional_data(txn_data):
        if not txn_data:
            return "No transactional data available.\n"
 
        parts = [
            f"- Total FX Transactions: {txn_data['total_fx_txns']}\n",
            f"- Total Hedging Transactions: {txn_data['total_hedging_txns']}\n",
            f"- Base Currency: {txn_data['base_currency']}\n",
            f"- Primary Currency: {txn_data['primary_currency']}\n",
            "- Top Currencies:\n",
        ]
        parts.extend(
            f"  • {c['currency']}: Exposure USD {c['exposure_usd']} ({c['pct']*100:.1f}%)\n"
            for c in txn_data.get("top_currencies", [])
        )
        parts.extend([
            f"- Average Transaction Size (USD): {txn_data['avg_txn_size_usd']}\n",
            f"- Median Transaction Size (USD): {txn_data['median_txn_size_usd']}\n",
            f"- Max Transaction Size (USD): {txn_data['max_txn_size_usd']}\n",
            f"- Open Exposure (USD): {txn_data['open_exposure_usd']}\n",
            f"- Hedged Exposure (USD): {txn_data['hedged_exposure_usd']}\n",
            f"- Hedge Ratio: {txn_data['hedge_ratio']}\n",
            f"- Average Tenor (days): {txn_data['avg_tenor_days']}\n",
            f"- Dominant Direction: {txn_data['dominant_direction']}\n",
            f"- Counterparty Concentration: {txn_data['counterparty_concentration']}\n",
            f"- Seasonality: {txn_data['seasonality']}\n",
            f"- Risk Appetite: {txn_data['risk_appetite']}\n",
            f"- Volatility Index: {txn_data['volatility_index']}\n",
            f"- FX Automation Suitability Score: {txn_data['fx_automation_suitability_score']}\n",
        ])
 
        # ✅ Add recommendation signals
        signals = txn_data.get("recommendation_signals", {})
        if signals:
            parts.append("\nRecommendation Signals:\n")
            for key, val in signals.items():
                parts.append(f"- {key.replace('_', ' ').title()}: {'Yes' if val else 'No'}\n")
 
        # ✅ Add hints
        hints = txn_data.get("hints", {})
        if hints:
            parts.append("\nHints:\n")
            for key, val in hints.items():
                parts.append(f"- {key.replace('_', ' ').title()}: {val}\n")
 
        return "".join(parts)
 
    group_parent_str = f", and its group parent is {c['group_parent']}" if c.get("group_parent") else ""
 
    story = f"""
Profile of {c['name']}
 
{c['name']}, incorporated on {c['date_of_incorporation']} in {c['country_of_registration']}, 
is a {c['ownership_type']} {c['type']} company operating under the industry code {c['industry_code']}. 
The company belongs to the {c['segment']} segment of its market{group_parent_str}.
 
The company maintains its registered, mailing, and trading address at 
{c['registered_address']['street']}, {c['registered_address']['city']}, {c['registered_address']['state']}, 
{c['registered_address']['country']}, {c['registered_address']['postal_code']}.  
It can be contacted via phone at {c['contact']['phone']} or email at {c['contact']['email']}.  
It operates under commercial license number {c['commercial_license_number']}, valid until {c['license_expiry_date']}, 
and is identified by its VAT number {c['vat_number']}.
 
### Leadership & Governance
{format_directors(profile.get("directors", []))}
 
In terms of ownership, the Ultimate Beneficial Owner (UBO) structure is as follows:
{format_ubo(profile.get("ubo", []))}
 
### Banking Relationship & Accounts
Since onboarding on {profile['date_of_onboarding']}, the company has maintained a strong relationship with its Relationship Manager, 
{profile['rm_details']['name']} ({profile['rm_details']['email']}, {profile['rm_details']['phone']}).
 
Accounts:
{format_accounts(profile.get("accounts", []))}
 
### Product Holdings
{format_product_holdings(profile.get("product_holdings", {}))}
 
### Associated Companies
{format_associated_companies(profile.get("associated_companies", []))}
 
### Financial Information
Net worth: {profile['financial_information']['revenue_and_turnover']['net_worth']}, 
Total revenue: {profile['financial_information']['revenue_and_turnover']['total_revenue']}.
 
Key indicators:
{format_financial_indicators(profile['financial_information'].get('banking_activity', []))}
 
### Risk & Compliance
KYC status: {profile['risk_and_compliance']['kyc_status']['status']} 
(valid until {profile['risk_and_compliance']['kyc_status']['expiry_date']}).  
Sanctions Screening: {profile['risk_and_compliance']['sanctions_screening']}.  
PEP Status: {"Positive" if profile['risk_and_compliance']['pep_status'] else "Negative"}.  
Credit Risk Rating: {profile['risk_and_compliance']['credit_risk_rating']}.  
Overdue Amounts: {profile['risk_and_compliance']['overdue_amounts']}.  
ESG Risk: {profile['risk_and_compliance']['esg_risk']}.  
 
### Transaction Insights
Average Monthly Transaction Value: {profile['transaction_insights']['avg_monthly_transaction_value']}.
 
Top counterparties:
{format_counterparties(profile['transaction_insights'].get('top_counterparties', []))}
 
International Trade:
{format_trade_activity(profile['transaction_insights'].get('international_trade_activity', []))}
 
### Transactional Data
{format_transactional_data(profile.get("transactional_data", {}))}
 
### Interaction History
Last meeting: {profile['interaction_history']['last_meeting_date']}.  
Last discussed products: {', '.join(profile['interaction_history']['last_discussed_products'])}.  
Open proposals: {', '.join(profile['interaction_history']['open_product_proposals'])}.  
NPS Score: {profile['interaction_history']['nps_score']}.  
 
### Documents
Credit Bureau Rating: {profile['documents']['general_documents']['credit_bureau_rating']}  
Trade License: {profile['documents']['general_documents']['public_trade_license_link']}  
ESG Report: {profile['documents']['general_documents']['public_esg_report_link']}  
 
---
 
**Summary:**  
{c['name']} has built a strong financial base and diversified product holdings.  
With international trade links, healthy compliance, and strong governance,  
the company stands as a reliable and growth-oriented enterprise in {c['country_of_registration']}.  
 
---
 
Recommended Solutions & Actions for the Company:  
{format_recommendations(reco)}
"""
    logger.debug(story)
    return story