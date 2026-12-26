# Система учета успеваемости студентов

students = [
    {"name": "Иванов Иван", "points": 85},
    {"name": "Петров Петр", "points": 72},
    {"name": "Сидорова Анна", "points": 96},
    {"name": "Смирнова Мария", "points": 64},
    {"name": "Кузнецов Алексей", "points": 91}
]

print("Балльно-рейтинговая система студентов")
print("-" * 45)

for student in students:
    print(f"{student['name']}: {student['points']} баллов")

average = sum(s["points"] for s in students) / len(students)
print(f"\nСредний балл группы: {average:.1f}")