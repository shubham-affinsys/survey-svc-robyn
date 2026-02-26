#agent
PATH = "client_metadata/llmagent/src/packages"
import sys
if PATH not in sys.path:
    sys.path.append(PATH)

from core.utils import agent
import logging
logger = logging.getLogger(__name__)

"""
LC Amendment Agent using LangGraph
Handles Letter of Credit amendment workflow.

Supported amendment types:
  1. Extend shipment date
  2. Increase / decrease amount
  3. Change beneficiary details
  4. Modify documents required

Execution model:
  - __call__ is invoked by the system on every trigger.
  - When the agent needs user input it calls self.ask_user_input(prompt),
    which stores the prompt in self.slots and returns immediately.
  - The system re-triggers __call__ when the user replies;
    the reply is available in self.slots["slot_user_input"].
  - All amendment state and message history are persisted in self.slots.
"""

import json
from typing import Annotated, TypedDict
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, ToolMessage, BaseMessage
from langchain_core.tools import tool
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

# ── Slot keys ────────────────────────────────────────────────────────────────
SLOT_AMEND_STATE    = "lc_amendment_state"
SLOT_MSG_HISTORY    = "lc_amendment_messages"
SLOT_AWAITING_INPUT = "lc_amendment_awaiting_input"
SLOT_USER_INPUT     = "slot_user_input"



# ── System prompt ─────────────────────────────────────────────────────────────
SYSTEM_MESSAGE = """You are Dubai Islamic Bank's virtual assistant helping customers raise amendment requests for their Letters of Credit (LC).

The user has already selected an LC. It has been fetched and is available in context via the get_lc_details tool.

Your workflow:
1. FETCH LC: Call get_lc_details immediately to load the current LC data.
2. PRESENT MENU: Show the user the 4 amendment options clearly:
   1️⃣ Extend shipment date
   2️⃣ Increase / decrease amount
   3️⃣ Change beneficiary details
   4️⃣ Modify documents required
3. COLLECT AMENDMENT: Based on user's choice, ask for the new value(s).
   - For shipment date: Ask for the new latest shipment date (format: YYYY-MM-DD).
   - For amount: Ask for the new amount (must be a positive number).
   - For beneficiary: Ask which field to update (name / address line1 / city / country) and the new value.
   - For documents: Ask whether to ADD or REMOVE a document type, and the details.
4. SAVE AMENDMENT: Call save_amendment with the field path and new value.
5. SHOW SUMMARY: Immediately after saving, call get_amendment_summary and present the old vs new values clearly.
6. CONFIRM: Ask the user to confirm the amendment request ("Please reply YES to confirm or NO to cancel").
7. RAISE REQUEST: If confirmed, call raise_amendment_request. If cancelled, call cancel_amendment.

Important rules:
- Always show the current value before asking for the new value.
- Be warm, professional, and concise.
- Validate inputs: dates must be in YYYY-MM-DD format and after the issue date; amounts must be positive numbers.
- NEVER ask the user if they want to make additional changes. Each session handles exactly one amendment.
- NEVER say that the LC has been updated, modified, or changed. The LC itself is NOT being updated — you are only raising an amendment request for review and approval. Always frame it as "a request has been raised" or "submitted for approval".
- Never skip the summary + confirmation step.
"""

# ── LangGraph state ───────────────────────────────────────────────────────────
class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


