from typing import Optional, Dict, Any


class CourierRepository:
    """Репозиторий для работы с данными курьеров в БД"""

    def __init__(self):
        # В реальном проекте здесь будет подключение к БД
        # Для примера используем имитацию данных
        self._mock_db = {
            1: {"id": 1, "name": "Иван Петров", "max_weight_without_elevator": 15.0},
            2: {"id": 2, "name": "Петр Иванов", "max_weight_without_elevator": 25.0},
            3: {"id": 3, "name": "Сидор Сидоров", "max_weight_without_elevator": 10.0},
        }

    def get_courier_by_id(self, courier_id: int) -> Optional[Dict[str, Any]]:
        """
        Получает данные курьера из БД по ID

        Returns:
            Dict с данными курьера или None, если курьер не найден
        """
        # В реальном проекте здесь будет запрос к БД
        return self._mock_db.get(courier_id)