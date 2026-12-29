salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

# Начальный размер финансовой подушки
money_capital = 0

for _ in range(months):
    # Сумма, необходимая для покрытия дефицита
    money_capital += spend - salary

    # Увеличение расходов на следующий месяц
    spend *= 1 + increase

money_capital = round(money_capital)

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", money_capital)