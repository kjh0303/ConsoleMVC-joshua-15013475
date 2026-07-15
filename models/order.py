from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class OrderStatus(Enum):
    RECEIVED = "RESERVED"
    REJECTED = "REJECTED"
    PRODUCING = "PRODUCING"
    CONFIRMED = "CONFIRMED"
    SHIPPED = "RELEASE"


@dataclass
class Order:
    """주문(Order) 도메인 모델"""

    order_id: int
    sample_id: int
    customer_name: str
    quantity: int
    status: OrderStatus = OrderStatus.RECEIVED
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def change_status(self, new_status: OrderStatus) -> None:
        self.status = new_status
        self.updated_at = datetime.now()
