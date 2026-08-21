from uuid import uuid4


class BookingService:
    def __init__(self):
        self.failure_mode = False
        self.bookings = {}

    def set_failure_mode(self, enabled: bool):
        self.failure_mode = enabled

    def book_site_visit(
        self,
        customer_name: str,
        visit_date: str,
        visit_time: str,
    ) -> dict:

        # Simulated booking failure
        if self.failure_mode:
            return {
                "success": False,
                "reason": (
                    "The booking system is temporarily unavailable."
                ),
            }

        booking_id = f"NS-{str(uuid4())[:8].upper()}"

        booking = {
            "success": True,
            "booking_id": booking_id,
            "customer_name": customer_name,
            "visit_date": visit_date,
            "visit_time": visit_time,
        }

        self.bookings[booking_id] = booking

        return booking


booking_service = BookingService()