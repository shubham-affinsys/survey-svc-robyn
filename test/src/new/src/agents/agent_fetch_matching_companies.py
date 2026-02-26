"""
Corporate Banking Agentic Workflow using LangGraph.

This module defines an orchestration agent that:
1. Fetches corporate company profiles.
2. Retrieves cohort profile information for a specific corporate RMN.
3. Uses an LLM-based decision node to process user queries after required
   slots are populated.

The workflow uses LangGraph state transitions and LangChain tools to
handle API calls and maintain conversational state.
"""

import asyncio
import requests
from typing import TypedDict, Dict, Any, List, Optional
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END

TENANT = "mashreqdev"


class AgentState(TypedDict, total=False):
    """
    Typed dictionary representing the state maintained across the agent workflow.

    Attributes:
        slot_rmn: Corporate RMN identifier used to fetch profile information.
        slot_profile_feteched: Flag indicating whether cohort profile is fetched.
        slot_user_profile: Structured corporate cohort profile data.
        slot_fetched_companies_profiles: Raw list of corporate profiles fetched from API.
        slot_companies_list: Simplified list of companies for UI/payload usage.
        messages: Conversation history including HumanMessage and AIMessage objects.
    """
    slot_rmn: str
    slot_profile_feteched: str
    slot_user_profile: Dict[str, Any]
    slot_fetched_companies_profiles: List[Dict[str, Any]]
    slot_companies_list: List[Dict[str, Any]]
    messages: List


def company_story(simple_attributes: Dict[str, Any], reco_response: Dict[str, Any]) -> Dict[str, Any]:
    """
    Constructs a structured corporate story object combining user attributes
    and recommendation response data.

    Args:
        simple_attributes: Basic corporate profile attributes retrieved from profile service.
        reco_response: Recommendation engine response containing products, cohort description, and tags.

    Returns:
        A dictionary containing structured corporate user data including products,
        cohort description, and tags.
    """
    return {
        "user_data": {
            "user_info": simple_attributes,
            "Products": reco_response.get("products", []),
        },
        "cohort_desc": reco_response.get("cohort_desc", ""),
        "tags": reco_response.get("tags", []),
        "products": reco_response.get("products", []),
    }


@tool
def fetch_corporate_profiles() -> Dict[str, Any]:
    """
    Fetches corporate company profiles from the profile manager service.

    Returns:
        A dictionary containing:
            - slot_fetched_companies_profiles: Raw profile results from the API.
            - slot_companies_list: Simplified company payload list for UI or selection.
    """
    headers = {
        "Content-Type": "application/json",
        "Cookie": f"tenant={TENANT}"
    }

    profile_response = requests.get(
        "http://bud-core-profile-svc-svc:8511/profile/profile_manager/?provider=corporate_onboarding&no_pagination=True",
        headers=headers,
        timeout=120,
    )

    slot_companies_list = profile_response.json().get("results")

    comp_list = [
        {"type": "payload", "title": "Neon Capital", "payload": "Neon Capital"},
        {"type": "payload", "title": "Neon Retail", "payload": "Neon Capital"},
    ]

    return {
        "slot_fetched_companies_profiles": slot_companies_list,
        "slot_companies_list": comp_list,
    }


@tool
def fetch_corporate_cohort_profile(slot_rmn: str) -> Dict[str, Any]:
    """
    Retrieves cohort profile information and product recommendations
    for a corporate user based on RMN.

    Args:
        slot_rmn: Corporate RMN identifier.

    Returns:
        A dictionary containing:
            - slot_user_profile: Structured corporate cohort profile.
            - slot_profile_feteched: Status flag indicating whether profile data is fetched.
    """
    profile_payload = {
        "auth": {
            "user_id": slot_rmn,
            "provider": "corporate-onboarding",
        },
    }

    cookies = {"tenant": f"{TENANT}"}
    headers = {
        "Content-Type": "application/json",
        "customer-type": "corporate"
    }

    profile_response = requests.post(
        "http://bud-core-profile-svc-svc:8511/profile/profile_manager/retrieve/",
        cookies=cookies,
        headers=headers,
        json=profile_payload,
        timeout=120,
    )

    if profile_response.status_code != 200:
        return {
            "slot_user_profile": {
                "user_data": {"user_info": "", "Products": ""},
                "cohort_desc": "",
                "tags": "",
                "products": "",
            },
            "slot_profile_feteched": "yes",
        }

    profile_id = profile_response.json()["profile_id"]

    profile_response = requests.get(
        f"http://bud-core-profile-svc-svc:8511/profile/profile_attributes/retrieve/?profile_id={profile_id}",
        cookies=cookies,
        headers=headers,
        timeout=120,
    ).json()

    reco_payload = {
        "corporate_data": profile_response["simple_attributes"]
    }

    reco_response = requests.post(
        "http://bud-core-reco-svc-svc:8515/reco/corporate_reco/recommendation/",
        cookies=cookies,
        headers=headers,
        json=reco_payload,
        timeout=120,
    )

    if reco_response.status_code == 200:
        reco_response = reco_response.json()
    else:
        reco_response = {"tags": [], "products": [], "cohort_desc": ""}

    slot_user_profile = company_story(
        profile_response["simple_attributes"],
        reco_response
    )

    return {
        "slot_user_profile": slot_user_profile,
        "slot_profile_feteched": "yes",
    }


