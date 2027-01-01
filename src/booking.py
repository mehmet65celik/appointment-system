from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import List


@dataclass(frozen=True)
class Service:
    id: str
    name: str
    duration_minutes: int


@dataclass(frozen=True)
class Appointment:
    confirmation_code: str
    service_id: str
    start_time: datetime
    end_time: datetime
    customer_name: str
    customer_phone: str
    status: str = "CONFIRMED"


class BookingService:
    """Core domain service enforcing conflict-free appointment booking."""

    def __init__(self) -> None:
        self._services: List[Service] = [
            Service(id="haircut", name="Haircut", duration_minutes=30),
            Service(id="beard-skin", name="Beard Trim & Skin Care", duration_minutes=45),
            Service(id="full-grooming", name="Haircut & Beard Combo", duration_minutes=60),
        ]
        self._appointments: List[Appointment] = []
        self._counter = 1000

    def list_services(self) -> List[dict]:
        return [
            {"id": s.id, "name": s.name, "duration_minutes": s.duration_minutes}
            for s in self._services
        ]

    def get_service(self, service_id: str) -> Service:
        for service in self._services:
            if service.id == service_id:
                return service
        raise ValueError(f"Unknown service: {service_id}")

    def has_conflict(self, start_time: datetime, end_time: datetime) -> bool:
        for existing in self._appointments:
            if existing.status == "CANCELLED":
                continue
            if start_time < existing.end_time and existing.start_time < end_time:
                return True
        return False

    def create_booking(
        self,
        service_id: str,
        start_time: datetime,
        customer_name: str,
        customer_phone: str,
    ) -> Appointment:
        if not customer_name.strip() or not customer_phone.strip():
            raise ValueError("Customer name and phone number are required.")

        service = self.get_service(service_id)
        end_time = start_time + timedelta(minutes=service.duration_minutes)

        if self.has_conflict(start_time, end_time):
            raise ValueError("Selected time slot overlaps with an existing booking.")

        self._counter += 1
        appointment = Appointment(
            confirmation_code=f"SC-{self._counter}",
            service_id=service.id,
            start_time=start_time,
            end_time=end_time,
            customer_name=customer_name.strip(),
            customer_phone=customer_phone.strip(),
        )
        self._appointments.append(appointment)
        return appointment
