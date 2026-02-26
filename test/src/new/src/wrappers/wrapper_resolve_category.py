#wrapper
from core.utils import wrappers
import logging
import json
from typing import Dict, Any
import logging
from metadata.client import get_journey_conf
logger = logging.getLogger(__name__)
import sys
PATH = "client_metadata/mashreqdemo/src/packages"
if PATH not in sys.path:
    sys.path.append(PATH)
    
try:
    api_key = get_journey_conf("mashreqdemo", "OPENAPI_KEY")
    import openai
    client = openai.OpenAI(api_key=api_key)
except Exception as e:
    logger.error(f"Error while loading open ai :{str(e)}")

import requests

def llm_ticket_decision(
        ticket: Dict[str, Any]
) -> Dict[str, Any]:
    prompt = f"""
    You are a senior banking complaints and dispute resolution expert.

    Task:
    Determine whether the complaint can be auto-resolved or must be handled by a human agent.

    Decision Principles:
    - Low-value, low-risk disputes may be auto-resolved
    - High-value, complex, or risk-indicative disputes must be routed to an agent
    - Apply prudent banking judgment

    Ticket Details (JSON):
    {json.dumps(ticket, indent=2)}

    Return output STRICTLY in the following JSON format:
    {{
      "route": "llm_agent | agent",
      "auto_resolved": true | false,
      "decision_reason": ""
    }}

    Rules:
    - Do NOT mention AI, automation, or models
    - Use concise, regulator-ready language
    - Return valid JSON only
    """

    response = client.responses.create(
        model="gpt-4.1",
        input=[
            {
                "role": "system",
                "content": "You are an expert in banking complaint handling and dispute resolution."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.1
    )

    content = response.output_text
    logger.debug(f"llm_ticket_decision response content :{content}")
    return json.loads(content)


def llm_resolution_note(
        ticket: Dict[str, Any],
        decision: Dict[str, Any]
) -> Dict[str, str]:
    prompt = f"""
    You are generating a formal resolution note for a banking complaint.

    Ticket Details:
    {json.dumps(ticket, indent=2)}

    Decision Outcome:
    {json.dumps(decision, indent=2)}

    Instructions:
    - Formal, regulator-ready tone
    - Clearly justify the outcome
    - Do NOT mention AI, LLMs, or automation
    - Do NOT include metadata or headings

    Decision Principles:
    - Low-value, low-risk disputes may be auto-resolved
    - Apply prudent banking judgment

    Return output STRICTLY in the following JSON format:
    {{
      "note": ""
    }}
    """

    response = client.responses.create(
        model="gpt-4.1",
        input=[
            {
                "role": "system",
                "content": "You are a banking operations and compliance documentation expert."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.1
    )

    content = response.output_text
    logger.debug(f"llm_resolution_note response content :{content}")
    return json.loads(content)
 

class Wrapper(wrappers.BaseWrapper):
  async def __call__(self, *args, **kwargs):
    logger.debug("Inside wrapper reolve category..")

    response = self.call_api(api_name="API_INT_complaint_category")
    logger.debug(f"API_INT_complaint_category response :{response.text}")

    slot_complaint_categories = response.json()
    
    slot_llm_cat_input = [
      {
        "category": cat.get("category_name"),
        "description": cat.get("description")
      }
      for cat in slot_complaint_categories
    ]
    
    self.slots["slot_llm_clasify_req_body"] = {
        "summary": self.slots.get("slot_ticket_summary"),
        "description": self.slots.get("slot_ticket_desc"),
        "category_list": slot_llm_cat_input
    }
    
    res = self.call_api(api_name="API_llm_classify")
    response_category = res.json()[0]
    
    print("-"*100)
    print("Response from API_llm_classify:")
    print(response_category)
    print("-"*100)
    
    ticket_decision = llm_ticket_decision(ticket={
      "ticket_category":response_category,
      "ticket_summary": self.slots.get("slot_ticket_summary"),
      "ticket_description": self.slots.get("slot_ticket_desc"),
    })
    
    print("-"*100)
    print("Ticket Decision:")
    print(ticket_decision)
    print("-"*100)
    
    resolution_note = None
    
    if ticket_decision.get("auto_resolved"):
        
        resolution_note = llm_resolution_note(
        ticket={
            "ticket_category":response_category,
            "ticket_summary": self.slots.get("slot_ticket_summary"),
            "ticket_description": self.slots.get("slot_ticket_desc"),
        },
        decision=ticket_decision
        )
        
        print("-"*100)
        print("Resolution Note:")
        print(resolution_note)
        print("-"*100)

        
        
    
    cat_id = None
    for cat in slot_complaint_categories:
        if cat.get("category_name") == response_category:
            cat_id = cat.get("id")
            break
        
    logger.debug(f"Final category id to return :{cat_id}")
    self.slots["slot_parent_category_id"] = cat_id 
    
    res = self.call_api(api_name="API_INT_create_user")
    logger.debug(f"API_INT_create_user response :{res.text}")
    user_id = res.json().get("user_id")
    self.slots["slot_user_id"] = user_id
    
    
    self.slots["slot_summary"] = self.slots.get("slot_ticket_summary")
    self.slots["slot_desc"] = self.slots.get("slot_ticket_desc")
    
    self.slots["slot_assignee"] = 64 if ticket_decision.get("auto_resolved") else None 
    print("-"*100)
    print("Assignee ID:")
    print(self.slots["slot_assignee"])
    print("-"*100)  
    
    res = self.call_api(api_name="API_INT_ticket_creation")
    logger.debug(f"API_INT_ticket_creation response :{res.text}")
    ticket_craeted_data = res.json()
    self.slots["slot_ticket_id"] = ticket_craeted_data.get("srn")
    
    if ticket_decision.get("auto_resolved"):
        url = "http://bud-core-complaints-svc-svc:8508/complaint/ticketcomment/llm-comment/"
        
        headers = {
            "Content-Type": "application/json",
            "Cookie":f"tenant={self.slots.get('tenant')}"           
        }
                
        data = {
            "comment": f"{resolution_note.get('note')}",
            "tenant": self.slots.get('tenant'),
            "user": "mbU11F2ENf9t3fzFLODHPA",
            "ticket": ticket_craeted_data.get("id"),
        }
        logger.debug("Creating ticket comment for llm agent resolution...")
        logger.debug(f"Data being sent: {data}")

        response = requests.post(url, json=data, headers=headers,timeout=30)
        print("-"*100)
        print("Ticket Comment Creation Response:")
        print(response.status_code)
        print(response.text)
        
        
        url = "http://bud-core-complaints-svc-svc:8508/complaint/ticketcomment/"
        
        headers = {
            "Cookie":f"tenant={self.slots.get('tenant')}"    ,
               "Bb-User-Id": "mbU11F2ENf9t3fzFLODHPA"       
        }
                
        data =  {
            "comment": "Ticket has been resolved ",
            "user": "mbU11F2ENf9t3fzFLODHPA",
            "is_system_generated": False,
            "is_public": True,
            "ticket": ticket_craeted_data.get("id"),
        }
        
       
        logger.debug("Creating ticket comment for llm agent resolution...")
        logger.debug(f"Data being sent: {data}")

        response = requests.post(url, data=data,files={}, headers=headers,timeout=30)
        print("-"*100)
        print("Ticket Comment Creation Response:")
        print(response.status_code)
        print(response.text)
        
        
        
        url = f"http://bud-core-complaints-svc-svc:8508/complaint/ticket/{ticket_craeted_data.get('id')}/"

        payload = {
            "status": "RESOLVED",
            "substatus": "",
            "assignee":  "mbU11F2ENf9t3fzFLODHPA"
        }

        headers = {
            "Content-Type": "application/json",
            "Bb-User-Id": "mbU11F2ENf9t3fzFLODHPA",
            "Cookie":f"tenant={self.slots.get('tenant')}"           
        }

        response = requests.patch(url, json=payload, headers=headers,timeout=30)
        print("-"*100)
        print("Ticket Resolution Response for llm agent:")
        print(response.status_code)
        print(response.text)