llm = ChatOpenAI(model="gpt-4.1", temperature=0)

SYSTEM_PROMPT = """
You are a corporate banking orchestration agent.
You decide when to call tools to fetch corporate profiles and cohort data.
You maintain slots in state and ensure data is fetched before answering.
Return only structured decisions.
"""


def agent_node(state: AgentState) -> Dict[str, Any]:
    """
    LLM decision node responsible for interpreting user messages
    and generating structured agent responses.

    Args:
        state: Current workflow state including conversation history.

    Returns:
        Updated state containing appended AI message.
    """
    messages = state.get("messages", [])

    response = llm.invoke(
        [
            {"role": "system", "content": SYSTEM_PROMPT},
            *messages,
        ]
    )

    messages.append(AIMessage(content=response.content))

    return {"messages": messages}


def fetch_profiles_node(state: AgentState) -> Dict[str, Any]:
    """
    Node responsible for invoking the corporate profiles tool
    and updating the state with fetched company profiles.

    Args:
        state: Current agent state.

    Returns:
        Updated slots with fetched corporate profile data.
    """
    result = fetch_corporate_profiles.invoke({})

    return {
        "slot_fetched_companies_profiles": result["slot_fetched_companies_profiles"],
        "slot_companies_list": result["slot_companies_list"],
    }


def fetch_cohort_node(state: AgentState) -> Dict[str, Any]:
    """
    Node responsible for invoking the corporate cohort profile tool
    using the RMN stored in state.

    Args:
        state: Current agent state containing slot_rmn.

    Returns:
        Updated slots with cohort profile data and fetch status.
    """
    result = fetch_corporate_cohort_profile.invoke(
        {"slot_rmn": state.get("slot_rmn")}
    )

    return {
        "slot_user_profile": result["slot_user_profile"],
        "slot_profile_feteched": result["slot_profile_feteched"],
    }


def router(state: AgentState) -> str:
    """
    Routing function determining the next node in the workflow.

    Logic:
        - Fetch company profiles if not already fetched.
        - Fetch cohort profile if not already retrieved.
        - Otherwise route to the LLM agent node.

    Args:
        state: Current agent workflow state.

    Returns:
        Name of the next node to execute.
    """
    if not state.get("slot_fetched_companies_profiles"):
        return "fetch_profiles"

    if state.get("slot_profile_feteched") != "yes":
        return "fetch_cohort"

    return "agent"


workflow = StateGraph(AgentState)
workflow.add_node("agent", agent_node)
workflow.add_node("fetch_profiles", fetch_profiles_node)
workflow.add_node("fetch_cohort", fetch_cohort_node)

workflow.set_conditional_entry_point(router)
workflow.add_edge("fetch_profiles", "fetch_cohort")
workflow.add_edge("fetch_cohort", "agent")
workflow.add_edge("agent", END)

app = workflow.compile()


async def run_agent(query: str, slot_rmn: str) -> Dict[str, Any]:
    """
    Entry point to execute the LangGraph corporate banking agent.

    Args:
        query: User input query.
        slot_rmn: Corporate RMN identifier used for profile retrieval.

    Returns:
        Final state after workflow execution including messages and slots.
    """
    state = {
        "slot_rmn": slot_rmn,
        "slot_profile_feteched": "no",
        "messages": [HumanMessage(content=query)],
    }

    result = await app.ainvoke(state)

    return result