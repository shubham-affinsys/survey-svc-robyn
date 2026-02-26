from typing import TypedDict, Dict, Any, List, Optional
from langgraph.graph import StateGraph, END
from openai import OpenAI
from pydantic import BaseModel, ValidationError
from tenacity import retry, stop_after_attempt, wait_fixed
import requests
import logging
import json
import asyncio

logger = logging.getLogger(__name__)
client = OpenAI()

class CPState(TypedDict, total=False):
    """State container used across the LangGraph workflow for generating a Corporate Credit Proposal."""
    slot_cp_desc: str
    slot_company: str
    slot_fetched_companies_profiles: List[Dict]

    company_data: Dict
    risk_context: Dict
    cp_json: Dict
    reference_id: str
    policy_url: str
    errors: List[str]

class CPDocument(BaseModel):
    """Pydantic schema representing the expected structure of the generated Corporate Credit Proposal JSON."""
    Section1: Dict
    Section2: Dict
    Section3: Dict
    Section4: Dict
    Section5: Dict
    Section6: Dict
    Section7: Dict
    Section8: Dict


@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def fetch_company_profile(state: CPState):
    """Fetches company attributes from pre-fetched company profiles based on the selected company name."""
    comp_name = state["slot_company"]
    profiles = state["slot_fetched_companies_profiles"]

    for comp in profiles:
        if comp.get("user_name") == comp_name:
            state["company_data"] = comp.get("simple_attributes", {})
            return state

    state.setdefault("errors", []).append("Company profile missing")
    return state


async def enrichment_node(state: CPState):
    """Runs enrichment steps concurrently to populate company profile data and risk signals."""
    loop = asyncio.get_event_loop()

    await asyncio.gather(
        loop.run_in_executor(None, fetch_company_profile, state),
        loop.run_in_executor(None, fetch_risk_context, state),
    )

    return state


def guardrail_node(state: CPState):
    """Applies guardrails ensuring that minimum required company data exists before proceeding."""
    if not state.get("company_data"):
        state.setdefault("errors", []).append("No company data")

    return state


def generate_cp_node(state: CPState):
    """Generates the Corporate Credit Proposal JSON using the LLM based on user input, company context, and risk signals."""
    prompt = f"""
ROLE AND CONTEXT:
You are a Senior UAE Corporate Banking Credit Analyst preparing an internal Corporate Credit Proposal (CP).
The CP will be reviewed by credit risk teams, underwriting committees, and senior banking stakeholders.
Your analysis must reflect professional banking standards followed in UAE corporate lending.

OBJECTIVE:
Develop a comprehensive, structured, and risk-aware corporate credit Proposal based on the provided company
information, credit intent, and risk intelligence signals. The analysis must demonstrate sound credit judgment,
logical reasoning, and commercially realistic assumptions.

INPUT SECTION:
Company Name:
{state['slot_company']}

Credit Request / Business Requirement:
{state['slot_cp_desc']}

Company Profile Information:
{state['company_data']}

Risk Intelligence and Signals:
{state['risk_context']}

ANALYSIS EXPECTATIONS:
- Evaluate the business model, operational stability, and sector positioning.
- Interpret available company profile attributes without inventing unsupported data.
- Integrate risk signals such as bureau score and early warning indicators into credit reasoning.
- Maintain consistency across financial assumptions, operational risks, and strategic outlook.
- Apply internal corporate banking credit memo tone and structure.
- Avoid speculative regulatory claims or fabricated financial metrics.

STRUCTURE REQUIREMENTS:
Section1: Executive Summary
Provide a concise overview of the company, facility purpose, strategic rationale, and high-level credit assessment.

Section2: Business and Industry Overview
Describe industry landscape, company operations, business model strength, competitive positioning, and growth outlook.

Section3: Ownership and Governance
Summarize ownership structure, management credibility, governance practices, and operational oversight considerations.

Section4: Financial and Operational Assessment
Evaluate revenue profile, income stability, liquidity posture, operational resilience, and financial health indicators
based strictly on provided data.

Section5: Risk Assessment
Discuss sector risk, operational risk, credit bureau interpretation, early warning signals, concentration exposure,
and macroeconomic sensitivities.

Section6: Facility and Banking Evaluation
Analyze credit purpose, repayment capacity logic, facility structure suitability, and alignment with working capital
or financing needs.

Section7: Compliance and Policy Considerations
Highlight AML/KYC concerns, regulatory implications, internal policy sensitivities, and potential compliance exposures.

Section8: Final Credit Opinion and Recommendations
Provide balanced credit judgment including risk mitigants, monitoring requirements, and indicative approval stance.

OUTPUT FORMAT:
- Return STRICT JSON only.
- Include exactly eight top-level keys: Section1 through Section8.
- Each section must contain structured analytical content suitable for internal credit documentation.
- Do not include markdown, explanations, or any text outside JSON.
"""

    response = client.responses.create(
        model="gpt-4.1",
        temperature=0.2,
        input=prompt
    )

    text = response.output[0].content[0].text
    state["cp_json"] = json.loads(text)

    return state


