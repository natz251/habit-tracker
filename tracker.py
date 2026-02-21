from typing import List, Optional
import datetime
from habit import Habit


class HabitTracker:
    """
    Main habit tracker that manages multiple habits.
    """

    def __init__(self):
        self.habits: List[Habit] = []

    def add_habit(self, name: str, description: str, periodicity: str) -> Habit:
        """
        Add a new habit to the tracker.

        Args:
            name: The habit name
            description: The habit description
            periodicity: Either 'daily' or 'weekly'

        Returns:
            The created Habit object
        """
        habit = Habit(name, description, periodicity)
        self.habits.append(habit)
        return habit

    def get_habit(self, name: str) -> Optional[Habit]:
        """
        Get a habit by name.

        Args:
            name: The habit name to search for

        Returns:
            The Habit object if found, None otherwise
        """
        normalized_name = name.strip().lower()
        for habit in self.habits:
            if habit.name == normalized_name:
                return habit
        return None

    def delete_habit(self, name: str) -> bool:
        """
        Delete a habit by name.

        Args:
            name: The habit name to delete

        Returns:
            True if deleted, False if not found
        """
        habit = self.get_habit(name)
        if habit:
            self.habits.remove(habit)
            return True
        return False

    def complete_habit(self, name: str, completion_time: Optional[datetime.datetime] = None) -> bool:
        """
        Mark a habit as completed.

        Args:
            name: The habit name to complete
            completion_time: When it was completed (defaults to now)

        Returns:
            True if successful, False if habit not found
        """
        habit = self.get_habit(name)
        if habit:
            habit.mark_completed(completion_time)
            return True
        return False

    def list_habits(self) -> List[Habit]:
        """
        Get all habits.

        Returns:
            List of all Habit objects
        """
        return self.habits.copy()