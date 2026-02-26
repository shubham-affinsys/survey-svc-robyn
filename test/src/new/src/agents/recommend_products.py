#agent
from core.utils import agent
import logging
logger = logging.getLogger(__name__)
class Agent(agent.BaseAgent):
  async def __call__(self, *args, **kwargs):
    #agent
    from core.utils import agent
    import logging
    logger = logging.getLogger(__name__)

    class Agent(agent.BaseAgent):
        async def __call__(self, *args, **kwargs):

            from langchain_openai import ChatOpenai
            from langchain_core.messages import SystemMessage, HumanMessage
            import json

            # Initialize LLM
            llm = ChatOpenAI(
                model="gpt-4.1",
                temperature=0.2,
                openai_api_key="YOUR_API_KEY"
            )


            profile = self.slots["slot_user_profile_raw"]
            recommendation = self.slots["slot_reco_response"]

            def generate_top3_product_message(profile: dict, recommendation: dict) -> str:
                """
                Generates a client-ready formal recommendation message
                explaining top 3 products based on dynamic profile + reco data.
                """

                system_prompt = """
            You are a senior corporate banking relationship manager.
            Your task is to generate a client-ready formal message recommending ONLY the top 3 products
            based on highest propensity_score.

            Rules:
            - Use company details from the profile to personalize reasoning
            - Explain ONLY why each product is beneficial to the client
            - No headings
            - No bullet points
            - Professional banking tone
            - Single concise paragraph
            - Do NOT mention internal scoring, cohorts, tags, or NBA
            """

                human_prompt = f"""
            PROFILE:
            {json.dumps(profile, indent=2)}

            RECOMMENDATIONS:
            {json.dumps(recommendation, indent=2)}

            Generate the final client message.
            """

                response = llm.invoke(
                    [
                        SystemMessage(content=system_prompt),
                        HumanMessage(content=human_prompt),
                    ]
                )

                return response.content


            # Example usage
            message = generate_top3_product_message(profile, recommendation)
            subtitle = message.strip()
    
    
            self.slots["slot_subtitle"] = f"""
            {subtitle}
        
            Do you want to proceed with applying for the product? You can type the product name to know more about the product or proceed with applying for a product directly.
            """
            self.slots["slot_quick_replies"] = [
                    {"title": "aply", "payload": "apply","type":"payload"},
                ]