def validate_json_node(state: CPState):
    """Validates the generated JSON structure against the CPDocument schema."""
    try:
        CPDocument(**state["cp_json"])
    except ValidationError as e:
        state.setdefault("errors", []).append(str(e))

    return state


@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def create_policy_node(state: CPState):
    """Creates a policy record through an external policy service using the generated CP JSON."""
    payload = {
        "policy_name": state["slot_company"],
        "policy_data": state["cp_json"],
        "source": "generated",
        "category": "cp",
        "is_new": True,
        "edited": False,
        "company_data": state["company_data"]
    }

    response = requests.post(
        url="http://bud-core-botengine-svc-svc:8503/bot/callback/mashreqdev/create_policy/",
        json=payload,
        headers={"Cookie": "tenant=mashreqdev"},
        timeout=30
    )

    state["reference_id"] = response.json().get("id")
    return state


def generate_pdf_node(state: CPState):
    """Downloads or generates a PDF version of the created policy using the reference identifier."""
    reference_id = state["reference_id"]

    response = requests.get(
        url="http://bud-core-botengine-svc-svc:8503/bot/callback/mashreqdev/download_policy/",
        params={"reference_id": reference_id},
        headers={"Cookie": "tenant=mashreqdev"},
        timeout=30
    )

    state["policy_url"] = response.json().get("url")
    return state


def audit_node(state: CPState):
    """Logs audit information including company name, generated policy reference, and any captured errors."""
    logger.info("AUDIT LOG")
    logger.info(json.dumps({
        "company": state.get("slot_company"),
        "policy_id": state.get("reference_id"),
        "errors": state.get("errors", [])
    }))

    return state


def error_router(state: CPState):
    """Routes execution flow to audit if errors exist; otherwise continues to CP generation."""
    if state.get("errors"):
        return "audit"
    return "generate_cp"


def build_cp_agent():
    """Builds and compiles the LangGraph workflow for Corporate Credit Proposal generation."""
    builder = StateGraph(CPState)

    builder.add_node("enrichment", enrichment_node)
    builder.add_node("guardrail", guardrail_node)
    builder.add_node("generate_cp", generate_cp_node)
    builder.add_node("validate_json", validate_json_node)
    builder.add_node("create_policy", create_policy_node)
    builder.add_node("generate_pdf", generate_pdf_node)
    builder.add_node("audit", audit_node)

    builder.set_entry_point("enrichment")

    builder.add_edge("enrichment", "guardrail")

    builder.add_conditional_edges(
        "guardrail",
        error_router,
        {
            "generate_cp": "generate_cp",
            "audit": "audit"
        }
    )

    builder.add_edge("generate_cp", "validate_json")
    builder.add_edge("validate_json", "create_policy")
    builder.add_edge("create_policy", "generate_pdf")
    builder.add_edge("generate_pdf", "audit")
    builder.add_edge("audit", END)

    return builder.compile()


agent = build_cp_agent()

result = agent.invoke({
    "slot_cp_desc": self.slots["slot_cp_desc"],
    "slot_company": self.slots["slot_company"],
    "slot_fetched_companies_profiles": self.slots["slot_fetched_companies_profiles"]
})