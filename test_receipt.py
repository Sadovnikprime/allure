import pytest
import allure
from receipt_module import calculate_total, get_receipt_text

@allure.feature("Кассовый модуль")
class TestReceipt:

    @allure.story("Расчёт стоимости")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_calculation(self):
        with allure.step("Добавление услуги"):
            # Пример из твоего чека: Бассейн(1000) + Шкафчик(150) = 1150
            items = [
                {"name": "Бассейн", "price": 500, "qty": 2},
                {"name": "Шкафчик", "price": 150, "qty": 1}
            ]
        
        with allure.step("Расчёт итога"):
            
            res = calculate_total(items, discount_pct=10)
            assert res['final'] == 1242.0

    @allure.story("Валидация")
    @pytest.mark.parametrize("items, disc, err", [
        ([], 0, "пустая корзина"),
        ([{"name": "Зал", "price": -100}], 0, "отрицательная цена"),
        ([{"name": "Зал", "price": 100}], 60, "скидка >50%")
    ])
    def test_validation(self, items, disc, err):
        with allure.step("Проверка некорректных данных"):
            with pytest.raises(ValueError, match=err):
                calculate_total(items, discount_pct=disc)

    @allure.story("Расчёт стоимости")
    def test_payment_methods(self):
        items = [{"name": "Тренажёр", "price": 1000}]
        totals = calculate_total(items)
        with allure.step("Генерация чека разными способами оплаты"):
            text = get_receipt_text(items, totals, method="Безналичный расчёт")
            assert "Способ оплаты: Безналичный расчёт" in text

    @allure.story("Граничные случаи")
    def test_boundary_cases(self):
        items = [{"name": "Персональная тренировка в зале", "price": 1000}]
        with allure.step("Расчёт итога"):
            res = calculate_total(items, discount_pct=50, tax_pct=0)
            assert res['final'] == 500.0
        with allure.step("Проверка оформления"):
            text = get_receipt_text(items, res)
            assert "Персональная трени.." in text