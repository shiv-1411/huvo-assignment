from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.models.schemas import (
    ChatRequest,
    ChatResponse,
    ConversationEndResponse,
    BookingFailureModeRequest,
)

from app.services.agent_service import agent_service
from app.services.analytics_service import analytics_service
from app.services.booking_service import booking_service
from app.services.memory_service import memory_service


app = FastAPI(
    title="Northstar Homes AI Sales Agent",
    description="AI conversational sales agent for Northstar Homes",
    version="1.0.0",
)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static",
)


@app.get("/")
def root():
    return FileResponse("app/static/index.html")

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        conversation_id = memory_service.ensure_conversation(
            request.conversation_id
        )

        # Extract structured lead information
        updates = memory_service.extract_basic_lead_updates(
            request.message
        )

        if updates:
            memory_service.update_lead(
                conversation_id,
                updates,
            )

        # Save user message
        memory_service.add_message(
            conversation_id,
            "user",
            request.message,
        )

        operation_context = ""

        lead = memory_service.get_lead(conversation_id)

        # Attempt booking only when customer clearly requests it
        if memory_service.is_booking_intent(request.message):

            missing_fields = []

            if not lead.name:
                missing_fields.append("customer name")

            if not lead.preferred_visit_date:
                missing_fields.append("visit date")

            if not lead.preferred_visit_time:
                missing_fields.append("visit time")

            if missing_fields:
                operation_context = (
                    "BOOKING NOT ATTEMPTED. "
                    "The following information is missing: "
                    + ", ".join(missing_fields)
                    + ". Ask the customer only for the missing details."
                )

            else:
                booking_result = booking_service.book_site_visit(
                    customer_name=lead.name,
                    visit_date=lead.preferred_visit_date,
                    visit_time=lead.preferred_visit_time,
                )

                if booking_result["success"]:

                    memory_service.update_lead(
                        conversation_id,
                        {
                            "site_visit_status": "booked",
                            "interest_level": "high",
                        },
                    )

                    operation_context = f"""
BOOKING SUCCESSFUL.

Booking ID: {booking_result["booking_id"]}
Customer: {booking_result["customer_name"]}
Date: {booking_result["visit_date"]}
Time: {booking_result["visit_time"]}

Confirm the booking naturally.
"""

                else:
                    memory_service.update_lead(
                        conversation_id,
                        {
                            "site_visit_status": "booking_failed",
                            "follow_up_required": True,
                        },
                    )

                    operation_context = f"""
BOOKING FAILED.

Reason:
{booking_result["reason"]}

Do not pretend that the booking succeeded.
Apologize briefly and offer to try again or arrange
a follow-up.
"""

        conversation_context = (
            memory_service.get_history_text(
                conversation_id
            )
        )

        lead_context = (
            memory_service.get_lead_context(
                conversation_id
            )
        )

        response = agent_service.generate_response(
            user_message=request.message,
            conversation_context=conversation_context,
            lead_context=lead_context,
            operation_context=operation_context,
        )

        memory_service.add_message(
            conversation_id,
            "assistant",
            response,
        )

        return ChatResponse(
            conversation_id=conversation_id,
            response=response,
        )

    except Exception as e:
        print(f"Chat error: {e}")

        raise HTTPException(
            status_code=500,
            detail="Unable to process the message right now.",
        )


@app.post("/booking/failure-mode")
def set_booking_failure_mode(
    request: BookingFailureModeRequest,
):
    booking_service.set_failure_mode(
        request.enabled
    )

    return {
        "failure_mode": request.enabled
    }

@app.post(
    "/conversation/{conversation_id}/end",
    response_model=ConversationEndResponse,
)
def end_conversation(conversation_id: str):

    try:
        # Check if conversation exists
        history = memory_service.get_history(conversation_id)

        if not history:
            raise HTTPException(
                status_code=404,
                detail="Conversation not found.",
            )

        lead = memory_service.get_lead(conversation_id)

        # Mark conversation as ended
        lead.conversation_status = "ended"

        # Generate analytics
        analytics = analytics_service.generate_analytics(
            lead=lead,
            conversation_history=history,
        )

        return ConversationEndResponse(
            conversation_id=conversation_id,
            analytics=analytics,
        )

    except HTTPException:
        raise

    except Exception as e:
        print(f"Analytics error: {e}")

        raise HTTPException(
            status_code=500,
            detail="Unable to generate conversation analytics.",
        )