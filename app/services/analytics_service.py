from app.models.lead import LeadMemory


class AnalyticsService:
    def generate_analytics(
        self,
        lead: LeadMemory,
        conversation_history: list[dict],
    ) -> dict:

        total_messages = len(conversation_history)

        customer_messages = len(
            [
                message
                for message in conversation_history
                if message["role"] == "user"
            ]
        )

        agent_messages = len(
            [
                message
                for message in conversation_history
                if message["role"] == "assistant"
            ]
        )

        # Determine qualification status
        qualification_score = 0

        if lead.configuration:
            qualification_score += 1

        if lead.budget:
            qualification_score += 1

        if lead.purchase_timeline:
            qualification_score += 1

        if lead.name:
            qualification_score += 1

        if qualification_score >= 3:
            lead_quality = "high"
        elif qualification_score >= 2:
            lead_quality = "medium"
        else:
            lead_quality = "low"

        return {
            "customer_name": lead.name,
            "preferred_language": lead.preferred_language,

            "configuration": lead.configuration,
            "budget": lead.budget,
            "purchase_purpose": lead.purchase_purpose,
            "purchase_timeline": lead.purchase_timeline,

            "interest_level": lead.interest_level,
            "lead_quality": lead_quality,
            "qualification_score": f"{qualification_score}/4",

            "site_visit_status": lead.site_visit_status,
            "preferred_visit_date": lead.preferred_visit_date,
            "preferred_visit_time": lead.preferred_visit_time,

            "follow_up_required": lead.follow_up_required,
            "follow_up_time": lead.follow_up_time,

            "do_not_contact": lead.do_not_contact,

            "human_escalation_required": (
                lead.human_escalation_required
            ),
            "escalation_reason": lead.escalation_reason,

            "conversation_status": lead.conversation_status,

            "messages": {
                "total": total_messages,
                "customer": customer_messages,
                "agent": agent_messages,
            },

            "collected_fields": lead.collected_fields,
        }


analytics_service = AnalyticsService()