from typing import Optional, List
from pydantic import BaseModel, Field


class LeadMemory(BaseModel):
    name: Optional[str] = None
    preferred_language: Optional[str] = None

    configuration: Optional[str] = None
    budget: Optional[str] = None

    purchase_purpose: Optional[str] = None
    purchase_timeline: Optional[str] = None

    interest_level: str = "unknown"

    site_visit_status: str = "not_discussed"
    preferred_visit_date: Optional[str] = None
    preferred_visit_time: Optional[str] = None

    follow_up_required: bool = False
    follow_up_time: Optional[str] = None

    do_not_contact: bool = False

    human_escalation_required: bool = False
    escalation_reason: Optional[str] = None

    conversation_status: str = "active"

    collected_fields: List[str] = Field(default_factory=list)