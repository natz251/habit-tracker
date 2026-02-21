import sqlite3
import datetime
from typing import List
from habit import Habit


class StorageHandler:
    """
    Handles persistence of habits and completions to SQLite database.
    """

    def __init__(self, db_name: str = 'habits.db'):
        """
        Initialize storage handler with database connection.

        Args:
            db_name: Name of the SQLite database file
        """
        self.db_name = db_name
        self.connection = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        """Create the necessary database tables if they don't exist."""
        with self.connection:
            self.connection.execute('''
                CREATE TABLE IF NOT EXISTS habits (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    description TEXT,
                    periodicity TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            ''')
            self.connection.execute('''
                CREATE TABLE IF NOT EXISTS completions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    habit_id INTEGER NOT NULL,
                    completed_at TEXT NOT NULL,
                    FOREIGN KEY(habit_id) REFERENCES habits(id) ON DELETE CASCADE
                )
            ''')

    def save_habit(self, habit: Habit) -> int:
        """
        Save a habit to the database.

        Args:
            habit: The Habit object to save

        Returns:
            The database ID of the saved habit
        """
        with self.connection:
            cursor = self.connection.execute('''
                INSERT OR REPLACE INTO habits (name, description, periodicity, created_at)
                VALUES (?, ?, ?, ?)
            ''', (habit.name, habit.description, habit.periodicity, habit.created_at.isoformat()))

            habit_id = cursor.lastrowid

            # Delete existing completions for this habit
            self.connection.execute('DELETE FROM completions WHERE habit_id = ?', (habit_id,))

            # Save all completions
            for completion in habit.completions:
                self.connection.execute('''
                    INSERT INTO completions (habit_id, completed_at)
                    VALUES (?, ?)
                ''', (habit_id, completion.isoformat()))

            return habit_id

    def load_habits(self) -> List[Habit]:
        """
        Load all habits from the database.

        Returns:
            List of Habit objects
        """
        habits = []
        cursor = self.connection.execute('SELECT id, name, description, periodicity, created_at FROM habits')

        for row in cursor.fetchall():
            habit_id, name, description, periodicity, created_at = row
            habit = Habit(
                name=name,
                description=description,
                periodicity=periodicity,
                created_at=datetime.datetime.fromisoformat(created_at)
            )

            # Load completions for this habit
            comp_cursor = self.connection.execute(
                'SELECT completed_at FROM completions WHERE habit_id = ? ORDER BY completed_at',
                (habit_id,)
            )
            habit.completions = [
                datetime.datetime.fromisoformat(comp[0])
                for comp in comp_cursor.fetchall()
            ]

            habits.append(habit)

        return habits

    def save_all_habits(self, habits: List[Habit]):
        """
        Save all habits to the database.

        Args:
            habits: List of Habit objects to save
        """
        for habit in habits:
            self.save_habit(habit)

    def close(self):
        """Close the database connection."""
        self.connection.close()