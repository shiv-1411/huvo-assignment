from google import genai
from google.genai import types

from app.config import settings
from app.prompts.system_prompt import SYSTEM_PROMPT


class AgentService:
    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY is not set."
            )

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    def generate_response(
        self,
        user_message: str,
        conversation_context: str = "",
        lead_context: str = "",
        operation_context: str = "",
    ) -> str:

        context = f"""
CONVERSATION HISTORY:
{conversation_context}

STRUCTURED LEAD MEMORY:
{lead_context}

SYSTEM / OPERATION RESULT:
{operation_context}

LATEST CUSTOMER MESSAGE:
{user_message}

Respond naturally to the customer.

Important:
- Use the operation result if present.
- Never claim a site visit is booked unless the operation result
  explicitly says it was successful.
- If booking failed, apologize and offer an appropriate next step.
- If booking details are missing, ask only for the missing details.
"""

        response = self.client.models.generate_content(
            model=settings.MODEL_NAME,
            contents=context,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                max_output_tokens=500,
            ),
        )

        if not response.text:
            return (
                "I'm sorry, I couldn't process that right now. "
                "Please try again."
            )

        return response.text.strip()


agent_service = AgentService()