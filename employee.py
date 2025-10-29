from datetime import datetime, date

class Employee:
    def __init__(self, full_name: str, birth_date: str, gender: str):
        self.full_name = full_name
        self.birth_date = birth_date  # ожидается строка в формате 'YYYY-MM-DD'
        if gender not in ('Male', 'Female'):
            raise ValueError('Пол должен быть "Male" или "Female"')
        self.gender = gender

    def calculate_age(self) -> int:
        """Возвращает полное количество лет."""
        birth = date.fromisoformat(self.birth_date)
        today = date.today()
        age = today.year - birth.year
        if (today.month, today.day) < (birth.month, birth.day):
            age -= 1
        return age

    def save_to_db(self, db):
        db.add_user(self.full_name, self.birth_date, self.gender[:1])  # 'M' или 'F'

    def get_db_gender(self) -> str:
        return 'M' if self.gender == 'Male' else 'F'
