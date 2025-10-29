import sys
import time
from database import Database
from employee import Employee
from data_generator import DataGenerator


def mode_1_create_table():
    """Режим 1: создать таблицу."""
    db = Database()
    with db:
        db._create_table()
    print("Таблица создана.")


def mode_2_add_employee(args):
    """Режим 2: добавить сотрудника."""
    if len(args) != 4:
        print("Использование: myApp 2 \"Full Name\" YYYY-MM-DD Gender")
        print("Пример: myApp 2 \"Ivanov Petr Sergeevich\" 2009-07-12 Male")
        sys.exit(1)

    full_name = args[1]
    birth_date = args[2]
    gender = args[3]

    try:
        emp = Employee(full_name, birth_date, gender)
        print(f"Возраст сотрудника: {emp.calculate_age()} лет")
        with Database() as db:
            emp.save_to_db(db)
        print("Сотрудник добавлен в базу.")
    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


def mode_3_list_employees():
    """Режим 3: вывести всех уникальных сотрудников, отсортированных по ФИО."""
    with Database() as db:
        rows = db.get_unique_employees_sorted()

    # Вывод
    for full_name, birth_date, gender_db in rows:
        # Конвертация пола из 'M'/'F' в 'Male'/'Female'
        gender_display = 'Male' if gender_db == 'M' else 'Female'
        # Расчёт возраста
        emp = Employee(full_name, birth_date, gender_display)
        age = emp.calculate_age()
        print(f"{full_name} {birth_date} {gender_display} {age}")


def mode_4_fill_database():
    print("Запуск режима 4: заполнение базы тестовыми данными...")
    generator = DataGenerator()
    batch_size = 10_000

    with Database() as db:
        print("Генерация 1 000 000 случайных записей...")
        for i in range(0, 1_000_000, batch_size):
            batch = generator.generate_batch(batch_size, generator.random_employee)
            db.add_users_batch(batch)

        print("Добавление 100 специальных записей (мужчины, фамилия на 'F')...")
        special_batch = generator.generate_batch(100, generator.f_male_employee)
        db.add_users_batch(special_batch)

    print("Заполнение завершено")


def mode_5_query_f_males():
    """Режим 5: выборка мужчин с фамилией на 'F' + замер времени (гарантированно БЕЗ индекса)."""
    # Удаляем индекс, чтобы обеспечить "до оптимизации"
    with Database() as db:
        db.drop_index()

    start_time = time.time()
    with Database() as db:
        print("План выполнения запроса (БЕЗ индекса):")
        db.explain_query()
        rows = db.get_males_with_surname_starting_with_f()
    end_time = time.time()

    print(f"Найдено записей: {len(rows)}")
    print(f"Время выполнения запроса (БЕЗ индекса): {end_time - start_time:.4f} секунд")


def mode_6_optimize_and_measure():
    """Режим 6: сравнить время выполнения до и после создания индекса."""
    # --- Замер БЕЗ индекса ---
    with Database() as db:
        db.drop_index()

    start = time.time()
    with Database() as db:
        rows1 = db.get_males_with_surname_starting_with_f()
    time_without = time.time() - start
    count = len(rows1)

    # --- Создаём индекс ---
    with Database() as db:
        db.create_index()

    # --- Замер С индексом ---
    start = time.time()
    with Database() as db:
        rows2 = db.get_males_with_surname_starting_with_f()
    time_with = time.time() - start

    # --- Вывод результатов ---
    print(f"Записей найдено: {count}")
    print(f"Без индекса: {time_without:.4f} сек")
    print(f"С индексом:   {time_with:.4f} сек")
    if time_with > 0 and time_without > time_with:
        print(f"Ускорение: {time_without / time_with:.2f}x")
    elif time_with >= time_without:
        print("Ускорение: не обнаружено (возможно, данные малы или кэширование)")
    else:
        print("Ошибка при расчёте ускорения")


def main():
    if len(sys.argv) < 2:
        print("Укажите режим работы: 1, 2, 3, 4, 5 или 6.")
        sys.exit(1)

    mode = sys.argv[1]

    if mode == "1":
        mode_1_create_table()
    elif mode == "2":
        mode_2_add_employee(sys.argv[1:])
    elif mode == "3":
        mode_3_list_employees()
    elif mode == "4":
        mode_4_fill_database()
    elif mode == "5":
        mode_5_query_f_males()
    elif mode == "6":
        mode_6_optimize_and_measure()
    else:
        print("Неизвестный режим. Используйте 1, 2, 3, 4, 5 или 6.")
        sys.exit(1)


if __name__ == "__main__":
    main()
