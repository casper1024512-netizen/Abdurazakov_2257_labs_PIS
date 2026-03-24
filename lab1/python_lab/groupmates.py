# -*- coding: utf-8 -*-

groupmates = [
    {
        "name": "Дмитрий",
        "group": "2257-1",
        "age": 19,
        "marks": [5, 4, 5, 4, 5]
    },
    {
        "name": "Екатерина",
        "group": "2257-2",
        "age": 18,
        "marks": [4, 4, 3, 4, 5]
    },
    {
        "name": "Артур",
        "group": "2258-1",
        "age": 20,
        "marks": [3, 4, 3, 4, 3]
    },
    {
        "name": "Мадина",
        "group": "2257-1",
        "age": 19,
        "marks": [5, 5, 5, 4, 5]
    },
    {
        "name": "Илья",
        "group": "2258-2",
        "age": 18,
        "marks": [3, 3, 4, 3, 4]
    }
]


def print_students(students):
    print(
        "Имя студента".ljust(15),
        "Группа".ljust(10),
        "Возраст".ljust(8),
        "Оценки".ljust(20)
    )

    for student in students:
        print(
            student["name"].ljust(15),
            student["group"].ljust(10),
            str(student["age"]).ljust(8),
            str(student["marks"]).ljust(20)
        )

    print()


def filter_students_by_average(students, min_average):
    filtered = []

    for student in students:
        average_mark = sum(student["marks"]) / len(student["marks"])

        if average_mark > min_average:
            filtered.append(student)

    return filtered


# Вывод всех студентов
print("Полный список студентов:\n")
print_students(groupmates)

# Фильтрация по среднему баллу
threshold = 4.0
print(f"Студенты со средним баллом выше {threshold}:\n")
excellent_students = filter_students_by_average(groupmates, threshold)
print_students(excellent_students)