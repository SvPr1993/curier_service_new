from dataclasses import dataclass
from typing import Optional


@dataclass
class CourierEntity:
    """Сущность курьера в доменном слое"""
    id: int
    name: str
    max_weight_without_elevator: Optional[float] = None
    can_carry_without_elevator: Optional[bool] = None

    def check_capacity(self, weight: float) -> bool:
        """Проверка, может ли курьер поднять вес без лифта"""
        if self.max_weight_without_elevator is None:
            return False
        return weight <= self.max_weight_without_elevator