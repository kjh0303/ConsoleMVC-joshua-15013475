from typing import Dict, List, Optional

from models.order import Order, OrderStatus


class OrderRepository:
    """주문 데이터를 메모리에 저장/조회하는 저장소"""

    def __init__(self):
        self._orders: Dict[int, Order] = {}
        self._next_id = 1

    def add(self, sample_id: int, customer_name: str, quantity: int) -> Order:
        order = Order(
            order_id=self._next_id,
            sample_id=sample_id,
            customer_name=customer_name,
            quantity=quantity,
        )
        self._orders[order.order_id] = order
        self._next_id += 1
        return order

    def find_by_id(self, order_id: int) -> Optional[Order]:
        return self._orders.get(order_id)

    def find_by_status(self, status: OrderStatus) -> List[Order]:
        return [o for o in self._orders.values() if o.status == status]

    def count_by_status(self) -> Dict[OrderStatus, int]:
        counts = {status: 0 for status in OrderStatus}
        for order in self._orders.values():
            counts[order.status] += 1
        return counts

    def find_valid_orders(self) -> List[Order]:
        """REJECTED(거절)를 제외한, 유효한 주문 전체를 반환한다."""
        return [o for o in self._orders.values() if o.status != OrderStatus.REJECTED]

    def all(self) -> List[Order]:
        return list(self._orders.values())
