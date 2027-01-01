import unittest
from datetime import datetime
from src.booking import BookingService


class TestBookingService(unittest.TestCase):
    def setUp(self) -> None:
        self.service = BookingService()

    def test_create_conflict_free_booking_returns_confirmation_code(self) -> None:
        start = datetime(2026, 10, 27, 14, 0)
        appointment = self.service.create_booking(
            service_id="beard-skin",
            start_time=start,
            customer_name="Caner Sever",
            customer_phone="555-0101",
        )
        self.assertEqual(appointment.status, "CONFIRMED")
        self.assertTrue(appointment.confirmation_code.startswith("SC-"))

    def test_overlapping_booking_is_rejected(self) -> None:
        first_start = datetime(2026, 10, 27, 14, 0)
        self.service.create_booking(
            service_id="beard-skin",  # 45 minutes (14:00 - 14:45)
            start_time=first_start,
            customer_name="Caner Sever",
            customer_phone="555-0101",
        )
        overlapping_start = datetime(2026, 10, 27, 14, 30)
        with self.assertRaises(ValueError):
            self.service.create_booking(
                service_id="haircut",
                start_time=overlapping_start,
                customer_name="Ali Test",
                customer_phone="555-0102",
            )


if __name__ == "__main__":
    unittest.main()
