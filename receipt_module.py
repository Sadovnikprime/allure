import datetime

def calculate_total(items, discount_pct=0, tax_pct=20):
    if not items: raise ValueError("пустая корзина")
    if discount_pct > 50: raise ValueError("скидка >50%")
    
    subtotal = sum(item['price'] * item.get('qty', 1) for item in items)
    for item in items:
        if item['price'] < 0: raise ValueError("отрицательная цена")

    discount_sum = subtotal * (discount_pct / 100)
    total_no_tax = subtotal - discount_sum
    tax_sum = total_no_tax * (tax_pct / 100)
    final_price = total_no_tax + tax_sum

    return {
        "subtotal": subtotal, "discount": discount_sum,
        "total_no_tax": total_no_tax, "tax": tax_sum, "final": final_price
    }

def get_receipt_text(items, totals, method="Безналичный расчёт"):
    date_str = datetime.datetime.now().strftime("%d.%m.%Y %H:%M")
    lines = [
        "СПОРТИВНЫЙ КОМПЛЕКС 'ОЛИМПИЯ'",
        f"Дата: {date_str}    Чек №: 2041",
        "-" * 41,
        f"{'Услуга':<20} {'Кол-во':<7} {'Цена':<7} {'Сумма'}"
    ]
    for i in items:
        name = (i['name'][:18] + '..') if len(i['name']) > 20 else i['name']
        lines.append(f"{name:<20} {i.get('qty',1):<7} {i['price']:<7} {i['price']*i.get('qty',1)}")
    
    lines.extend([
        "-" * 41,
        f"Подытог: {totals['subtotal']:>32}",
        f"Скидка ({int(totals['discount']/totals['subtotal']*100)}%): {(-totals['discount']):>28.0f}",
        f"Итого без НДС: {totals['total_no_tax']:>26.0f}",
        f"НДС (20%): {totals['tax']:>30.0f}",
        "=" * 41,
        f"К ОПЛАТЕ: {totals['final']:>25.2f} ₽",
        f"Способ оплаты: {method}",
        "Спасибо за визит!",
        "=" * 41
    ])
    return "\n".join(lines)