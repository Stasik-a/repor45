import math

prices = [0.1, 0.2, 0.3]
receipt_total = 0.6

calculated_total = sum(prices)
epsilon = 1e-9

print(f"Сума товарів: {calculated_total:.10f}")
print(f"Сума в чеку: {receipt_total:.10f}")

if math.isclose(calculated_total, receipt_total, rel_tol=0.0, abs_tol=epsilon):
    print("Перевірка пройдена: суми збігаються.")
else:
    print("Помилка: сума не збігається з чеком.")