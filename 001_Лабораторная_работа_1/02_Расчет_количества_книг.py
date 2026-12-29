# Исходные данные
disk_size_mb = 1.44
pages = 100
lines_per_page = 50
chars_per_line = 25
bytes_per_char = 4

# Перевод объема дискеты в байты
disk_size_bytes = disk_size_mb * 1024 ** 2

# Вычисление объема одной книги в байтах
book_size_bytes = pages * lines_per_page * chars_per_line * bytes_per_char

# Вычисление количества целых книг
books_count = int(disk_size_bytes // book_size_bytes)

print("Количество книг, помещающихся на дискету:", books_count)
