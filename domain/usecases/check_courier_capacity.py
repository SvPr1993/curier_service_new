from typing import Optional
from domain.entities.courier import CourierEntity
from infrastructure.repositories.courier_repository import CourierRepository


class CheckCourierCapacityUseCase:
    """Юзкейс для проверки возможности подъема груза"""

    def __init__(self, courier_repository: CourierRepository):
        self.courier_repository = courier_repository

    def execute(self, courier_id: int, item_weight: float) -> dict:
        """
        Выполняет проверку возможности подъема груза

        Returns:
            dict: Результат проверки
        """
        # Получаем данные курьера из БД через репозиторий
        courier_data = self.courier_repository.get_courier_by_id(courier_id)

        if not courier_data:
            return {
                "can_carry": False,
                "message": f"Курьер с ID {courier_id} не найден"
            }

        # Создаем сущность курьера
        courier = CourierEntity(
            id=courier_data["id"],
            name=courier_data["name"],
            max_weight_without_elevator=courier_data.get("max_weight_without_elevator")
        )

        # Проверяем возможность подъема
        can_carry = courier.check_capacity(item_weight)

        return {
            "courier_id": courier.id,
            "courier_name": courier.name,
            "item_weight": item_weight,
            "max_allowed_weight": courier.max_weight_without_elevator,
            "can_carry": can_carry,
            "message": "Курьер может поднять груз" if can_carry else "Курьер НЕ может поднять груз"
        }