import os
import sqlite3


class Database:
    def __init__(self, db_name='MyDB.db'):
        # Получаем путь к папке, где лежит database.py
        project_dir = os.path.dirname(os.path.abspath(__file__))
        self.db_name = os.path.join(project_dir, db_name)
        self.conn = None

    def __enter__(self):
        self.conn = sqlite3.connect(self.db_name)
        self._create_table()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.conn:
            if exc_type is None:
                self.conn.commit()
            else:
                self.conn.rollback()
            self.conn.close()

    def _create_table(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                birth_date DATE NOT NULL,
                gender TEXT CHECK (gender IN ('M', 'F')) NOT NULL
            )
        ''')

    def create_index(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_users_gender_fullname
            ON users(gender, full_name)
        ''')

    def add_user(self, full_name: str, birth_date: str, gender: str):
        if gender not in ('M', 'F'):
            raise ValueError('Пол должен быть "M" или "F"')
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO users (full_name, birth_date, gender) VALUES (?, ?, ?)',
            (full_name, birth_date, gender)
        )

    def get_all_users(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM users')
        return cursor.fetchall()

    def delete_user(self, user_id: int):
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))

    def get_unique_employees_sorted(self):
        """Возвращает уникальные записи (по full_name + birth_date), отсортированные по ФИО."""
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT DISTINCT full_name, birth_date, gender
            FROM users
            ORDER BY full_name
        ''')
        return cursor.fetchall()

    def add_users_batch(self, employees):
        """Принимает список объектов Employee и пакетно вставляет их в БД."""
        cursor = self.conn.cursor()
        data = [
            (emp.full_name, emp.birth_date, emp.get_db_gender())
            for emp in employees
        ]
        cursor.executemany(
            "INSERT INTO users (full_name, birth_date, gender) VALUES (?, ?, ?)",
            data
        )

    _QUERY_F_MALES = '''
        SELECT full_name, birth_date, gender
        FROM users
        WHERE gender = 'M'
          AND full_name >= 'F'
          AND full_name < 'G'
    '''

    def get_males_with_surname_starting_with_f(self):
        cursor = self.conn.cursor()
        cursor.execute(self._QUERY_F_MALES)
        return cursor.fetchall()

    def explain_query(self):
        cursor = self.conn.cursor()
        cursor.execute(f'EXPLAIN QUERY PLAN {self._QUERY_F_MALES}')
        for row in cursor.fetchall():
            print(row)

    def drop_index(self):
        cursor = self.conn.cursor()
        cursor.execute('DROP INDEX IF EXISTS idx_users_gender_fullname')
