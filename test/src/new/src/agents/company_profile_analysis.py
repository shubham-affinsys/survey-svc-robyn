import json
import logging
from typing import TypedDict, List, Dict, Any

from langgraph.graph import StateGraph, END
from openai import OpenAI

logger = logging.getLogger(__name__)
client = OpenAI()

# ------------------------------------------------------------------
# Graph State
# ------------------------------------------------------------------

class GraphState(TypedDict):
    user_query: str
    profiles: List[Dict[str, Any]]
    filtered_companies: List[Dict[str, Any]]
    selected_company: Dict[str, Any]
    company_analysis: Dict[str, Any]


# ------------------------------------------------------------------
# Node 1: Fetch profiles from Profile Service
# ------------------------------------------------------------------
def fetch_company_profiles(state: GraphState) -> GraphState:
    """
    🔁 Replace this stub with real profile service call
    """

    # Example response shape (keep close to your real service)
    profiles = [
        {
            "company_name": "ABC Manufacturing Pvt Ltd",
            "industry": "Manufacturing",
            "financial_information": {
                "revenue_and_turnover": {
                    "total_revenue": 120000000
                }
            },
            "product_holdings": {
                "lending": [
                    {"outstanding_balance": 30000000}
                ]
            }
        },
        {
            "company_name": "XYZ Logistics LLP",
            "industry": "Logistics",
            "financial_information": {
                "revenue_and_turnover": {
                    "total_revenue": 60000000
                }
            },
            "product_holdings": {
                "lending": [
                    {"outstanding_balance": 50000000}
                ]
            }
        }
    ]

    state["profiles"] = profiles
    return state


# ------------------------------------------------------------------
# Node 2: Filter companies using user query
# ------------------------------------------------------------------
def filter_companies(state: GraphState) -> GraphState:
    prompt = f"""
You are a banking domain expert.

User query:
{state["user_query"]}

Given the following company profiles, return ONLY the companies
that best match the user query.

Profiles:
{json.dumps(state["profiles"])}

Rules:
- Match by industry, business size, risk preference if implied
- Return a JSON array of company objects
- If nothing matches, return an empty array

Return ONLY minified JSON.
"""

    response = client.responses.create(
        model="gpt-4.1",
        temperature=0,
        input=[
            {"role": "system", "content": "You are a corporate banking analyst."},
            {"role": "user", "content": prompt},
        ],
    )

    state["filtered_companies"] = json.loads(response.output_text)
    return state


# ------------------------------------------------------------------
# Node 3: Select a company
# ------------------------------------------------------------------
def select_company(state: GraphState) -> GraphState:
    if not state["filtered_companies"]:
        raise ValueError("No matching companies found")

    # Simple strategy: pick best match
    state["selected_company"] = state["filtered_companies"][0]
    return state


# ------------------------------------------------------------------
# Node 4: Credit analysis (your logic)
# ------------------------------------------------------------------
def analyze_company(state: GraphState) -> GraphState:
    profile = state["selected_company"]

    prompt = f"""
You are a senior corporate banking credit analyst.

Analyse the corporate profile and compute:

1. Business Pros
2. Business Cons
3. Total Outstanding Lending Debt
4. Total Revenue
5. DSR Ratio = Total Debt / Total Revenue
6. DSR Score (0–100)

Debt source:
product_holdings.lending[].outstanding_balance

Revenue source:
financial_information.revenue_and_turnover.total_revenue

Output MUST be a valid minified JSON object with EXACTLY:
{{
"pros": [],
"cons": [],
"total_debt": number,
"total_revenue": number,
"dsr_ratio": number,
"dsr_score_0_100": number,
"reasoning": "short explanation"
}}

Corporate Profile:
{json.dumps(profile)}
"""

    response = client.responses.create(
        model="gpt-4.1",
        temperature=0,
        input=[
            {"role": "system", "content": "Expert commercial credit analyst"},
            {"role": "user", "content": prompt},
        ],
    )

    state["company_analysis"] = json.loads(response.output_text)
    return state


# ------------------------------------------------------------------
# Build LangGraph
# ------------------------------------------------------------------
def build_graph():
    graph = StateGraph(GraphState)

    graph.add_node("fetch_profiles", fetch_company_profiles)
    graph.add_node("filter_companies", filter_companies)
    graph.add_node("select_company", select_company)
    graph.add_node("analyze_company", analyze_company)

    graph.set_entry_point("fetch_profiles")

    graph.add_edge("fetch_profiles", "filter_companies")
    graph.add_edge("filter_companies", "select_company")
    graph.add_edge("select_company", "analyze_company")
    graph.add_edge("analyze_company", END)

    return graph.compile()


# ------------------------------------------------------------------
# Example usage (Agent call)
# ------------------------------------------------------------------
if __name__ == "__main__":
    app = build_graph()

    result = app.invoke(
        {
            "user_query": "Manufacturing companies with strong revenue and low debt"
        }
    )

    print(json.dumps(result["company_analysis"], indent=2))