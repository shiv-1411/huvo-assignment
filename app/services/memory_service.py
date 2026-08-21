import re
from typing import Dict, List
from uuid import uuid4

from app.models.lead import LeadMemory


class MemoryService:
    def __init__(self):
        self.conversations: Dict[str, List[dict]] = {}
        self.leads: Dict[str, LeadMemory] = {}

    def create_conversation(self) -> str:
        conversation_id = str(uuid4())
        self.conversations[conversation_id] = []
        self.leads[conversation_id] = LeadMemory()
        return conversation_id

    def ensure_conversation(self, conversation_id: str | None) -> str:
        if not conversation_id or conversation_id not in self.conversations:
            return self.create_conversation()
        return conversation_id

    def add_message(
        self,
        conversation_id: str,
        role: str,
        content: str,
    ):
        self.conversations[conversation_id].append(
            {
                "role": role,
                "content": content,
            }
        )

    def get_history(self, conversation_id: str) -> List[dict]:
        return self.conversations.get(conversation_id, [])

    def get_history_text(self, conversation_id: str) -> str:
        history = self.get_history(conversation_id)

        if not history:
            return "No previous conversation."

        return "\n".join(
            f"{message['role'].upper()}: {message['content']}"
            for message in history
        )

    def get_lead(self, conversation_id: str) -> LeadMemory:
        return self.leads[conversation_id]

    def update_lead(self, conversation_id: str, updates: dict):
        lead = self.get_lead(conversation_id)

        for field, value in updates.items():
            if hasattr(lead, field) and value is not None:
                setattr(lead, field, value)

                if field not in lead.collected_fields:
                    lead.collected_fields.append(field)

        self.leads[conversation_id] = lead

    def get_lead_context(self, conversation_id: str) -> str:
        return self.get_lead(
            conversation_id
        ).model_dump_json(indent=2)

    def extract_basic_lead_updates(self, message: str) -> dict:
        text = message.lower().strip()
        updates = {}

        # Configuration
        if re.search(r"\b2\s*bhk\b|\b2bhk\b", text):
            updates["configuration"] = "2 BHK"
        elif re.search(r"\b3\s*bhk\b|\b3bhk\b", text):
            updates["configuration"] = "3 BHK"

        # Budget
        budget_match = re.search(
            r"(?:₹|rs\.?|inr)?\s*(\d+(?:\.\d+)?)\s*(crore|cr|lakh|lakhs)",
            text,
        )

        if budget_match:
            updates["budget"] = (
                f"{budget_match.group(1)} "
                f"{budget_match.group(2)}"
            )

        # Purchase timeline
        timeline_patterns = [
            r"within\s+\d+\s+(?:month|months|week|weeks)",
            r"in\s+\d+\s+(?:month|months|week|weeks)",
            r"this\s+month",
            r"next\s+month",
            r"immediately",
            r"asap",
            r"jaldi",
            r"\d+\s+mahine",
        ]

        for pattern in timeline_patterns:
            match = re.search(pattern, text)
            if match:
                updates["purchase_timeline"] = match.group(0)
                break

        # Language preference
        hindi_words = [
            "mujhe",
            "chahiye",
            "kitna",
            "hai",
            "kya",
            "crore",
            "baad",
        ]

        if any(word in text for word in hindi_words):
            updates["preferred_language"] = "Hinglish"

        # Name
        name_match = re.search(
            r"(?:my name is|i am|i'm|mera naam|main)\s+([A-Za-z]+)",
            message,
            re.IGNORECASE,
        )

        if name_match:
            possible_name = name_match.group(1)

            if possible_name.lower() not in [
                "looking",
                "interested",
                "planning",
                "searching",
            ]:
                updates["name"] = possible_name.title()

        # Site visit date
        date_patterns = [
            r"\b(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
            r"\btomorrow\b",
            r"\bday after tomorrow\b",
            r"\b\d{1,2}[/-]\d{1,2}(?:[/-]\d{2,4})?\b",
        ]

        for pattern in date_patterns:
            match = re.search(pattern, text)
            if match:
                updates["preferred_visit_date"] = match.group(0).title()
                break

        # Site visit time
        time_match = re.search(
            r"\b(\d{1,2}(?::\d{2})?\s*(?:am|pm))\b",
            text,
            re.IGNORECASE,
        )

        if time_match:
            updates["preferred_visit_time"] = time_match.group(1).upper()

        # Follow-up
        follow_up_phrases = [
            "contact me later",
            "call me later",
            "talk later",
            "call tomorrow",
            "baad mein",
            "baad me",
            "kal call",
        ]

        if any(phrase in text for phrase in follow_up_phrases):
            updates["follow_up_required"] = True

        # Stop communication
        stop_phrases = [
            "do not contact",
            "don't contact",
            "dont contact",
            "stop calling",
            "stop messaging",
            "not interested",
            "mujhe contact mat",
            "message mat",
            "call mat",
        ]

        if any(phrase in text for phrase in stop_phrases):
            updates["do_not_contact"] = True
            updates["conversation_status"] = "closed"

        # Human escalation
        human_phrases = [
            "talk to a human",
            "human",
            "representative",
            "real person",
            "salesperson",
            "kisi se baat",
            "manager se baat",
        ]

        if any(phrase in text for phrase in human_phrases):
            updates["human_escalation_required"] = True
            updates["escalation_reason"] = (
                "Customer requested human assistance"
            )

        # Interest level
        high_interest_phrases = [
            "book",
            "visit",
            "interested",
            "schedule",
            "buy within",
            "site visit",
        ]

        if any(phrase in text for phrase in high_interest_phrases):
            updates["interest_level"] = "high"

        return updates

    def is_booking_intent(self, message: str) -> bool:
        text = message.lower()

        booking_phrases = [
            "book",
            "confirm",
            "schedule",
            "site visit",
            "visit the property",
            "visit saturday",
            "visit sunday",
        ]

        return any(phrase in text for phrase in booking_phrases)


memory_service = MemoryService()