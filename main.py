students = [
    {"name": "Иванов Иван", "points": 85},
    {"name": "Петров Петр", "points": 72},
    {"name": "Сидорова Анна", "points": 96},
    {"name": "Смирнова Мария", "points": 64},
    {"name": "Кузнецов Алексей", "points": 91}
]


def show_rating():
    rating = sorted(students, key=lambda s: s["points"], reverse=True)
    for i, student in enumerate(rating, 1):
        print(f"{i}. {student['name']} — {student['points']} баллов")


def read_points():
    try:
        points = int(input("Введите баллы (0–100): "))
        if 0 <= points <= 100:
            return points
    except ValueError:
        pass
    print("Ошибка: введите целое число от 0 до 100.")
    return None


def add_student():
    name = input("ФИО студента: ").strip()
    if not name:
        print("Имя не может быть пустым.")
        return
    points = read_points()
    if points is not None:
        students.append({"name": name, "points": points})
        print("Студент добавлен.")


def change_points():
    name = input("ФИО студента: ").strip()
    for student in students:
        if student["name"].lower() == name.lower():
            points = read_points()
            if points is not None:
                student["points"] = points
                print("Баллы обновлены.")
            return
    print("Студент не найден.")


def show_statistics():
    if students:
        average = sum(s["points"] for s in students) / len(students)
        print(f"Количество студентов: {len(students)}")
        print(f"Средний балл: {average:.1f}")
        print(f"Максимальный балл: {max(s['points'] for s in students)}")
        print(f"Минимальный балл: {min(s['points'] for s in students)}")


def main():
    while True:
        print("\n=== StudentRating ===")
        print("1. Показать рейтинг")
        print("2. Добавить студента")
        print("3. Изменить баллы")
        print("4. Статистика группы")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            show_rating()
        elif choice == "2":
            add_student()
        elif choice == "3":
            change_points()
        elif choice == "4":
            show_statistics()
        elif choice == "0":
            break
        else:
            print("Неизвестная команда.")


if __name__ == "__main__":
    main()