numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90,
           -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

# Находим индекс пропущенного элемента
missing_index = numbers.index(None)

# Вычисляем сумму чисел без пропущенного элемента
total = sum(numbers[:missing_index]) + sum(numbers[missing_index + 1:])

# Вычисляем среднее арифметическое
average = total / len(numbers)

# Заменяем пропущенный элемент
numbers[missing_index] = average

print("Измененный список:", numbers)
