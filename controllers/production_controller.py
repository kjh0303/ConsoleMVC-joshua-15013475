from typing import Optional

from models.order import Order, OrderStatus
from models.order_repository import OrderRepository
from models.production_line import ProductionLine
from models.sample_repository import SampleRepository
from views.production_view import ProductionView


class ProductionController:
    """생산은 자동으로 진행되며, 생산 현황 확인 / 대기 주문(FIFO) 확인만 제공"""

    def __init__(
        self,
        production_line: ProductionLine,
        order_repo: OrderRepository,
        sample_repo: SampleRepository,
        view: ProductionView,
    ):
        self._production_line = production_line
        self._order_repo = order_repo
        self._sample_repo = sample_repo
        self._view = view

    def _auto_advance(self) -> None:
        """생산 중인 주문이 있으면 자동으로 완료 처리하고, 없으면 대기열의 다음 주문을 자동으로 시작한다."""
        current: Optional[Order] = self._production_line.current_order
        if current is not None:
            self._complete_current_production(current)
        if self._production_line.current_order is None:
            self._start_next_production()

    def _start_next_production(self) -> None:
        order = self._production_line.start_next()
        if order is None:
            return
        sample = self._sample_repo.find_by_id(order.sample_id)
        self._view.show_production_started(order, sample)

    def _complete_current_production(self, order: Order) -> None:
        sample = self._sample_repo.find_by_id(order.sample_id)
        order.change_status(OrderStatus.CONFIRMED)
        sample.add_stock(order.quantity)
        self._production_line.complete_current()
        self._view.show_production_completed(order, sample)

    def show_current_status(self) -> None:
        self._auto_advance()
        order = self._production_line.current_order
        sample = self._sample_repo.find_by_id(order.sample_id) if order else None
        self._view.show_current_status(order, sample)

    def show_waiting_orders(self) -> None:
        self._auto_advance()
        queue = self._production_line.waiting_queue
        self._view.show_queue(queue, self._sample_repo)

    def run(self) -> None:
        while True:
            choice = self._view.show_menu()
            if choice == "1":
                self.show_current_status()
            elif choice == "2":
                self.show_waiting_orders()
            elif choice == "0":
                break
            else:
                self._view.show_message("잘못된 입력입니다.")
