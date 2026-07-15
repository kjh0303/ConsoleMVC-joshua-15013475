from typing import Dict, List, Optional

from models.sample import Sample


class SampleRepository:
    """시료 데이터를 메모리에 저장/조회하는 저장소"""

    def __init__(self):
        self._samples: Dict[int, Sample] = {}

    def add(self, sample_id: int, name: str, avg_production_time: float, yield_rate: float) -> Sample:
        if sample_id in self._samples:
            raise ValueError(f"이미 존재하는 시료 ID입니다. (ID: {sample_id})")
        sample = Sample(
            sample_id=sample_id,
            name=name,
            avg_production_time=avg_production_time,
            yield_rate=yield_rate,
        )
        self._samples[sample.sample_id] = sample
        return sample

    def find_by_id(self, sample_id: int) -> Optional[Sample]:
        return self._samples.get(sample_id)

    def find_by_name(self, keyword: str) -> List[Sample]:
        keyword = keyword.lower()
        return [s for s in self._samples.values() if keyword in s.name.lower()]

    def all(self) -> List[Sample]:
        return list(self._samples.values())
