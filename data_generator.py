import random
from datetime import date, timedelta
from employee import Employee


class DataGenerator:
    """Генератор тестовых данных для справочника сотрудников."""

    def __init__(self):
        self.letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

    def _random_date(self, start_year: int = 1950, end_year: int = 2010) -> str:
        """Генерирует случайную дату в формате 'YYYY-MM-DD'."""
        start = date(start_year, 1, 1)
        end = date(end_year, 12, 31)
        days = (end - start).days
        random_days = random.randint(0, days)
        return (start + timedelta(days=random_days)).isoformat()

    def random_employee(self) -> Employee:
        """Генерирует случайного сотрудника с равномерным распределением пола и первой буквы фамилии."""
        first_letter = random.choice(self.letters)
        full_name = (
            f"{first_letter}name{random.randint(1000, 9999)} "
            f"Iname{random.randint(1000, 9999)} "
            f"Oname{random.randint(1000, 9999)}"
        )
        birth_date = self._random_date()
        gender = random.choice(['Male', 'Female'])
        return Employee(full_name, birth_date, gender)

    def f_male_employee(self) -> Employee:
        """Генерирует записи: мужчина с фамилией, начинающейся на 'F'."""
        full_name = (
            f"Fname{random.randint(1000, 9999)} "
            f"Iname{random.randint(1000, 9999)} "
            f"Oname{random.randint(1000, 9999)}"
        )
        birth_date = self._random_date()
        return Employee(full_name, birth_date, 'Male')

    def generate_batch(self, count: int, generator_func) -> list[Employee]:
        """Генерирует пакет объектов Employee заданного размера."""
        return [generator_func() for _ in range(count)]
