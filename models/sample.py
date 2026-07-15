from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Sample:
    """시료(Sample) 도메인 모델"""

    sample_id: int
    name: str
    avg_production_time: float
    yield_rate: float
    stock_quantity: int = 0
    created_at: datetime = field(default_factory=datetime.now)

    def add_stock(self, quantity: int) -> None:
        self.stock_quantity += quantity

    def remove_stock(self, quantity: int) -> None:
        self.stock_quantity -= quantity
