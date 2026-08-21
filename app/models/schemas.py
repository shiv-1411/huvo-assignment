from typing import Optional
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Customer message"
    )

    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    conversation_id: str
    response: str


class ConversationEndResponse(BaseModel):
    conversation_id: str
    analytics: dict


class BookingFailureModeRequest(BaseModel):
    enabled: bool