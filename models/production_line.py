from collections import deque
from typing import List, Optional

from models.order import Order


class ProductionLine:
    """생산 라인 상태(현재 생산 중 + 대기열)를 관리"""

    def __init__(self):
        self._queue: deque = deque()
        self._current: Optional[Order] = None

    def enqueue(self, order: Order) -> None:
        self._queue.append(order)

    def start_next(self) -> Optional[Order]:
        """현재 생산 중인 주문이 없으면 대기열에서 다음 주문을 꺼내 생산을 시작한다."""
        if self._current is None and self._queue:
            self._current = self._queue.popleft()
        return self._current

    def complete_current(self) -> Optional[Order]:
        """현재 생산 중인 주문을 생산 완료 처리하고 반환한다."""
        completed = self._current
        self._current = None
        return completed

    @property
    def current_order(self) -> Optional[Order]:
        return self._current

    @property
    def waiting_queue(self) -> List[Order]:
        return list(self._queue)
