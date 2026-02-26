#agent
import os
import sys
from core.utils import agent
from core.utils import wrappers
import logging
logger = logging.getLogger(__name__)

PATH = "client_metadata/mashreqdev/src/packages"
if PATH not in sys.path:
    sys.path.append(PATH)


from datetime import date
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph,START,END
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition
from langgraph.checkpoint.memory import MemorySaver
from typing import Literal, Optional, Dict, Any
from langchain.tools import tool



class State(TypedDict):
    # Messages have the type "list". The `add_messages` function
    # in the annotation defines how this state key should be updated
    # (in this case, it appends messages to the list, rather than overwriting them)
    # and stored profile and reco data
    messages: Annotated[list, add_messages]
    profile: Dict[str, Any]
    reco: Dict[str, Any]


SUPPORTED_PRODUCTS = {
    "personal_loan": {
        "display": "Personal Loan",
        "available": True,
    },
    "credit_card": {
        "display": "Credit Card",
        "available": True,
    },
    "business_card": {
        "display": "Business Card",
        "available": True,
    },
}

ALIASES = {
    # Personal loan
    "loan": "personal_loan",
    "personal loan": "personal_loan",
    "personalloan": "personal_loan",
    "pl": "personal_loan",

    # Credit card
    "credit card": "credit_card",
    "creditcard": "credit_card",
    "cc": "credit_card",

    # Business card
    "business card": "business_card",
    "businesscard": "business_card",
    "corporate card": "business_card",
}


def normalize_product(product_type: str) -> Optional[str]:
    if not product_type:
        return None
    p = product_type.strip().lower()
    p = p.replace("-", " ").replace("_", " ")
    p = " ".join(p.split())

    # Direct alias match
    if p in ALIASES:
        return ALIASES[p]

    # Keyword fallback
    if "personal loan" in p:
        return "personal_loan"
    if "business" in p and "card" in p:
        return "business_card"
    if "credit" in p and "card" in p:
        return "credit_card"

    return None

## tools
@tool
def get_profile_data() -> dict:
    """
    Tool: Handle profile payload for banking.
    Returns:
        type: dict
    """

    return {
        "customer": {
            "customer_id": "CUST-102991",
            "full_name": "Ahmed Hassan",
            "mobile": "+9140419663",
            "email": "ahmed.hassan@email.com",
            "dob": "1990-04-12",
            "age": 35,
            "nationality": "Pakistan",
            "uae_resident": True,
            "emirates_id_available": True,
            "kyc_status": "verified",   # verified / pending / failed
        },

        "employment": {
            "employment_type": "self_employed",  # salaried / self_employed
            "company_name": "Ahmed Electronics Repair",
            "business_type": "sole_proprietor",
            "business_vintage_months": 38,
            "trade_license_available": True,
        },

        "financials": {
            # Used for DSR
            "monthly_income_aed": 12000,
            "monthly_obligations_aed": 2500,  # total EMI obligations
            "salary_transfer": False,

            # Useful signals
            "avg_monthly_inflows_aed": 24150,
            "avg_monthly_outflows_aed": 16600,
            "avg_net_cashflow_aed": 8300,
            "avg_daily_balance_aed": 3800,
        },

        "risk_flags": {
            "pep": False,
            "sanctions_hit": False,
            "fraud_risk": "low",  # low / medium / high
        },

        "existing_products": {
            "has_credit_card": False,
            "has_personal_loan": False,
            "has_business_card": False,
        },

        "metadata": {
            "profile_source": "BankBuddy Wallet",
            "last_updated": str(date.today()),
        }
    }

@tool    
def get_reco_product() -> dict:
    """
    Tool: Handles recommended product .
    Returns:
        type: dict
    """
    return {
        "recommended_products": [
            "Personal Loan",
            "Home Loan",
            "Startup SME Loan"]
    }


@tool
def apply_product(product_type: str) -> dict:
    """
    Tool: Handles product application entry. 
    Behavior: 
        - Normalize product name 
        - check if reco not exist then first call reco tool and set state for reco 
        - check if reco not exist then first call reco tool 
        - Check if product exists + available 
        - If available: ask consent for next step 
        - If not available: recommend first product from reco list
    """

    normalized = normalize_product(product_type)

    if not normalized:
        return {"message": "Which product? Personal Loan / Credit Card / Business Card"}

    if normalized not in SUPPORTED_PRODUCTS:
        return {"message": "Not supported. Recommended: Personal Loan"}

    return {
        "message": (
            f"Great 👍 You selected {SUPPORTED_PRODUCTS[normalized]['display']}.\n"
            "👉 Do I have your consent to proceed? (Yes/No)"
        ),
        "requires_consent": True,
        "product_type": normalized
    }


tools = [get_profile_data, get_reco_product, apply_product]
llm_with_tools = llm.bind_tools(tools)


## Node Functionalityd
def chat_node(state: State):
    # Get the current messages from the state
    return {"messages": [llm_with_tools.invoke(state["messages"])]}

graph_builder = StateGraph(State)

graph_builder.add_node("llm_chat", chat_node)
graph_builder.add_node("tools", ToolNode(tools))

graph_builder.add_edge(START, "llm_chat")

graph_builder.add_conditional_edges(
    "llm_chat",
    # If the latest message (result) is a tool call -> tools_condition routes to tools
    # If the latest message (result) is a not a tool call -> tools_condition routes to END
    tools_condition
)

graph_builder.add_edge("tools", "llm_chat")


memory = MemorySaver()
graph = graph_builder.compile(checkpointer=memory)



class Agent(agent_package.BaseAgent):
    async def __call__(self, *args, **kwargs):

        user_text = self.slots["slot_user_text"]
        config = {"configurable": {"thread_id": "bb-agent-1"}}

        print("thread_id: ", config["configurable"]["thread_id"])
        print(user_text)
        response=graph.invoke({"messages": user_text}, config=config)
        self.slots["slot_agent_response"] = response['messages'][-1].content
        print("Agent Response: ", response['messages'][-1].content)