# TODO Напишите функцию find_common_participants
def find_common_participants(group1, group2, separator=','):
    participants1 = group1.split(separator)
    participants2 = group2.split(separator)

    common = set(participants1).intersection(set(participants2))

    result = sorted(common)

    return result

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

# TODO Провеьте работу функции с разделителем отличным от запятой
print(find_common_participants(
    participants_first_group,
    participants_second_group,
    "|"
))