# ── Agent class ───────────────────────────────────────────────────────────────
class Agent(agent.BaseAgent):

    # ── Helpers: amendment state ──────────────────────────────────────────────
    def _get_amend_state(self) -> dict:
        raw = self.slots.get(SLOT_AMEND_STATE)
        if raw:
            return json.loads(raw) if isinstance(raw, str) else raw
        return {
            "lc_data": None,          # original LC snapshot
            "amendments": {},          # {field_path: {"old": ..., "new": ...}}
            "confirmed": False,
            "cancelled": False,
            "request_raised": False,
            "completed": False,
        }

    def _save_amend_state(self, state: dict):
        self.slots[SLOT_AMEND_STATE] = json.dumps(state)

    # ── Helpers: message history ──────────────────────────────────────────────
    def _get_messages(self) -> list[BaseMessage]:
        raw = self.slots.get(SLOT_MSG_HISTORY)
        if not raw:
            return []
        data = json.loads(raw) if isinstance(raw, str) else raw
        messages: list[BaseMessage] = []
        for m in data:
            role = m.get("role")
            content = m.get("content", "")
            additional = m.get("additional_kwargs", {})
            if role == "system":
                messages.append(SystemMessage(content=content))
            elif role == "human":
                messages.append(HumanMessage(content=content))
            elif role == "ai":
                msg = AIMessage(content=content, additional_kwargs=additional)
                if "tool_calls" in additional:
                    msg.tool_calls = additional["tool_calls"]
                messages.append(msg)
            elif role == "tool":
                messages.append(ToolMessage(
                    content=content,
                    tool_call_id=m.get("tool_call_id", ""),
                ))
        return messages

    def _save_messages(self, messages: list[BaseMessage]):
        serializable = []
        for m in messages:
            if isinstance(m, SystemMessage):
                serializable.append({"role": "system", "content": m.content})
            elif isinstance(m, HumanMessage):
                serializable.append({"role": "human", "content": m.content})
            elif isinstance(m, AIMessage):kjed jewdpiu
                entry = {"role": "ai", "content": m.content, "additional_kwargs": m.additional_kwargs}
                if hasattr(m, "tool_calls") and m.tool_calls:
                    entry["additional_kwargs"]["tool_calls"] = m.tool_calls
                serializable.append(entry)
            elif isinstance(m, ToolMessage):
                serializable.append({
                    "role": "tool",
                    "content": m.content,
                    "tool_call_id": m.tool_call_id,
                })
        self.slots[SLOT_MSG_HISTORY] = json.dumps(serializable)

    # ── ask_user_input ────────────────────────────────────────────────────────
    async def ask_user_input(self, prompt: str, response_metadata: dict):
        from ..utils.botengine_tools import ask_user_input
        self.slots[SLOT_AWAITING_INPUT] = "true"
        self.slots["slot_subtitle"] = prompt
        await self.dispatcher.utter_template("utter_state_question")
        self.log_agent_execution(prompt,response_metadata= response_metadata)
        
        ask_user_input()

    # ── Fetch LC data from profile slots ─────────────────────────────────────
    def _fetch_lc_data(self) -> dict | None:
        """
        Fetches the LC data from the user's profile using the selected LC number.
        Returns the lc_data dict or None if not found.
        """
        try:
            lc_number = self.slots.get("slot_lc_number")
            profile = self.slots.get("slot_profile")
            if isinstance(profile, str):
                profile = json.loads(profile)
            lc_data = profile["lc_details"][lc_number]["lc_data"]
            logger.info("_fetch_lc_data: LC data loaded for LC number: %s", lc_number)
            return lc_data
        except Exception as e:
            logger.error("_fetch_lc_data: Failed to fetch LC data - %s", str(e))
            return None

    # ── Deep get/set helpers for nested field paths ───────────────────────────
    @staticmethod
    def _deep_get(data: dict, path: str):
        """
        Get a value from a nested dict using dot-notation path.
        E.g., "shipment.latest_shipment_date"
        """
        keys = path.split(".")
        val = data
        for k in keys:
            if isinstance(val, dict) and k in val:
                val = val[k]
            else:
                return None
        return val

    @staticmethod
    def _deep_set(data: dict, path: str, value):
        """
        Set a value in a nested dict using dot-notation path.
        Creates intermediate dicts if needed.
        """
        keys = path.split(".")
        d = data
        for k in keys[:-1]:
            if k not in d or not isinstance(d[k], dict):
                d[k] = {}
            d = d[k]
        d[keys[-1]] = value

    # ── Build tools ───────────────────────────────────────────────────────────
    def _build_tools(self, amend_state: dict):
        agent_self = self  # capture reference

        @tool
        def get_lc_details() -> str:
            """Fetch and return the current LC data. Always call this first."""
            logger.info("TOOL[get_lc_details]: Fetching LC data")
            lc_data = agent_self._fetch_lc_data()
            if not lc_data:
                return "ERROR: Could not fetch LC data. Please ensure an LC is selected."
            amend_state["lc_data"] = lc_data
            return json.dumps({
                "lc_id": lc_data.get("lc_id"),
                "amount": lc_data.get("amount"),
                "currency": lc_data.get("currency"),
                "shipment": lc_data.get("shipment"),
                "beneficiary": lc_data.get("beneficiary"),
                "documents_required": lc_data.get("documents_required"),
                "issue_date": lc_data.get("issue_date"),
                "expiry_date": lc_data.get("expiry_date"),
            }, indent=2)

        @tool
        def save_amendment(field_path: str, new_value: str) -> str:
            """
            Save an amendment to a specific field.

            field_path must be one of:
              - "shipment.latest_shipment_date"   (new_value: YYYY-MM-DD string)
              - "amount"                           (new_value: numeric string, e.g. "65000.00")
              - "beneficiary.name"
              - "beneficiary.address.line1"
              - "beneficiary.address.city"
              - "beneficiary.address.country"
              - "documents_required.add"           (new_value: JSON string with type, copies, etc.)
              - "documents_required.remove"        (new_value: document type string to remove)

            new_value is always passed as a string; this tool handles type conversion.
            """
            logger.info("TOOL[save_amendment]: field_path=%s, new_value=%s", field_path, new_value)
            lc_data = amend_state.get("lc_data")
            if not lc_data:
                return "ERROR: LC data not loaded. Call get_lc_details first."

            # ── Documents: special list operations ───────────────────────────
            if field_path == "documents_required.add":
                try:
                    new_doc = json.loads(new_value)
                except json.JSONDecodeError:
                    return "ERROR: new_value for adding a document must be valid JSON. E.g. {\"type\": \"Insurance Certificate\", \"copies\": 2}"
                docs = lc_data.get("documents_required", [])
                doc_types = [d.get("type", "").lower() for d in docs]
                if new_doc.get("type", "").lower() in doc_types:
                    return f"Document type '{new_doc['type']}' already exists in the list."
                docs.append(new_doc)
                lc_data["documents_required"] = docs
                amend_state["amendments"][field_path] = {
                    "old": "Not present",
                    "new": new_doc
                }
                return f"Document '{new_doc.get('type')}' added to documents required."

            if field_path == "documents_required.remove":
                docs = lc_data.get("documents_required", [])
                target = new_value.strip().lower()
                original_len = len(docs)
                updated_docs = [d for d in docs if d.get("type", "").lower() != target]
                if len(updated_docs) == original_len:
                    return f"Document type '{new_value}' not found in the documents list."
                lc_data["documents_required"] = updated_docs
                amend_state["amendments"][field_path] = {
                    "old": new_value,
                    "new": "Removed"
                }
                return f"Document '{new_value}' removed from documents required."

            # ── Amount: convert to float ──────────────────────────────────────
            if field_path == "amount":
                try:
                    new_amount = float(new_value.replace(",", ""))
                    if new_amount <= 0:
                        return "ERROR: Amount must be a positive number."
                except ValueError:
                    return "ERROR: Invalid amount. Please provide a numeric value."
                old_value = agent_self._deep_get(lc_data, "amount")
                agent_self._deep_set(lc_data, "amount", new_amount)
                amend_state["amendments"]["amount"] = {"old": old_value, "new": new_amount}
                return f"Amount updated from {lc_data.get('currency', 'USD')} {old_value:,.2f} to {lc_data.get('currency', 'USD')} {new_amount:,.2f}."

            # ── Generic nested field ──────────────────────────────────────────
            allowed_paths = {
                "shipment.latest_shipment_date",
                "beneficiary.name",
                "beneficiary.address.line1",
                "beneficiary.address.city",
                "beneficiary.address.country",
            }
            if field_path not in allowed_paths:
                return f"ERROR: Unsupported field_path '{field_path}'. Allowed: {', '.join(sorted(allowed_paths))} or 'documents_required.add' / 'documents_required.remove'."

            old_value = agent_self._deep_get(lc_data, field_path)
            agent_self._deep_set(lc_data, field_path, new_value)
            amend_state["amendments"][field_path] = {"old": old_value, "new": new_value}
            logger.info("TOOL[save_amendment]: Updated %s: %s -> %s", field_path, old_value, new_value)
            return f"Field '{field_path}' updated from '{old_value}' to '{new_value}'."

        @tool
        def get_amendment_summary() -> str:
            """Return a formatted summary of all pending amendments (old vs new values)."""
            logger.info("TOOL[get_amendment_summary]: Building summary")
            amendments = amend_state.get("amendments", {})
            if not amendments:
                return "No amendments recorded yet."

            lc_id = amend_state.get("lc_data", {}).get("lc_id", "N/A")
            lines = [f"📋 *Amendment Summary for LC: {lc_id}*\n"]
            label_map = {
                "shipment.latest_shipment_date": "Latest Shipment Date",
                "amount": "LC Amount",
                "beneficiary.name": "Beneficiary Name",
                "beneficiary.address.line1": "Beneficiary Address Line 1",
                "beneficiary.address.city": "Beneficiary City",
                "beneficiary.address.country": "Beneficiary Country",
                "documents_required.add": "Document Added",
                "documents_required.remove": "Document Removed",
            }
            for idx, (field, change) in enumerate(amendments.items(), 1):
                label = label_map.get(field, field)
                old_val = change.get("old")
                new_val = change.get("new")
                if isinstance(new_val, dict):
                    new_val = json.dumps(new_val)
                lines.append(f"{idx}. *{label}*")
                lines.append(f"   • Old: {old_val}")
                lines.append(f"   • New: {new_val}")
            return "\n".join(lines)

        @tool
        def raise_amendment_request() -> str:
            """Raise the final amendment request after user confirmation."""
            logger.info("TOOL[raise_amendment_request]: Raising amendment request")
            amendments = amend_state.get("amendments", {})
            if not amendments:
                return "ERROR: No amendments to raise."
            amend_state["confirmed"] = True
            amend_state["request_raised"] = True
            amend_state["completed"] = True
            lc_id = amend_state.get("lc_data", {}).get("lc_id", "N/A")
            logger.info("TOOL[raise_amendment_request]: Request raised for LC %s with %d amendments",
                        lc_id, len(amendments))
            return (
                f"✅ Amendment request successfully raised for LC {lc_id}. "
                f"Your request has been submitted for review by the trade finance team. "
                f"You will be notified once it is approved."
            )

        @tool
        def cancel_amendment() -> str:
            """Cancel the amendment process when user does not confirm."""
            logger.info("TOOL[cancel_amendment]: User cancelled amendment")
            amend_state["cancelled"] = True
            amend_state["completed"] = True
            return "Amendment request cancelled. No request has been submitted."

        return [
            get_lc_details,
            save_amendment,
            get_amendment_summary,
            raise_amendment_request,
            cancel_amendment,
        ]

    # ── Build LangGraph workflow ──────────────────────────────────────────────
    def _build_graph(self, tools):
        llm_with_tools = llm.bind_tools(tools)

        def agent_node(state: AgentState):
            response = llm_with_tools.invoke(state["messages"])
            return {"messages": [response]}

        def should_continue(state: AgentState):
            last = state["messages"][-1]
            if hasattr(last, "tool_calls") and last.tool_calls:
                return "tools"
            return END

        workflow = StateGraph(AgentState)
        workflow.add_node("agent", agent_node)
        workflow.add_node("tools", ToolNode(tools))
        workflow.set_entry_point("agent")
        workflow.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
        workflow.add_edge("tools", "agent")
        return workflow.compile()

    # ── Main entry point ──────────────────────────────────────────────────────
    async def __call__(self, *args, **kwargs):
        logger.info("=" * 80)
        logger.info("LC Amendment Agent: __call__ invoked")

        # ── Load persisted state ──────────────────────────────────────────────
        amend_state = self._get_amend_state()
        messages    = self._get_messages()
        awaiting    = self.slots.get(SLOT_AWAITING_INPUT, "false")

        # ── Build tools / graph ───────────────────────────────────────────────
        tools = self._build_tools(amend_state)
        app   = self._build_graph(tools)

        # ── First invocation ──────────────────────────────────────────────────
        if not messages:
            logger.info("LC Amendment Agent: First invocation - starting conversation")
            messages = [SystemMessage(content=SYSTEM_MESSAGE)]
            messages.append(HumanMessage(
                content="I want to amend my Letter of Credit."
            ))
            result   = app.invoke({"messages": messages})
            messages = result["messages"]
            self._save_messages(messages)
            self._save_amend_state(amend_state)
            agent_reply = messages[-1].content
            
            await self.ask_user_input(agent_reply,result)
            logger.info("LC Amendment Agent: First invocation complete")
            return

        # ── Subsequent invocations ────────────────────────────────────────────
        if awaiting == "true":
            user_input = self.slots.get(SLOT_USER_INPUT, "").strip()
            if not user_input:
                logger.warning("LC Amendment Agent: Re-triggered but no user input - skipping")
                return

            logger.info("LC Amendment Agent: User input received: '%s'", user_input)
            self.slots[SLOT_AWAITING_INPUT] = "false"
            self.slots[SLOT_USER_INPUT]     = ""

            # Handle explicit exits before routing to LLM
            exit_commands = ("quit", "exit", "cancel")
            if user_input.lower() in exit_commands:
                logger.info("LC Amendment Agent: Exit command detected")
                self.slots[SLOT_AMEND_STATE] = ""
                self.slots[SLOT_MSG_HISTORY] = ""
                farewell = "The LC amendment process has been cancelled. Is there anything else I can help you with?"
                self.slots["slot_subtitle"] = farewell
                await self.dispatcher.utter_template("utter_state_question")
                return

            # Append user reply and run graph
            messages.append(HumanMessage(content=user_input))
            result   = app.invoke({"messages": messages})
            messages = result["messages"]

            # Persist state (tools may have mutated amend_state)
            self._save_messages(messages)
            self._save_amend_state(amend_state)

            agent_reply = messages[-1].content
            logger.info("LC Amendment Agent: Agent reply: '%s'", agent_reply[:120])

            # ── Process complete ──────────────────────────────────────────────
            if amend_state.get("completed"):
                logger.info("LC Amendment Agent: Process complete - request_raised=%s, cancelled=%s",
                            amend_state.get("request_raised"), amend_state.get("cancelled"))
                # Store final result for downstream use
                self.slots["lc_amendment_result"] = json.dumps({
                    "lc_id": amend_state.get("lc_data", {}).get("lc_id"),
                    "amendments": amend_state.get("amendments"),
                    "request_raised": amend_state.get("request_raised"),
                    "cancelled": amend_state.get("cancelled"),
                })
                # Clear state so agent can be re-used cleanly
                self.slots[SLOT_AMEND_STATE] = ""
                self.slots[SLOT_MSG_HISTORY] = ""
                self.slots["slot_subtitle"]  = agent_reply
                await self.dispatcher.utter_template("utter_state_question")
                return

            # ── Still in progress ─────────────────────────────────────────────
            self.log_agent_execution(agent_reply,response_metadata= result)
            await self.ask_user_input(agent_reply,result)

        logger.info("=" * 80)