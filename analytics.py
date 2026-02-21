from typing import List, Dict
from habit import Habit


class Analytics:
    """
    Analytics module using functional programming paradigm.
    All functions are pure functions that take habits as input and return results.
    """

    @staticmethod
    def get_all_habits(habits: List[Habit]) -> List[Habit]:
        """
        Return all currently tracked habits.

        Args:
            habits: List of all habits

        Returns:
            List of all habits
        """
        return list(habits)

    @staticmethod
    def get_habits_by_periodicity(habits: List[Habit], periodicity: str) -> List[Habit]:
        """
        Return all habits with a specific periodicity.

        Args:
            habits: List of all habits
            periodicity: Either 'daily' or 'weekly'

        Returns:
            Filtered list of habits matching the periodicity
        """
        return list(filter(lambda h: h.periodicity == periodicity.lower(), habits))

    @staticmethod
    def get_longest_streak_all(habits: List[Habit]) -> int:
        """
        Return the longest streak across all habits.

        Args:
            habits: List of all habits

        Returns:
            The maximum streak value across all habits
        """
        if not habits:
            return 0

        streaks = map(lambda h: h.get_longest_streak(), habits)
        return max(streaks, default=0)

    @staticmethod
    def get_longest_streak_for_habit(habits: List[Habit], habit_name: str) -> int:
        """
        Return the longest streak for a specific habit.

        Args:
            habits: List of all habits
            habit_name: Name of the habit to check

        Returns:
            The longest streak for the specified habit, or 0 if not found
        """
        normalized_name = habit_name.strip().lower()
        matching_habits = list(filter(lambda h: h.name == normalized_name, habits))

        if not matching_habits:
            return 0

        return matching_habits[0].get_longest_streak()

    @staticmethod
    def get_habit_summary(habits: List[Habit]) -> List[Dict]:
        """
        Get a summary of all habits with their statistics.

        Args:
            habits: List of all habits

        Returns:
            List of dictionaries containing habit statistics
        """
        return list(map(
            lambda h: {
                'name': h.name,
                'description': h.description,
                'periodicity': h.periodicity,
                'current_streak': h.get_current_streak(),
                'longest_streak': h.get_longest_streak(),
                'total_completions': len(h.completions),
                'created_at': h.created_at.strftime('%Y-%m-%d')
            },
            habits
        ))

    @staticmethod
    def get_struggling_habits(habits: List[Habit], threshold: int = 2) -> List[Habit]:
        """
        Get habits where current streak is below threshold.

        Args:
            habits: List of all habits
            threshold: Minimum acceptable streak

        Returns:
            List of habits with low current streaks
        """
        return list(filter(lambda h: h.get_current_streak() < threshold, habits))