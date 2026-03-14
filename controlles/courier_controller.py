import json
from django.http import JsonResponse
from usecases.check_courier_capacity import CheckCourierCapacityUseCase


class CourierController:
    """Контроллер для обработки запросов, связанных с курьерами"""

    def __init__(self, check_capacity_use_case: CheckCourierCapacityUseCase):
        self.check_capacity_use_case = check_capacity_use_case

    def check_capacity(self, request_data: dict) -> JsonResponse:
        """
        Обрабатывает запрос на проверку возможности подъема груза

        Args:
            request_data: dict с полями courier_id и item_weight

        Returns:
            JsonResponse с результатом проверки
        """
        try:
            courier_id = request_data.get('courier_id')
            item_weight = request_data.get('item_weight')

            # Валидация входных данных
            if courier_id is None or item_weight is None:
                return JsonResponse(
                    {"error": "Missing required fields: courier_id and item_weight"},
                    status=400
                )

            # Приводим к нужным типам
            courier_id = int(courier_id)
            item_weight = float(item_weight)

            # Вызываем юзкейс
            result = self.check_capacity_use_case.execute(courier_id, item_weight)

            return JsonResponse(result, status=200)

        except ValueError as e:
            return JsonResponse(
                {"error": f"Invalid data format: {str(e)}"},
                status=400
            )
        except Exception as e:
            return JsonResponse(
                {"error": f"Internal server error: {str(e)}"},
                status=500
            )