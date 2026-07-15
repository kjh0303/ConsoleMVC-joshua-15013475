from typing import List, Optional

from models.order import Order
from models.sample import Sample
from models.sample_repository import SampleRepository


class ProductionView:
    """생산 라인 화면 (입출력만 담당)"""

    def show_menu(self) -> str:
        print("\n----- 생산 라인 -----")
        print("1. 생산 현황 확인")
        print("2. 대기 주문 확인")
        print("0. 이전 메뉴")
        return input("메뉴를 선택하세요 >> ").strip()

    def show_production_started(self, order: Order, sample: Sample) -> None:
        print(f"\n[생산 시작] 주문 #{order.order_id} - {sample.name} (자동 진행)")

    def show_production_completed(self, order: Order, sample: Sample) -> None:
        print(f"\n[생산 완료] 주문 #{order.order_id} -> 상태 CONFIRMED 전환 (재고: {sample.stock_quantity}개)")

    def show_current_status(self, order: Optional[Order], sample: Optional[Sample]) -> None:
        print("\n[생산 현황]")
        if order is None:
            print("현재 생산 중인 주문이 없습니다.")
            return
        print(f"- 주문 #{order.order_id} | 고객: {order.customer_name} | 시료: {sample.name} (ID:{sample.sample_id})")
        print(f"- 주문 수량: {order.quantity}개 | 진행 상태: 생산 중 (PRODUCING)")

    def show_queue(self, queue: List[Order], sample_repo: SampleRepository) -> None:
        if not queue:
            print("대기 중인 생산 주문이 없습니다.")
            return
        print("[생산 대기열] (FIFO: 등록된 순서대로 생산)")
        for position, o in enumerate(queue, start=1):
            sample = sample_repo.find_by_id(o.sample_id)
            sample_name = sample.name if sample else "알 수 없음"
            print(f"{position}. 주문 #{o.order_id} ({sample_name} x {o.quantity}) - 고객: {o.customer_name}")

    def show_message(self, message: str) -> None:
        print(message)
